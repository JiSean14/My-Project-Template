#!/usr/bin/env bash
# Installs an app on the phone that start.sh started, opens it, and fails if it closes or shows an error.
# Usage: open-app.sh app.apk com.example.app "Words on its first screen"
# With OFFLINE=1 the phone stays offline, so the app cannot replace its screens with ones that were published before.
set -uo pipefail
apk=$1 id=$2 words=$3
offline() { adb shell dumpsys connectivity | grep -q 'Active default network: none'; }

if [ -n "${OFFLINE:-}" ]; then
  # Turning off only Wi-Fi and data did not last: a phone that found its SIM card later went online again.
  adb shell cmd connectivity airplane-mode enable
  for _ in $(seq 1 20); do offline && break; sleep 2; done
  offline || { echo 'The virtual phone stayed online'; exit 1; }
fi
adb install -g "$apk" || exit 1
# React Native looks inside the APK for the parts of the phone's own chip. An app with only ARM ones has to be
# unpacked first. On an ARM phone this is not needed.
if unzip -l "$apk" | grep -q 'lib/arm64-v8a/' && ! unzip -l "$apk" | grep -q 'lib/x86_64/'; then
  unpacked=$(mktemp -d)
  unzip -qj "$apk" 'lib/arm64-v8a/*' -d "$unpacked"
  libs="$(dirname "$(adb shell pm path "$id" | head -1 | cut -d: -f2 | tr -d '\r')")/lib/arm64"
  adb shell mkdir -p "$libs"
  adb push "$unpacked/." "$libs/" | tail -1
  adb shell "chmod -R 755 '$libs' && restorecon -R '$libs'"
fi
adb logcat -c
adb shell monkey -p "$id" -c android.intent.category.LAUNCHER 1 >/dev/null
screen=''
for _ in $(seq 1 24); do
  sleep 5
  adb shell rm -f /sdcard/screen.xml
  adb shell uiautomator dump /sdcard/screen.xml >/dev/null 2>&1
  screen=$(adb shell cat /sdcard/screen.xml 2>/dev/null)
  grep -q "$words" <<<"$screen" && break
done
echo "On the screen: $(grep -oE '(text|content-desc)="[^"]+"' <<<"$screen" | tr '\n' ' ')"
adb shell pidof "$id" >/dev/null && alive=yes || alive=no
if [ $alive = yes ] && grep -q "$words" <<<"$screen"; then
  if [ -n "${OFFLINE:-}" ] && ! offline; then echo 'The virtual phone went online again'; exit 1; fi
  echo 'The app opened.'
  exit 0
fi
echo "The app did not open. Still running: $alive"
adb logcat -d -b crash | tail -80
adb logcat -d '*:E' | tail -80
exit 1
