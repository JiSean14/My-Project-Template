#!/usr/bin/env python3
"""Shows that the tools work, on Android's own Settings app. Start your own script from this one.

Each step says what must be different afterwards, and fails when nothing happened."""
import phone

phone.APP = 'com.android.settings'


def words():
    return [found[0] for found in phone.nodes()]


phone.start()
phone.rests('^Network & internet$')
phone.show('Settings')
width, height = phone.size()
middle = width // 2

first = words()
way = (middle, int(height * 0.8), middle, int(height * 0.6))
phone.drag(*way, 1500)
dragged = words()
phone.show('Dragged up')
if dragged == first:
    phone.fail('the drag moved nothing')

phone.start()
phone.rests('^Network & internet$')
longest = phone.flick(*way)
flicked = words()
phone.show('Flicked up')
print(f'The finger waited at most {longest} ms.')
if longest >= 40:
    phone.fail('the finger was too slow for a flick')
if flicked == dragged:
    phone.fail('the flick went no further than a slow drag, so nothing glided on')

phone.start()
phone.rests('^Network & internet$')
# Android draws the way of each finger, so the picture must show two lines.
phone.adb('shell', 'settings', 'put', 'system', 'pointer_location', '1')
phone.pinch(middle, int(height * 0.6), width * 0.3, width * 0.5)
phone.show('Two fingers')
phone.adb('shell', 'settings', 'put', 'system', 'pointer_location', '0')
if words() != first:
    print('Android took the two fingers for a tap here. Your own app must not: see touch-checklist.md.')

phone.start()
phone.rests('^Network & internet$')
phone.tap('^Network & internet$')
phone.wait('^Airplane mode$')
phone.show('Tapped')

frames = phone.film(12, phone.start)
print(f'Filmed {len(frames)} frames.')
if len(frames) < 5:
    phone.fail('the film is empty')
phone.keep('Last frame', frames[-1])
print('\nThe whole way worked.')
