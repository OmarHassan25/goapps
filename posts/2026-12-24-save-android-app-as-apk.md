title: How to save an Android app as an APK before you delete it
date: 2026-12-24
app: apk-extractor
tags: guide
summary: Save the installer of an app that's already on your phone, delete the app, and install it again later without the store.
---
An app can disappear from Google Play, or an update can drop something you use. If the app is still on your phone, you can save its installer as an APK file and put it back later. We ran every step below on an Android 14 phone emulator with a real app: we saved it, deleted it and installed it again.

![Selecting one app in APK Extractor](/img/apk-extractor/guide1.webp) Tap the app, then Backup.
![Choosing a folder](/img/apk-extractor/guide2.webp) Pick a folder inside the storage.
![APK Extractor after the backup finished](/img/apk-extractor/guide3.webp) The app is saved.
![The saved APK in the Files app](/img/apk-extractor/guide4.webp) The file in your folder.

## Save the app

1. Install [APK Extractor](/apps/apk-extractor/) and tap **Third party apps** to hide the apps that came with your phone.
2. Tap the app you want to save, then tap **Backup**.
3. Choose a folder such as Documents and tap **Use this folder**. Android doesn't allow the top of your storage, so it says "Can't use this folder" until you open one.
4. Tap **Show in Files** to see the saved file.

## Install it again

1. Open your Files app and tap the APK.
2. The first time, Android says it isn't allowed to install unknown apps. Tap **Settings** and turn on **Allow from this source**.
3. Go back, tap the file again if you need to, and tap **Install**.
4. Turn **Allow from this source** off again when you're done.

## What the file doesn't hold

- **Your data.** An APK is only the app. Messages, saves and logins aren't in it, so back those up inside the app before you delete it.
- **Paid content.** Apps that check your purchase with Google Play still do that after you reinstall them.
- **Updates.** Saving the same app to the same folder again replaces the older file. Copy the old one somewhere else first if you want to keep both.

Some apps come in several parts. APK Extractor saves those as one `.apks` file, which the Files app can't install. You need an installer that reads that format, such as SAI.

Only install files you saved yourself or got from someone you trust. Google explains the risk on [its help page about app sources](https://support.google.com/android/answer/9457058).
