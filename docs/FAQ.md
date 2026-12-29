# FAQ

## Is ZeroTick safe?
The original value of a setting is recorded before it is changed, and no setting changes until you apply it. You can review what each setting does through its tooltip. The Hybrid Core mode is designed to keep virtualization (WSL2, Docker) working.

## Can I undo everything?
You can undo every setting change. Original Windows values are saved before the first change and **Atomic Rollback** restores them. Rollback and the IFEO / QoS removal tools are available in every mode, free of charge. A Safe Mode compatible recovery script (`ZeroTick_Recovery.bat`) is also created, so you can restore settings even if Windows does not start normally.

Rollback covers settings. Cleanup and repair actions are permanent: removed apps (you can reinstall them from the Microsoft Store), deleted temporary files, a Winsock reset, DISM / SFC repairs and removed ghost devices. Before a driver install, ZeroTick tries to create a System Restore Point.

## Does it work with anti-cheat (Vanguard, EAC, FACEIT)?
Profiles are built to be anti-cheat aware and avoid settings that those systems commonly flag. Each anti-cheat sets its own rules and can change them, so follow the game's own guidance. Hybrid Core is the most conservative set.

## What does Extreme mode change?
Extreme applies the widest ready-made set of FPS & Kernel settings and turns VBS / HVCI and the hypervisor layer off. WSL2, Docker and other virtualization features need that layer, so choose Hybrid Core if you use them. Rolling back restores their original state.

## Which Windows versions are supported?
Windows 10 and Windows 11 (64-bit). The interface is available in Turkish, English, Russian and Chinese.

## What is ZeroMem?
The memory tab. It shows free, standby and in-use memory over time and lets you purge the Windows standby list by hand for free. With a license, an automatic watcher purges it only when standby memory is high and free RAM is low, and a lock keeps the 0.50 ms timer resolution active. It does not touch the working sets of running games and can keep running from the system tray (about 10 MB).

## What is Guard Mode?
Windows updates and other programs sometimes revert settings. Guard Mode checks every 20 minutes, never during a game, and applies the reverted ones again. For VBS and the hypervisor it only notifies you. It needs a license and can be switched off at any time. While it is on, the app stays fully loaded in the tray instead of switching to the ~10 MB light tray.

## What is the difference between the Simple and Advanced views?
The Simple view is one screen with two packages, Balanced and Maximum. It never changes security protections or removes apps, and it changes the refresh rate only when you press its own button. The Advanced view shows all 79 settings and every tool. You can switch between them at any time.

## What does the game benchmark measure?
Average FPS, 1% and 0.1% low FPS and frame times, using Intel PresentMon. It reads Windows event traces and does not inject anything into the game. Run a Before measurement, apply your changes, run an After measurement and compare. Results can be exported as JSON or as a PNG card.

## What is free and what needs a license?
The free preview lets you review all 79 settings and use 29 diagnostic, measurement and maintenance tools, including the game benchmark, ZeroMem, basic maintenance (DNS, temp files, shader cache) and all rollback tools. It also applies seven basic settings (background game recording, windowed game optimization (Windows 11), Game Mode, update sharing, sponsored apps, the Sticky Keys shortcut and the taskbar Widgets) and can create a restore point. A one-time lifetime license for one PC unlocks applying the full set of optimizations and the automation features, such as Smart Game Mode, Guard Mode and the automatic standby watcher. The license is US$4.99 (taxes may apply) and is activated with a code. After a clean Windows reinstall on the same PC, activate again with the same code. See [pricing](https://zerotick.app/pricing) and [refund terms](https://zerotick.app/refunds).

## How do updates work?
The app checks for a new version two minutes after it starts and every six hours, then shows a banner. Nothing is installed until you start the update. The RSA-2048 signature and the SHA-256 of the installer are verified first. Updates are free.

## How do I uninstall it?
Open *Apps & features* in Windows, choose **ZeroTick Optimizer** and uninstall. Use Atomic Rollback first if you want your original settings restored.

## Where do I download it, and how do I check the file?
Only from [zerotick.app](https://zerotick.app). Compare the SHA-256 with the value in the [README](../README.md#verify-your-download) or check the file on VirusTotal.

## Is the source code available?
ZeroTick is proprietary software and its source code is not published. This repository holds documentation, screenshots, release information and the public issue tracker.

## Who develops ZeroTick?
ZeroTick is made by one developer, who also uses AI tools in development. The developer has used, researched, checked for safety and personally tested the settings in it. Each one is listed with a tooltip that says what it changes.

## How do I get help?
Use [Discussions](https://github.com/zerotickapp/zerotick/discussions) for questions, [Issues](https://github.com/zerotickapp/zerotick/issues/new/choose) for bugs, or email support@zerotick.app. Please do not post your license key publicly.
