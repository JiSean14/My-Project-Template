#!/usr/bin/env python3
"""Waits for the newest check of the commit you are on, prints what it saw, and saves its log and pictures.

  results.py "Virtual phone" folder        The first is the name of the workflow. Exit code 1 when the check failed.
"""
import base64
import json
import pathlib
import re
import subprocess
import sys
import time

if len(sys.argv) != 3:
    sys.exit(__doc__)


def out(*command):
    return subprocess.run(command, check=True, capture_output=True, text=True).stdout


name, folder = sys.argv[1], pathlib.Path(sys.argv[2])
repo = re.search(r'([^/:]+/[^/]+?)(?:\.git)?/?$', out('git', 'remote', 'get-url', 'origin').strip())[1]
sha = out('git', 'rev-parse', 'HEAD').strip()


def api(path):
    return json.loads(out('gh', 'api', f'repos/{repo}/actions/{path}'))


until = time.time() + 100 * 60
while True:
    runs = [run for run in api(f'runs?head_sha={sha}&per_page=50')['workflow_runs'] if run['name'] == name]
    if runs and runs[0]['status'] == 'completed':
        break
    if time.time() > until:
        sys.exit(f'No finished "{name}" for {sha[:7]}: {runs[0]["status"] if runs else "never started"}')
    time.sleep(30)

folder.mkdir(parents=True, exist_ok=True)
for job in api(f'runs/{runs[0]["id"]}/jobs?per_page=50')['jobs']:
    print(f'\n{job["name"]}: {job["conclusion"]}')
    file = re.sub('[^A-Za-z0-9]+', '-', job['name'])
    lines = [line[29:] for line in out('gh', 'api', f'repos/{repo}/actions/jobs/{job["id"]}/logs').splitlines()]
    (folder / f'{file}.txt').write_text('\n'.join(line for line in lines if not line.startswith('PICTURE ')))
    for number, line in enumerate(lines):
        found = re.match(r'PICTURE (.*?): ([A-Za-z0-9+/=]{200,})$', line)
        if found:
            step = re.sub('[^A-Za-z0-9]+', '-', found[1])
            (folder / f'{file}-{number:05}-{step}.jpg').write_bytes(base64.b64decode(found[2]))
        elif re.match(r'== |FAILED|The ', line):
            print('  ', line[:200])
print(f'\n{runs[0]["html_url"]}\nPictures and logs: {folder}')
sys.exit(runs[0]['conclusion'] != 'success')
