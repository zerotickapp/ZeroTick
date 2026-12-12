<div align="center">

<img src="docs/icon.png" width="110" alt="ZeroTick Optimizer logo">

# ZeroTick Optimizer

**Safe, fully reversible Windows 10 / 11 gaming and low-latency optimizer.**
Kernel and scheduler tuning, 0.50 ms timer, GPU tweaks, ZeroMem standby-RAM cleaner and Smart Game Mode. Every change is backed up and can be undone.

[![Website](https://img.shields.io/badge/website-zerotick.app-28d296?style=for-the-badge)](https://zerotick.app)
[![Version](https://img.shields.io/badge/version-7.0-1f6feb?style=for-the-badge)](https://github.com/zerotickapp/zerotick/releases)
[![Platform](https://img.shields.io/badge/Windows-10%20%7C%2011-0078d4?style=for-the-badge&logo=windows&logoColor=white)](https://zerotick.app)
[![Rollback](https://img.shields.io/badge/rollback-always%20free-28d296?style=for-the-badge)](docs/FAQ.md#can-i-undo-everything)

[**Download**](https://zerotick.app) · [Features](#features) · [Screenshots](#screenshots) · [Verify your download](#verify-your-download) · [FAQ](docs/FAQ.md) · [Türkçe](#türkçe)

<img src="docs/screenshots/01_dashboard_EN.png" alt="ZeroTick Optimizer dashboard" width="860">

</div>

> This repository is the public home of ZeroTick Optimizer: documentation, screenshots, release information and support. The application source code is closed and is not published here.

## Why ZeroTick

Most "optimizer" tools change dozens of settings and leave you guessing what happened. ZeroTick is built around the opposite idea:

- **You see every change before it is applied.** Each of the 62 settings has a tooltip that says exactly what it touches.
- **You can always go back.** Original values are saved first, and the rollback tools are free in every mode.
- **It respects your setup.** Hardware-aware profiles, anti-cheat-aware defaults, and WSL2 / Docker stay working in the Hybrid profile.

## Features

| | |
|---|---|
| **Atomic Rollback** | Registry, service, scheduled-task, power-plan, network/DNS and BCDEdit changes are recorded and restored from verified backups. A Safe Mode compatible recovery script is included. |
| **62 reviewable settings** | 29 FPS & Kernel, 26 Privacy & Debloat, 7 GPU & Display. Choose the `Hybrid`, `Extreme` or `Custom` profile. |
| **ZeroMem** | Purges the standby list only when it is actually needed and leaves active game working sets alone. Includes a live 0.50 ms timer service. |
| **Smart Game Mode** | Foreground priority, anti-cheat-aware handling (Vanguard / EAC / FACEIT) and EcoQoS for background apps. |
| **Game Benchmark** | Measures FPS and frame times with Intel PresentMon and exports JSON / PNG reports. |
| **Diagnostics** | PCIe / WDDM state, RawInput mouse-rate test, ping test, broken-tweak scanner, ghost PnP scan, USB topology and WHQL driver scan. |
| **Hardware aware** | Intel hybrid (P/E cores), AMD X3D, laptop detection, NVIDIA / AMD / Intel GPU filtering. |
| **Safe updates** | Updates are verified with SHA-256 before they are used. |

## Screenshots

| FPS & Kernel | Privacy & Debloat | GPU & Display |
|---|---|---|
| ![FPS and kernel settings](docs/screenshots/02_fps_kernel_1.png) | ![Privacy and debloat](docs/screenshots/03_privacy_debloat.png) | ![GPU and display](docs/screenshots/04_gpu_display.png) |

| Game Benchmark | ZeroMem & System Specs | Health Auditor |
|---|---|---|
| ![Game benchmark](docs/screenshots/06_game_benchmark_1.png) | ![ZeroMem and specs](docs/screenshots/07_zeromem_specs_1.png) | ![Health auditor](docs/screenshots/09_health_auditor.png) |

## Get ZeroTick

1. Download the installer from **[zerotick.app](https://zerotick.app)** (the only official source).
2. [Verify the hash](#verify-your-download).
3. Run `ZeroTick_Optimizer_Setup.exe`.

The free preview lets you review every setting, run diagnostics and use ZeroMem and the rollback tools. A license unlocks applying the full set of optimizations. See the website for current pricing.

## Verify your download

Compare the SHA-256 of the file you downloaded with the value below.

```powershell
Get-FileHash .\ZeroTick_Optimizer_Setup.exe -Algorithm SHA256
```

Release **7.0**:

```
E7D67643ECC556B7C8CB7758D50A5361AB45BD62322F5C190D221D029A9911E6
```

If the hash differs, do not run the file and [tell us](SECURITY.md). The latest hash is also published in [`version.json`](version.json).

## Support & feedback

- **Questions and ideas:** [Discussions](https://github.com/zerotickapp/zerotick/discussions)
- **Bugs and feature requests:** [open an issue](https://github.com/zerotickapp/zerotick/issues/new/choose)
- **Security reports:** see [SECURITY.md](SECURITY.md)
- **Email:** support@zerotick.app
- **Change history:** [CHANGELOG.md](CHANGELOG.md)

## Third-party components

ZeroTick bundles the Intel-signed open-source [PresentMon](https://github.com/GameTechDev/PresentMon) binary for FPS measurement.

## License

All rights reserved. See [LICENSE](LICENSE) and the [terms](https://zerotick.app/terms).

---

## Türkçe

**ZeroTick Optimizer**, Windows 10/11 için tam geri alınabilir düşük gecikme ve oyun optimizasyon aracıdır: çekirdek zamanlama, 0,50 ms zamanlayıcı, akıllı Standby RAM temizliği (ZeroMem), GPU ayarları ve Smart Game Mode. Yaptığı her değişiklik önce yedeklenir ve istediğiniz an geri alınabilir.

- **İndirme:** yalnızca resmi site [zerotick.app](https://zerotick.app)
- **Doğrulama:** indirdiğiniz dosyanın SHA-256 değerini yukarıdaki değerle karşılaştırın.
- **Geri alma her zaman ücretsizdir.** Ayrıntılar için [SSS](docs/FAQ.md).
- **Destek:** [Tartışmalar](https://github.com/zerotickapp/zerotick/discussions) ve [issue](https://github.com/zerotickapp/zerotick/issues/new/choose); e-posta support@zerotick.app
- Uygulama kaynak kodu kapalıdır; bu depo belgeler, ekran görüntüleri ve sürüm bilgileri içindir.
