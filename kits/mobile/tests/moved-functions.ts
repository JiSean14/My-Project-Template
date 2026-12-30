import { transformFileSync, transformSync, type NodePath, type PluginObj, types as t } from '@babel/core';
import { existsSync, readdirSync } from 'fs';
import { dirname, join, resolve } from 'path';

const SRC = resolve(__dirname, '../src');
const options = {
  presets: ['babel-preset-expo'],
  envName: 'production',
  caller: { name: 'metro', platform: 'android', bundler: 'metro', engine: 'hermes', isDev: false, supportsReactCompiler: true },
};

export const appFiles = () =>
  readdirSync(SRC, { recursive: true, encoding: 'utf8' })
    .filter((file) => /\.tsx?$/.test(file) && !/\.test\./.test(file))
    .map((file) => join(SRC, file));

/** A worklet is compiled to `function nameFactory([data, one, two]) {…}([data, one, two])`. */
const factoryOf = (node: t.Node | null | undefined) =>
  t.isCallExpression(node) && t.isFunctionExpression(node.callee) && /Factory$/.test(node.callee.id?.name ?? '') ? node : null;

type Kind = 'plain' | 'other';

/** What a value is: a plain function cannot be called where the fingers move, a worklet or a shared value can be used. */
function kindOf(path: NodePath<t.Node>, node: t.Node | null | undefined, filename: string, depth = 0): Kind {
  if (!node || depth > 6 || factoryOf(node)) return 'other';
  if (t.isFunction(node)) return 'plain';
  if (t.isAssignmentExpression(node)) return kindOf(path, node.right, filename, depth + 1);
  if (t.isMemberExpression(node) && t.isIdentifier(node.object) && t.isIdentifier(node.property)) {
    const from = path.scope.getBinding(node.object.name)?.path.node;
    const call = t.isVariableDeclarator(from) ? from.init : null;
    const [name] = t.isCallExpression(call) ? call.arguments : [];
    return t.isStringLiteral(name) ? exported(filename, name.value, node.property.name) : 'other';
  }
  if (!t.isIdentifier(node)) return 'other';
  const binding = path.scope.getBinding(node.name);
  if (!binding) return 'other';
  const values = [binding.path, ...binding.constantViolations].map(({ node: at }) =>
    t.isVariableDeclarator(at) ? at.init : t.isAssignmentExpression(at) ? at.right : t.isFunctionDeclaration(at) ? at : null,
  );
  return values.some((value) => kindOf(binding.path, value, filename, depth + 1) === 'plain') ? 'plain' : 'other';
}

const exportsOf = new Map<string, Map<string, Kind>>();

/** Libraries mark their own worklets, so only the app's own files are followed. */
function exported(from: string, name: string, item: string): Kind {
  const base = name.startsWith('@/modules/') || !/^(@\/|\.)/.test(name)
    ? null
    : name.startsWith('@/') ? join(SRC, name.slice(2)) : resolve(dirname(from), name);
  const file = base && ['.ts', '.tsx'].map((end) => base + end).find(existsSync);
  if (!file) return 'other';
  let found = exportsOf.get(file);
  if (!found) {
    exportsOf.set(file, (found = new Map()));
    const all = found;
    transformFileSync(file, {
      ...options,
      plugins: [last((program) => {
        program.traverse({
          AssignmentExpression(path) {
            const { left, right } = path.node;
            if (t.isMemberExpression(left) && t.isIdentifier(left.object, { name: 'exports' }) && t.isIdentifier(left.property)) {
              const kind = kindOf(path, right, file);
              if (kind === 'plain') all.set(left.property.name, kind);
            }
          },
        });
      })],
    });
  }
  return found.get(item) ?? 'other';
}

/** Runs after everything else has compiled the file. */
const last = (look: (program: NodePath<t.Program>) => void) => (): PluginObj => ({
  visitor: {},
  post({ path }) {
    path.scope.crawl();
    look(path as NodePath<t.Program>);
  },
});

/** Whether a worklet does more with it than hand it to `scheduleOnRN`, which is made for plain functions. */
function isUsed(factory: NodePath<t.CallExpression>, name: string): boolean {
  let used = false;
  factory.get('callee').traverse({
    Identifier(path) {
      if (path.node.name !== name || !path.isReferencedIdentifier()) return;
      const { parent } = path;
      if (t.isCallExpression(parent) && parent.arguments[0] === path.node) {
        const callee = t.isSequenceExpression(parent.callee) ? parent.callee.expressions.at(-1) : parent.callee;
        const called = t.isMemberExpression(callee) ? callee.property : callee;
        if (t.isIdentifier(called, { name: 'scheduleOnRN' })) return;
      }
      // The list of what it holds, for itself or for a worklet inside it. That one is looked at on its own.
      if (t.isArrayExpression(parent)) return;
      used = true;
    },
  });
  return used;
}

type Found = { worklets: number; faults: string[] };

function look(program: NodePath<t.Program>, filename: string): Found {
  const found: Found = { worklets: 0, faults: [] };
  program.traverse({
    CallExpression(path) {
      const factory = factoryOf(path.node);
      if (!factory) return;
      found.worklets += 1;
      const [names] = (factory.callee as t.FunctionExpression).params;
      const [values] = factory.arguments;
      if (!t.isArrayPattern(names) || !t.isArrayExpression(values)) return;
      names.elements.forEach((name, index) => {
        if (!t.isIdentifier(name) || !isUsed(path, name.name)) return;
        if (kindOf(path, values.elements[index], filename) === 'plain') found.faults.push(name.name);
      });
    },
  });
  return found;
}

/** The plain functions that code on the drawing thread would call. */
export function plainFunctionsInWorklets(filename: string, code?: string): Found {
  let found: Found = { worklets: 0, faults: [] };
  const all = { ...options, filename, plugins: [last((program) => { found = look(program, filename); })] };
  if (code === undefined) transformFileSync(filename, all);
  else transformSync(code, all);
  return found;
}
