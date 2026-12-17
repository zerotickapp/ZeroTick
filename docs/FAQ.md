# FAQ

## Is ZeroTick safe?
Every change is recorded before it is applied, and nothing is applied until you press the apply button. You can review what each setting does through its tooltip. The Hybrid Core mode is designed to keep virtualization (WSL2, Docker) working.

## Can I undo everything?
Yes. Original Windows values are saved on first use and **Atomic Rollback** restores them. Rollback and the IFEO / QoS removal tools are available in every mode, free of charge. A Safe Mode compatible recovery script (`ZeroTick_Recovery.bat`) is also created, so you can restore settings even if Windows does not start normally.

## Does it work with anti-cheat (Vanguard, EAC, FACEIT)?
Profiles are built to be anti-cheat aware and avoid settings that those systems commonly flag. No optimizer can promise how a third-party anti-cheat will treat a system in the future, so check the game's own guidance if you are unsure, and use the Hybrid Core mode if you want the most conservative set.

## Does Extreme mode break anything?
Extreme turns VBS / HVCI and the hypervisor layer off, so WSL2, Docker and other virtualization features stop working until you roll the change back. If you need them, stay on Hybrid Core.

## Which Windows versions are supported?
Windows 10 and Windows 11 (64-bit). The interface is available in Turkish, English, Russian and Chinese.

## What is ZeroMem?
A background service that purges the Windows standby list only when standby memory is high and free RAM is low. It does not touch the working sets of running games. It also keeps a 0.50 ms timer resolution active while the service runs, and it can keep running from the system tray with a very small memory footprint.

## What does the game benchmark measure?
Average FPS, 1% low FPS and frame times, using Intel PresentMon. It reads Windows event traces and does not inject anything into the game. Run a Before measurement, apply your changes, run an After measurement and compare. Results can be exported as JSON or as a PNG card.

## What is free and what needs a license?
The free preview lets you review all 79 settings and use 29 diagnostic, measurement and maintenance tools, including the game benchmark, ZeroMem, basic maintenance (DNS, temp files, shader cache) and all rollback tools. A one-time lifetime license for one PC unlocks applying the full set of optimizations and the automation features, such as Smart Game Mode and the automatic standby watcher. See [zerotick.app](https://zerotick.app) for the current price and refund terms.

## How do updates work?
The app checks for new versions and verifies the RSA-2048 signature and the SHA-256 of the installer before it installs anything. Updates are free.

## How do I uninstall it?
Open *Apps & features* in Windows, choose **ZeroTick Optimizer** and uninstall. Use Atomic Rollback first if you want your original settings restored.

## Where do I download it, and how do I check the file?
Only from [zerotick.app](https://zerotick.app). Compare the SHA-256 with the value in the [README](../README.md#verify-your-download) or check the file on VirusTotal.

## Is the source code available?
No. The application is closed source. This repository holds documentation, screenshots, release information and the public issue tracker.

## Was it made with AI?
Yes, partly. ZeroTick is built by one developer with the help of AI tools. The settings in it are ones the developer has used, researched, checked for safety and tested personally, and each is listed with a tooltip so you can judge it yourself.

## How do I get help?
Use [Discussions](https://github.com/zerotickapp/zerotick/discussions) for questions, [Issues](https://github.com/zerotickapp/zerotick/issues/new/choose) for bugs, or email support@zerotick.app. Please do not post your license key publicly.
