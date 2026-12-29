<div align="center">

<img src="docs/icon.png" width="110" alt="ZeroTick Optimizer logo">

# ZeroTick Optimizer

**Windows 10 / 11 gaming and low-latency optimizer that measures, backs up and rolls back.**
Kernel and scheduler tuning, a 0.50 ms timer, GPU settings, the ZeroMem standby-RAM cleaner, Smart Game Mode and Guard Mode. Original setting values are saved first, so you can go back in one click.

[![Website](https://img.shields.io/badge/website-zerotick.app-28d296?style=for-the-badge)](https://zerotick.app)
[![Version](https://img.shields.io/badge/version-7.5.0-1f6feb?style=for-the-badge)](CHANGELOG.md)
[![Platform](https://img.shields.io/badge/Windows-10%20%7C%2011-0078d4?style=for-the-badge&logo=windows&logoColor=white)](https://zerotick.app)
[![Rollback](https://img.shields.io/badge/rollback-always%20free-28d296?style=for-the-badge)](docs/FAQ.md#can-i-undo-everything)
[![Languages](https://img.shields.io/badge/languages-TR%20%7C%20EN%20%7C%20RU%20%7C%20ZH-8b5cf6?style=for-the-badge)](https://zerotick.app)

[**Download**](https://zerotick.app) · [Features](#features) · [Screenshots](#screenshots) · [Verify your download](#verify-your-download) · [FAQ](docs/FAQ.md) · [Changelog](CHANGELOG.md) · [Türkçe](README.tr.md)

<img src="docs/screenshots/en/00_simple_view.webp" alt="ZeroTick Optimizer Simple view with Balanced and Maximum packages" width="860">

</div>

> This repository is the public home of ZeroTick Optimizer: documentation, screenshots, release information and support. ZeroTick is proprietary software and is distributed only from [zerotick.app](https://zerotick.app).

## Why ZeroTick

ZeroTick is a Windows optimizer built around three ideas:

- **You see every change before it is applied.** Each of the 79 settings has a tooltip that says exactly what it touches, and nothing changes until you apply it.
- **You can go back.** Original values are saved before a setting is written, and the rollback tools stay free in every mode. A Safe Mode compatible recovery script is created too. The FAQ explains [what rollback covers](docs/FAQ.md#can-i-undo-everything).
- **It respects your setup.** Profiles take your hardware into account, defaults are anti-cheat aware, and the Hybrid profile keeps WSL2 and Docker working.

## Features

| | |
|---|---|
| **Simple view** | New installs open on one screen: a health score, two packages (Balanced and Maximum), automatic game boost and one-click maintenance. The full interface is one click away as the Advanced view. |
| **Atomic Rollback** | Registry, service, scheduled-task, power-plan, network/DNS and BCDEdit changes are recorded and restored from verified backups. `ZeroTick_Recovery.bat` works from Safe Mode. |
| **79 reviewable settings** | 29 FPS & Kernel, 43 Privacy & Debloat and 7 GPU & Display settings, grouped into three modes: `Hybrid Core`, `Custom Matrix` and `Extreme`. |
| **ZeroMem** | Purges the standby list only when standby memory is high and free RAM is low, and leaves the working sets of running games alone. Includes a live 0.50 ms timer lock and a memory history chart. |
| **Smart Game Mode** | Foreground priority, anti-cheat aware handling (Vanguard, EAC, FACEIT) and EcoQoS for background apps. Detects the games installed on your PC. Four per-game settings (CPU priority, graphics card, fullscreen optimizations, network priority) are switched on or off for each game in one place. |
| **Guard Mode** | Checks every 20 minutes, never during a game, for settings that Windows or another program reverted and applies them again. For VBS and the hypervisor it only notifies you. |
| **Game Benchmark** | Measures average FPS, 1% and 0.1% low FPS and frame times with Intel PresentMon (read-only ETW, no injection into the game). Compare a Before and an After run, export JSON or a PNG card. |
| **Tools & Maintenance** | Disk cleanup, startup manager, DISM / SFC repair, selective UWP app removal, File Lock Unlocker, Drift Check, custom DNS, disk and battery health, 30-day stability history and a system report. |
| **Diagnostics** | PCIe / WDDM / VRR state, 8000 Hz RawInput mouse test, live ping, Sleep(1) timer jitter, broken-tweak scanner, ghost PnP scan, USB XHCI topology and a WHQL driver scan. |
| **Hardware aware** | Intel hybrid (P/E cores), AMD X3D, laptop detection, and NVIDIA, AMD and Intel GPU filtering. |
| **Signed updates** | The app looks for a new build in the background and shows a banner. When you start the update, it checks the RSA-2048 signature and the SHA-256 of the installer before installing. |
| **Four languages** | Turkish, English, Russian and Chinese. |

### Modes

| Mode | What it is for |
|---|---|
| **Hybrid Core** | A balanced, conservative set. Keeps virtualization (WSL2, Docker) active and stays anti-cheat aware. |
| **Custom Matrix** | You pick every setting yourself, with a tooltip on each item. |
| **Extreme** | Every FPS & Kernel setting except the MPO fix, MSI mode and linear mouse (hardware-sensitive ones follow your PC), including the 0.50 ms timer and network tuning. It runs with VBS / HVCI and the hypervisor layer off; choose Hybrid Core if you use WSL2 or Docker. |

### Free preview and license

One installer covers everything. The free preview lets you review all 79 settings, run the 29 diagnostic, measurement and maintenance tools, clean standby memory by hand, run the game benchmark and use every rollback tool. It also applies seven basic settings: background game recording, windowed game optimization (Windows 11), Game Mode, update sharing, sponsored apps, the Sticky Keys shortcut and the taskbar Widgets. A one-time lifetime license (US$4.99, 1 PC, taxes may apply) unlocks applying the other settings and the automation features: Smart Game Mode, Guard Mode, the timer lock and the automatic standby watcher. See [pricing](https://zerotick.app/pricing) and [refund terms](https://zerotick.app/refunds).

## Screenshots

These come from the interactive preview on [zerotick.app](https://zerotick.app/en/) and show sample data. You can click through every tab there without installing anything.

| Privacy & Debloat | Drivers |
|---|---|
| ![Privacy & Debloat](docs/screenshots/en/03_privacy_debloat.webp) | ![Drivers](docs/screenshots/en/05_drivers.webp) |

| Game Benchmark | ZeroMem |
|---|---|
| ![Game Benchmark](docs/screenshots/en/07_game_benchmark.webp) | ![ZeroMem](docs/screenshots/en/08_zeromem.webp) |

Screenshots of the installed app (Turkish) are in the [Turkish README](README.tr.md#ekran-görüntüleri).

## Get ZeroTick

1. Download the installer from **[zerotick.app](https://zerotick.app)**, the only official source.
2. [Verify the hash](#verify-your-download).
3. Run `ZeroTick_Optimizer_Setup.exe`.

To remove it, open *Apps & features* in Windows and uninstall **ZeroTick Optimizer**. Run Atomic Rollback first if you want your original settings back.

## Verify your download

Compare the SHA-256 of the file you downloaded with the value below.

```powershell
Get-FileHash .\ZeroTick_Optimizer_Setup.exe -Algorithm SHA256
```

Release **7.5.0** (Build 7.5.0.0, 5.79 MB):

```
1F70ECA5B85ECC3E68F5A8315C6027877E12CD42FB9AFE9BC1F979642B708643
```

You can also check the file on [VirusTotal](https://www.virustotal.com/gui/file/1f70eca5b85ecc3e68f5a8315c6027877e12cd42fb9afe9bc1f979642b708643). The installer does not carry a code-signing certificate yet, so Windows SmartScreen may show an "Unknown publisher" notice on first run. A matching hash confirms that you have the original file. If it differs, delete the file, download it again from zerotick.app and [tell us](SECURITY.md). The latest hash is always in [`version.json`](version.json).

## Guides

- [Measure FPS and 1% lows](https://zerotick.app/features/fps-benchmark)
- [Standby RAM: when cleaning helps](https://zerotick.app/features/standby-ram-cleaner)
- [Windows 11 privacy and background settings](https://zerotick.app/features/windows-11-debloat)
- [WHQL driver updates](https://zerotick.app/features/whql-driver-updater)
- [Security, rollback and anti-cheat](https://zerotick.app/security)

## About the project

ZeroTick is made by one developer, who also uses AI tools in development. The developer has used, researched, checked for safety and personally tested the settings inside. Each one is listed with a tooltip that says what it changes, and its original value is saved so you can go back.

## Support & feedback

- **Questions and ideas:** [Discussions](https://github.com/zerotickapp/zerotick/discussions)
- **Bugs and feature requests:** [open an issue](https://github.com/zerotickapp/zerotick/issues/new/choose)
- **Security reports:** see [SECURITY.md](SECURITY.md)
- **Email:** support@zerotick.app
- **Change history:** [CHANGELOG.md](CHANGELOG.md)

Please do not post your license key publicly.

## Third-party components

ZeroTick bundles the Intel-signed open-source [PresentMon](https://github.com/GameTechDev/PresentMon) 2.6.1 binary (MIT license) for FPS measurement. See the notices on [zerotick.app](https://zerotick.app/third-party-notices.txt).

## License

All rights reserved. See [LICENSE](LICENSE) and the [terms](https://zerotick.app/terms).
