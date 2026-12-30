<div align="center">

<img src="docs/icon.png" width="96" alt="ZeroTick Optimizer logo">

# ZeroTick Optimizer

**Measure your game, tune Windows, go back whenever you want.**<br>
79 settings you can read before applying. Original values are saved first and rollback is always free.

[![Website](https://img.shields.io/badge/website-zerotick.app-28d296?style=for-the-badge)](https://zerotick.app)
[![Version](https://img.shields.io/badge/version-7.5.0-1f6feb?style=for-the-badge)](CHANGELOG.md)
[![Platform](https://img.shields.io/badge/Windows-10%20%7C%2011-0078d4?style=for-the-badge&logo=windows&logoColor=white)](https://zerotick.app)
[![Rollback](https://img.shields.io/badge/rollback-always%20free-28d296?style=for-the-badge)](docs/FAQ.md#can-i-undo-everything)
[![Languages](https://img.shields.io/badge/languages-TR%20%7C%20EN%20%7C%20RU%20%7C%20ZH-8b5cf6?style=for-the-badge)](https://zerotick.app)

[**Download**](https://zerotick.app) · [Quick start](#quick-start) · [Why games stutter](#why-games-stutter) · [Features](#features) · [Undo](#undo-your-changes) · [Verify your download](#verify-your-download) · [FAQ](docs/FAQ.md) · [Changelog](CHANGELOG.md) · [Türkçe](README.tr.md)

</div>

![A tour through ZeroTick: Simple view, Dashboard, FPS and Kernel, Privacy and Debloat, GPU and Display, Drivers, Gaming, ZeroMem and Tools](docs/screenshots/en/tour.webp)

<div align="center"><sub>Recorded from the interactive preview on <a href="https://zerotick.app/en/">zerotick.app</a> with sample data.</sub></div>

<details>
<summary><b>More screenshots</b> (click to show them)</summary>

These come from the interactive preview on [zerotick.app](https://zerotick.app/en/) and show sample data. You can click through every tab there without installing anything.

| Privacy & Debloat | Drivers |
|---|---|
| ![Privacy & Debloat](docs/screenshots/en/03_privacy_debloat.webp) | ![Drivers](docs/screenshots/en/05_drivers.webp) |

| Game Benchmark | ZeroMem |
|---|---|
| ![Game Benchmark](docs/screenshots/en/07_game_benchmark.webp) | ![ZeroMem](docs/screenshots/en/08_zeromem.webp) |

Screenshots of the installed app (Turkish) are in the [Turkish README](README.tr.md#ekran-görüntüleri).

</details>

---

ZeroTick is a gaming and low-latency optimizer for Windows 10 and 11. It tunes kernel, scheduler, GPU and privacy settings, cleans standby memory, watches for your games and measures FPS and 1% lows, so you can compare before and after on your own PC.

- **You see every change before it is applied.** Each setting has a tooltip that says what it touches.
- **You can go back.** A setting's original value is saved before it is written.
- **You measure the result yourself.** The built-in benchmark records average FPS, 1% and 0.1% lows and frame times.
- **It respects your setup.** Profiles take your hardware into account, and the Hybrid Core mode keeps WSL2 and Docker working.

> [!NOTE]
> **Original values are saved before the first change, and the rollback tools stay free in every mode.**

---

## Quick start

1. Download `ZeroTick_Optimizer_Setup.exe` from **[zerotick.app](https://zerotick.app)**, the only official source.
2. [Verify the hash](#verify-your-download).
3. Run the installer.

## First run

1. ZeroTick opens on the **Simple view**: a health score and two packages.
2. Pick **Balanced** (keeps your Windows power plan) or **Maximum** (performance power plan) and apply it. The free preview applies the seven [basic settings](#free-preview-and-license); the rest need a license.
3. Restart Windows if ZeroTick asks for it.
4. Play, then compare a **Before** and an **After** run in the game benchmark.
5. Not what you wanted? [Undo your changes](#undo-your-changes).

## Why games stutter

### Memory fills up with cached data
Windows keeps recently used files in standby memory. When it is large and free RAM is low, ZeroMem purges the standby list and leaves the working sets of running games alone.

### Background apps compete with the game
Browsers, launchers and services wake up while you play. Smart Game Mode gives the game foreground priority and puts background apps into EcoQoS.

### The system timer is coarse
ZeroMem can hold the Windows timer at 0.50 ms and shows the live value.

### Capture and telemetry keep running
Background game recording, update sharing and telemetry settings are listed one by one, so you switch off what you do not use.

### Updates switch things back
Guard Mode checks every 20 minutes, never during a game, and applies reverted settings again.

---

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

---

## Undo your changes

| What you want | What to use |
|---|---|
| Undo a Simple view package | **Undo package changes** on the Simple view |
| Restore registry, service, task, power-plan, network and boot settings | **Atomic Rollback** |
| Windows does not start normally | `ZeroTick_Recovery.bat`, which works from Safe Mode |

Rollback covers settings. Cleanup and repair actions are permanent, such as removed apps and deleted temporary files. See [what rollback covers](docs/FAQ.md#can-i-undo-everything).

---

## Requirements

- Windows 10 or 11, 64-bit
- Administrator rights
- Internet connection for license activation and updates

To remove ZeroTick, open *Apps & features* in Windows and uninstall **ZeroTick Optimizer**. Run Atomic Rollback first if you want your original settings back.

---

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

---

> This repository is the public home of ZeroTick Optimizer: documentation, screenshots, release information and support. ZeroTick is proprietary software and is distributed only from [zerotick.app](https://zerotick.app).
