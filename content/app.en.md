+++
title = "freemapper-transfer: the app for the tablet"
description = "freemapper-transfer fetches a map project from the computer to an Android tablet and sends the changes made in the terrain back."
+++

The Android app fetches a freemapper project from the computer to the tablet. In the terrain you draw with
[OpenOrienteering Mapper](https://www.openorienteering.org/apps/mapper/); afterwards the app sends the changed files
back. It needs no account and no cloud, only the same Wi-Fi. It is still experimental.

<p><a class="button" href="https://github.com/HenryJobst/freemapper-transfer/releases/latest">Newest version on GitHub</a></p>

## Installing

1. Open this page on the tablet, tap the button and download the file `freemapper-transfer-….apk` under "Assets". It runs
   on Android 8 and newer.
2. Tap the file and allow the browser to install apps.
3. Tap "Install".

## Using it

On the computer, freemapper 0.40.0 or newer shares the project:

```sh
freemapper share my-school
```

Then tap "Scan code" in the app and point the camera at the code on the computer. The
[manual of the app](https://github.com/HenryJobst/freemapper-transfer/blob/main/docs/manual/en.md) has the rest.
