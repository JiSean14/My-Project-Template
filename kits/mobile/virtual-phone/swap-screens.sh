#!/usr/bin/env bash
# Puts the screens of this commit into an app that was built before, as a quick update would, without publishing it.
# Usage: swap-bundle.sh app.apk (run `npm ci` in app first)
set -euo pipefail
apk=$(realpath "$1")
tools=$(ls -d "$ANDROID_HOME"/build-tools/* | sort -V | tail -1)
work=$(mktemp -d)
(cd app && npx expo export --platform android --output-dir "$work/out")
mkdir -p "$work/assets"
cp "$(find "$work/out/_expo/static/js/android" -name '*.hbc' | head -1)" "$work/assets/index.android.bundle"
zip -q -d "$apk" assets/index.android.bundle 'META-INF/*.RSA' 'META-INF/*.SF' 'META-INF/MANIFEST.MF' || true
(cd "$work" && zip -q -0 "$apk" assets/index.android.bundle)
"$tools/zipalign" -f -p 4 "$apk" "$work/aligned.apk"
keytool -genkeypair -keystore "$work/key" -storepass android -keypass android -alias test -dname CN=test -keyalg RSA -validity 30 2>/dev/null
"$tools/apksigner" sign --ks "$work/key" --ks-pass pass:android "$work/aligned.apk"
mv "$work/aligned.apk" "$apk"
