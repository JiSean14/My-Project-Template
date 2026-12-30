# Touch checklist

For anything a finger moves: dragging, swiping, flicking, pinching, or several fingers doing something else than one.

## Before building: look for skills

1. Search GitHub and other open source platforms for skills about it, for **both iOS and Android**. Search each time, as new ones appear.
2. Read what you find, and check its license. Do not run anything from it.
3. Ask the owner before adding it.
4. Write in the pull request what you searched, found and used, also when it was nothing.

Already here: the `gestures` and `animations` skills.

## Before testing

Write all of these for the first check, not one at a time after each failure. Most have found a real fault, or a check that proved nothing.

- [ ] **Slow drag:** the thing moves exactly as far as the finger. Android starts counting only once it is sure of a drag, so the first part can get lost, on a slow phone as much as half.
- [ ] **Flick:** it glides on after the finger leaves. `adb shell input swipe` stops its finger before lifting it, so with it nothing ever glides. Use `flick` in [phone.py](virtual-phone/phone.py).
- [ ] **Two fingers:** a quick, even pinch across it changes nothing, whichever finger leaves last. Android can take such a pinch for a tap, as the middle of the two stays still.
- [ ] **Tap and wrong way:** a tap does what it should, and a drag across it scrolls without changing anything.
- [ ] **Sideways:** all of it again with the phone turned.
- [ ] **Busy phone:** touches while the app is still drawing.
- [ ] **Just opened:** the very first tap after the app starts, and nothing moves as it opens. Film it.
- [ ] **Two at once:** moving one thing while another still glides must not undo either.
- [ ] **Largest text:** nothing is cut off.
- [ ] **Screen reader:** the same can be done without dragging.
- [ ] **On film:** nothing blinks, leaps or goes empty between start and end.

Undo each fix once and see that a test fails. An iPhone decides differently about second fingers and about when a drag begins, so do all of it again there. How it feels only a person's thumb can say.
