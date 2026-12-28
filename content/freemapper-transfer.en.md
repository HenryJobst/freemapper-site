+++
title = "freemapper-transfer"
template = "program.html"
description = "freemapper-transfer fetches a map project from the computer to an Android tablet and sends the changes made in the terrain back."
aliases = ["en/app"]

[extra]
repo = "freemapper-transfer"
role = "To the tablet and back"
lead = "The Android app freemapper-transfer fetches a freemapper project to the tablet and brings the changes made in the terrain back to the computer."
download_note = "The app runs on Android 8 and newer. The checksum shows that the file arrived unchanged."
+++

## What it does

- It connects to the computer by QR code. Without a camera, the address and a six-digit code are enough.
- It puts the project with map, aerial photo and all templates where
  [OpenOrienteering Mapper](https://www.openorienteering.org/apps/mapper/) looks for its maps. You draw in Mapper.
- It sends back only the changed and new files, also GPS tracks and photos.
- If the map was changed on the computer meanwhile, both versions are kept.

It needs neither an account nor a cloud: the computer and the tablet only have to be in the same network.

The app is only for going on in OpenOrienteering Mapper. The generated OCAD file
is edited on mobile devices with the OCAD App instead.

## Installing

1. If it is not there yet, install [OpenOrienteering Mapper](https://github.com/OpenOrienteering/mapper/releases/latest) on the tablet. The
   file ending in `Android-arm64-v8a.apk` fits almost all tablets.
2. Open `freemapper.de/en/app` on the tablet and download the APK file below.
3. Tap the file and, the first time, allow the browser to install apps.
4. Tap "Install", open the app and choose the folder `OOMapper`.

The [manual](@/handbuch/freemapper-transfer/_index.en.md) shows every step with pictures and helps if the installation fails.

## The first transfer

On the computer, freemapper 0.40.0 or newer shares the project:

```sh
freemapper share my-school
```

Tap "Scan code" in the app, point the camera at the code on the computer and fetch the project. The code is in the browser and in the terminal.
