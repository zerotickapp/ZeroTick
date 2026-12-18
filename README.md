<div align="center">

<img src="docs/icon.png" width="110" alt="ZeroTick Optimizer logo">

# ZeroTick Optimizer

**Safe, fully reversible Windows 10 / 11 gaming and low-latency optimizer.**
Kernel and scheduler tuning, a 0.50 ms timer, GPU tweaks, the ZeroMem standby-RAM cleaner and Smart Game Mode. Every change is backed up first and can be undone.

[![Website](https://img.shields.io/badge/website-zerotick.app-28d296?style=for-the-badge)](https://zerotick.app)
[![Version](https://img.shields.io/badge/version-7.1.0-1f6feb?style=for-the-badge)](CHANGELOG.md)
[![Platform](https://img.shields.io/badge/Windows-10%20%7C%2011-0078d4?style=for-the-badge&logo=windows&logoColor=white)](https://zerotick.app)
[![Rollback](https://img.shields.io/badge/rollback-always%20free-28d296?style=for-the-badge)](docs/FAQ.md#can-i-undo-everything)
[![Languages](https://img.shields.io/badge/languages-TR%20%7C%20EN%20%7C%20RU%20%7C%20ZH-8b5cf6?style=for-the-badge)](https://zerotick.app)

[**Download**](https://zerotick.app) · [Features](#features) · [Screenshots](#screenshots) · [Verify your download](#verify-your-download) · [FAQ](docs/FAQ.md) · [Changelog](CHANGELOG.md) · [Türkçe](README.tr.md)

<img src="docs/screenshots/tr/01_dashboard.png" alt="ZeroTick Optimizer dashboard" width="860">

</div>

> This repository is the public home of ZeroTick Optimizer: documentation, screenshots, release information and support. The application source code is closed and is not published here.

## Why ZeroTick

Most "optimizer" tools change dozens of settings and leave you guessing what happened. ZeroTick is built around the opposite idea:

- **You see every change before it is applied.** Each of the 79 settings has a tooltip that says exactly what it touches, and nothing changes until you press apply.
- **You can always go back.** Original values are saved first, and the rollback tools stay free in every mode. A Safe Mode compatible recovery script is created too.
- **It respects your setup.** Profiles take your hardware into account, defaults are anti-cheat aware, and the Hybrid profile keeps WSL2 and Docker working.

## Features

| | |
|---|---|
| **Atomic Rollback** | Registry, service, scheduled-task, power-plan, network/DNS and BCDEdit changes are recorded and restored from verified backups. `ZeroTick_Recovery.bat` works from Safe Mode. |
| **79 reviewable settings** | 29 FPS & Kernel, 43 Privacy & Debloat and 7 GPU & Display settings, grouped into three modes: `Hybrid Core`, `Custom Matrix` and `Extreme`. |
| **ZeroMem** | Purges the standby list only when standby memory is high and free RAM is low, and leaves the working sets of running games alone. Includes a live 0.50 ms timer lock and a memory history chart. |
| **Smart Game Mode** | Foreground priority, anti-cheat aware handling (Vanguard, EAC, FACEIT) and EcoQoS for background apps. Detects the games installed on your PC. |
| **Game Benchmark** | Measures average FPS, 1% low and frame times with Intel PresentMon (read-only ETW, no injection into the game). Compare a Before and an After run, export JSON or a PNG card. |
| **Tools & Maintenance** | Disk cleanup, startup manager, DISM / SFC repair, selective UWP app removal, File Lock Unlocker, Drift Check, custom DNS, disk and battery health, 30-day stability history and a system report. |
| **Diagnostics** | PCIe / WDDM / VRR state, 8000 Hz RawInput mouse test, live ping, Sleep(1) timer jitter, broken-tweak scanner, ghost PnP scan, USB XHCI topology and a WHQL driver scan. |
| **Hardware aware** | Intel hybrid (P/E cores), AMD X3D, laptop detection, and NVIDIA, AMD and Intel GPU filtering. |
| **Signed updates** | The auto-updater checks an RSA-2048 signature and the SHA-256 of the installer before it installs anything. |
| **Four languages** | Turkish, English, Russian and Chinese. |

### Modes

| Mode | What it is for |
|---|---|
| **Hybrid Core** | A balanced, conservative set. Keeps virtualization (WSL2, Docker) active and stays anti-cheat aware. |
| **Custom Matrix** | You pick every setting yourself, with a tooltip on each item. |
| **Extreme** | Every FPS & Kernel setting except the MPO fix, MSI mode and linear mouse (hardware-sensitive ones follow your PC), including the 0.50 ms timer and network tuning. It turns VBS / HVCI and the hypervisor layer off, so WSL2 and Docker will not run until you roll it back. |

### Free preview and license

One installer covers everything. The free preview lets you review all 79 settings, run the 29 diagnostic, measurement and maintenance tools, use ZeroMem and the game benchmark, and use every rollback tool. A one-time lifetime license (1 PC) unlocks applying the full set of optimizations and the automation features. Current price and refund terms are on [zerotick.app](https://zerotick.app).

## Screenshots

| FPS & Kernel | Privacy & Debloat | GPU & Display |
|---|---|---|
| ![FPS & Kernel](docs/screenshots/tr/02_fps_kernel.png) | ![Privacy & Debloat](docs/screenshots/tr/03_privacy_debloat.png) | ![GPU & Display](docs/screenshots/tr/04_gpu_display.png) |

| Drivers | Gaming | Game Benchmark |
|---|---|---|
| ![Drivers](docs/screenshots/tr/05_drivers.png) | ![Gaming](docs/screenshots/tr/06_gaming.png) | ![Game Benchmark](docs/screenshots/tr/07_game_benchmark.png) |

| ZeroMem | Tools & Maintenance |
|---|---|
| ![ZeroMem](docs/screenshots/tr/08_zeromem.png) | ![Tools & Maintenance](docs/screenshots/tr/09_tools.png) |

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

Release **7.1.0** (Build 7.1.0.0, 4.45 MB):

```
7FB26AB2968AFD0B1EBE0CD803560FE7199D54036E89A6F9FBD94A4F26C86930
```

You can also check the file on [VirusTotal](https://www.virustotal.com/gui/file/7fb26ab2968afd0b1ebe0cd803560fe7199d54036e89a6f9fbd94a4f26c86930). If the hash differs, do not run the file and [tell us](SECURITY.md). The latest hash is always in [`version.json`](version.json).

## About the project

ZeroTick is made by one developer and was built with the help of AI tools (Claude and other models). The settings inside are ones the developer has used, researched, checked for safety and tested personally, and every one of them is listed with a tooltip so you can judge it yourself. That is also why rollback exists: you should never have to take a setting on faith.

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
