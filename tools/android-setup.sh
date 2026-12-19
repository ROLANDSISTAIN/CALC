#!/usr/bin/env bash
# Ajuste le projet Android généré par `npx cap add android` : icône, couleurs, numéro de version.
set -euo pipefail
RES=android/app/src/main/res
for d in mdpi hdpi xhdpi xxhdpi xxxhdpi; do
  cp tools/icons/$d/ic_launcher.png tools/icons/$d/ic_launcher_round.png tools/icons/$d/ic_launcher_foreground.png "$RES/mipmap-$d/"
done
sed -i 's/#FFFFFF/#0F1030/' "$RES/values/ic_launcher_background.xml"
STY="$RES/values/styles.xml"
sed -i 's#<item name="android:background">@drawable/splash</item>#<item name="android:background">@color/ic_launcher_background</item>\n        <item name="windowSplashScreenBackground">@color/ic_launcher_background</item>#' "$STY"
sed -i 's#<item name="android:background">@null</item>#&\n        <item name="android:statusBarColor">@color/ic_launcher_background</item>\n        <item name="android:navigationBarColor">@color/ic_launcher_background</item>#' "$STY"
sed -i "s/versionCode 1/versionCode ${RUN_NUMBER:-1}/; s/versionName \"1.0\"/versionName \"1.${RUN_NUMBER:-0}\"/" android/app/build.gradle
