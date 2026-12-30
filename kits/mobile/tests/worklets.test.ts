import { readFileSync } from 'fs';
import { join } from 'path';

import { appFiles, plainFunctionsInWorklets } from '../test-support/moved-functions';

const inApp = join(__dirname, 'example.tsx');
const hook = (body: string, before = '') => `
  import { useAnimatedStyle } from 'react-native-reanimated';
  import { clock } from '../test-support/plain-example';
  ${before}
  export function useExample({ all, one }) { ${body} }`;

/**
 * Code that runs while a finger moves can only call functions made for it. Calling another one closes the app on a
 * phone, and neither a browser nor the other tests show it. React Compiler can cause it, as it moves small functions.
 */
test('code that runs while a finger moves calls no plain function', () => {
  let worklets = 0;
  const faults = appFiles().flatMap((file) => {
    // There a gesture's code runs where plain functions are fine.
    if (readFileSync(file, 'utf8').includes('runOnJS: true')) {
      expect(readFileSync(file, 'utf8')).not.toMatch(/useAnimated|useDerived/);
      return [];
    }
    const found = plainFunctionsInWorklets(file);
    worklets += found.worklets;
    return found.faults.map((name) => `${file}: ${name}`);
  });
  expect(faults).toEqual([]);
  expect(worklets).toBeGreaterThan(0); // Otherwise this looked at the wrong thing. Raise it as the app grows.
}, 60_000);

test.each([
  ['moved out by the compiler', hook('return useAnimatedStyle(() => ({ opacity: all.map((x) => x.get())[0] }));')],
  ['from the same component', hook('const read = (x) => x.get() * one; return useAnimatedStyle(() => ({ opacity: read(all[0]) }));')],
  ['from the same file', hook('return useAnimatedStyle(() => ({ opacity: read(all[0]) }));', 'const read = (x) => x.get();')],
  ['from another file', hook('return useAnimatedStyle(() => ({ width: clock(all[0].get()) }));')],
])('it finds a plain function %s', (_, code) => {
  expect(plainFunctionsInWorklets(inApp, code).faults).toHaveLength(1);
});

test('it leaves alone what may be called there', () => {
  const before = "import { scheduleOnRN } from 'react-native-worklets'; const read = (x) => { 'worklet'; return x.get(); };";
  const body = 'const tell = () => one(); return useAnimatedStyle(() => { scheduleOnRN(tell); return { opacity: read(all[0]) }; });';
  expect(plainFunctionsInWorklets(inApp, hook(body, before))).toEqual({ worklets: 2, faults: [] });
});
