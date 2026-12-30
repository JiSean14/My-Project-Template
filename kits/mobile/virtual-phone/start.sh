#!/usr/bin/env bash
# Starts a virtual Android phone on one of GitHub's Linux machines. After this step `adb` works in the next ones.
set -uo pipefail
image='system-images;android-34;google_apis;x86_64' # This one also runs apps made for ARM phones.
export PATH="$ANDROID_HOME/cmdline-tools/latest/bin:$ANDROID_HOME/platform-tools:$ANDROID_HOME/emulator:$PATH"
echo "$ANDROID_HOME/platform-tools" >>"$GITHUB_PATH" # For the steps after this one.
# Without this one tool saves the phone where the other does not look.
export ANDROID_AVD_HOME="$HOME/.android/avd"
mkdir -p "$ANDROID_AVD_HOME"

# The phone's storage needs more room than the machine has free. These belong to GitHub's throwaway machine.
sudo rm -rf /usr/share/dotnet /usr/share/swift /opt/ghc /usr/local/.ghcup /opt/hostedtoolcache "$ANDROID_HOME/ndk"

echo 'KERNEL=="kvm", GROUP="kvm", MODE="0666", OPTIONS+="static_node=kvm"' | sudo tee /etc/udev/rules.d/99-kvm.rules
sudo udevadm control --reload-rules && sudo udevadm trigger --name-match=kvm

yes 2>/dev/null | sdkmanager --install emulator "$image" >/dev/null
echo no | avdmanager create avd --force -n phone -k "$image" -d pixel_6
nohup emulator -avd phone -no-window -no-audio -no-boot-anim -no-snapshot -gpu swiftshader_indirect -memory 4096 >emulator.log 2>&1 &
timeout 300 adb wait-for-device shell 'until [ "$(getprop sys.boot_completed)" = 1 ]; do sleep 2; done' ||
  { echo 'The virtual phone did not start'; tail -40 emulator.log; exit 1; }
# A machine this small can be too slow for the phone's own parts, which then ask to be closed.
adb shell settings put global hide_error_dialogs 1
for _ in $(seq 1 30); do
  load=$(adb shell cut -d. -f1 /proc/loadavg | tr -d '\r')
  [ "${load:-9}" -lt 3 ] && break
  sleep 10
done
echo "The phone settled at load $load"
# Touches are written straight to the touch screen, which needs this.
adb root && sleep 3 && adb wait-for-device
