"""Uses an app on the virtual phone that start.sh started, the way a person would. Import it from a script of your own:

  import phone
  phone.APP = 'com.example.app'
  phone.tap('^Save$')
  phone.show('Saved')

`show` prints what is on the screen, and a small picture as text, because the log is all that can be read from outside
GitHub. `results.py` turns those back into pictures. `fail` ends the run with the reason and the phone's log.
"""
import base64
import pathlib
import re
import struct
import subprocess
import sys
import tempfile
import time
import xml.etree.ElementTree as ET
from io import BytesIO

from PIL import Image

APP = ''


def adb(*args, binary=False):
    done = subprocess.run(['adb', *args], capture_output=True, timeout=60)
    return done.stdout if binary else done.stdout.decode(errors='replace')


def nodes():
    """What a screen reader reaches: (words, middle x, middle y, box)."""
    for _ in range(4):
        # While something moves the dump can fail, and the last screen would be read as this one.
        adb('shell', 'rm', '-f', '/sdcard/screen.xml')
        adb('shell', 'uiautomator', 'dump', '--compressed', '/sdcard/screen.xml')
        text = adb('shell', 'cat', '/sdcard/screen.xml')
        try:
            tree = ET.fromstring(text)
            break
        except ET.ParseError:
            time.sleep(1)
    else:
        return []
    found = []
    for node in tree.iter('node'):
        words = node.get('content-desc') or node.get('text')
        box = [int(n) for n in re.findall(r'\d+', node.get('bounds', ''))]
        if words and len(box) == 4:
            found.append((words, (box[0] + box[2]) // 2, (box[1] + box[3]) // 2, box))
    return found


def keep(name, picture):
    """Pictures travel in the log, where `results.py` finds them."""
    picture = picture.convert('RGB')
    picture.thumbnail((360, 800))
    small = BytesIO()
    picture.save(small, 'JPEG', quality=55)
    print(f'PICTURE {name}: {base64.b64encode(small.getvalue()).decode()}', flush=True)


def picture():
    return Image.open(BytesIO(adb('exec-out', 'screencap', '-p', binary=True)))


def show(step):
    print(f'\n== {step} ({time.strftime("%H:%M:%S")})\n   ' + ' | '.join(words for words, *_ in nodes()), flush=True)
    keep(step, picture())


def fail(message):
    show('FAILED')
    print(f'FAILED: {message}')
    # The start says what went wrong and where, and so does each cause below it.
    crash = adb('logcat', '-d', '-b', 'crash').splitlines()
    print('\n'.join(crash[:60]))
    print('\n'.join(line for number, line in enumerate(crash) if any('Caused by' in one for one in crash[max(0, number - 12):number + 1])))
    print('\n'.join(adb('logcat', '-d', '*:W').splitlines()[-150:]))
    sys.exit(1)


def wait(pattern, seconds=30, last=False):
    """The first match, or the last: what lies on top comes last."""
    end = time.time() + seconds
    while time.time() < end:
        found = [node for node in nodes() if re.search(pattern, node[0])]
        if found:
            return found[-1 if last else 0]
        if not adb('shell', 'pidof', APP).strip():
            fail('the app closed')
        time.sleep(1)
    fail(f'"{pattern}" never came')


def tap(pattern, seconds=30, at=None, last=False):
    _, x, y, box = wait(pattern, seconds, last)
    if at is not None:
        x = int(box[0] + (box[2] - box[0]) * at)
    adb('shell', 'input', 'tap', str(x), str(y))
    time.sleep(1.5)


def start():
    """Closes the app fully and opens it again."""
    adb('shell', 'am', 'force-stop', APP)
    time.sleep(3)  # Android slides the closed app away first. A film would take that for things that move.
    adb('shell', 'monkey', '-p', APP, '-c', 'android.intent.category.LAUNCHER', '1')


def rests(pattern, seconds=30):
    """Like `wait`, once it has stopped moving. A tap on something that still moves can miss."""
    end = time.time() + seconds
    before = wait(pattern, seconds)
    while time.time() < end:
        now = wait(pattern, seconds)
        if now[1:3] == before[1:3]:
            return now
        before = now
    fail(f'"{pattern}" did not come to rest')


def drag(x, y, to_x, to_y, milliseconds, hold=0):
    """One finger that stops before it leaves, so nothing glides on. With `hold` it rests that many seconds first."""
    if not hold:
        adb('shell', 'input', 'swipe', *map(str, (x, y, to_x, to_y, milliseconds)))
    else:
        steps = [('DOWN', x, y)]
        steps += [('MOVE', x + (to_x - x) * n // 12, y + (to_y - y) * n // 12) for n in range(1, 13)] + [('UP', to_x, to_y)]
        adb('shell', '; '.join(f'input motionevent {kind} {a} {b}' + (f'; sleep {hold}' if kind == 'DOWN' else '') for kind, a, b in steps))
    time.sleep(2)


def size():
    """The width and height of the screen."""
    return tuple(map(int, re.findall(r'(\d+)x(\d+)', adb('shell', 'wm', 'size'))[-1]))


def touch_screen():
    """The phone has several, one for each display. The first belongs to the one in use."""
    found, path, label = [], None, ''
    for line in adb('shell', 'getevent', '-pl').splitlines():
        if line.startswith('add device'):
            path = line.split()[-1]
        elif line.strip().startswith('name:'):
            label = line.split('"')[1]
        elif 'ABS_MT_POSITION_X' in line:
            found.append((label, path, int(re.search(r'max (\d+)', line)[1])))
    print('Touch screens:', found, flush=True)
    if not found:
        fail('no touch screen')
    _, path, most = next((one for one in found if one[0].endswith('_1')), found[0])
    return path, most


def touch(steps):
    """Real fingers. Each step is a list of places, one for each finger that is down, or None for one that is not.

    At most 64 steps, 12 ms apart. Returns how long it took and the longest wait between two, in ms. Android takes a
    finger that waits 40 ms for a resting one, so a longer wait means that a flick was none.
    """
    device, most = touch_screen()
    width, height = size()
    down = [False, False]
    with tempfile.TemporaryDirectory() as folder:
        for number, step in enumerate(steps):
            out = b''
            def event(kind, code, value):
                nonlocal out
                out += struct.pack('<qqHHi', 0, 0, kind, code, value)
            for slot, place in enumerate(step):
                if place is None and not down[slot]:
                    continue
                event(3, 0x2F, slot)
                if place is None:
                    event(3, 0x39, -1)
                    down[slot] = False
                    continue
                if not down[slot]:
                    event(3, 0x39, 100 + slot)
                    down[slot] = True
                event(3, 0x35, int(place[0] * most / width))
                event(3, 0x36, int(place[1] * most / height))
                event(3, 0x3A, 50)
            if any(down) and not getattr(touch, 'key', False):
                event(1, 0x14A, 1)
                touch.key = True
            if not any(down) and getattr(touch, 'key', False):
                event(1, 0x14A, 0)
                touch.key = False
            event(0, 0, 0)
            pathlib.Path(folder, f'{number:03}').write_bytes(out)
        adb('shell', 'rm', '-rf', '/data/local/tmp/fingers')
        adb('push', folder, '/data/local/tmp/fingers')
    with tempfile.TemporaryDirectory() as folder:
        source = pathlib.Path(__file__).with_name('quick-finger.c')
        subprocess.run(['gcc', '-static', '-O2', '-o', f'{folder}/quick-finger', str(source)], check=True)
        adb('push', f'{folder}/quick-finger', '/data/local/tmp/quick-finger')
    adb('shell', 'chmod', '755', '/data/local/tmp/quick-finger')
    said = adb('shell', f'/data/local/tmp/quick-finger {device} /data/local/tmp/fingers/* 2>&1; echo "end $?"')
    times = re.match(r'(\d+) (\d+)\s+end 0', said)
    if not times:
        fail(f'the quick finger did not work: {said}')
    return int(times[1]), int(times[2])


def flick(x, y, to_x, to_y, steps=10):
    """One finger that is still moving when it leaves, so the thing glides on. Returns the longest wait, in ms."""
    _, longest = touch([[(x + (to_x - x) * n / steps, y + (to_y - y) * n / steps)] for n in range(steps + 1)] + [[None]])
    time.sleep(2)
    return longest


def pinch(x, y, start, end, last=1, steps=12):
    """Two fingers side by side around a place, from one distance to another. `last` is the finger that leaves last."""
    def at(apart):
        return [(x - apart / 2, y), (x + apart / 2, y)]
    path = [at(start + (end - start) * n / steps) for n in range(steps + 1)]
    moves = [[path[0][0], None]] + path + [[place if finger == last else None for finger, place in enumerate(path[-1])], [None, None]]
    touch(moves)
    time.sleep(2)


def film(seconds, act):
    """Films while `act()` runs, and gives every frame in order. Needs ffmpeg. Still pictures miss what blinks."""
    recorder = subprocess.Popen(['adb', 'shell', 'screenrecord', '--time-limit', str(seconds), '--size', '540x1200', '/sdcard/film.mp4'])
    time.sleep(1.5)
    act()
    recorder.wait()
    with tempfile.TemporaryDirectory() as folder:
        adb('pull', '/sdcard/film.mp4', f'{folder}/film.mp4')
        subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{folder}/film.mp4', '-fps_mode', 'passthrough', f'{folder}/%05d.png'], check=True)
        frames = []
        for name in sorted(pathlib.Path(folder).glob('*.png')):
            with Image.open(name) as frame:
                frames.append(frame.convert('RGB'))
        return frames
