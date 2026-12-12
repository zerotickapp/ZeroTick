<div align="center">

<img src="docs/icon.png" width="110" alt="ZeroTick Optimizer logosu">

# ZeroTick Optimizer

**Windows 10 / 11 için güvenli, tamamen geri alınabilir oyun ve düşük gecikme optimizasyon aracı.**
Çekirdek ve zamanlayıcı ayarları, 0,50 ms timer, GPU ayarları, ZeroMem Standby RAM temizleyici ve Smart Game Mode. Yapılan her değişiklik yedeklenir ve geri alınabilir.

[![Web sitesi](https://img.shields.io/badge/site-zerotick.app-28d296?style=for-the-badge)](https://zerotick.app)
[![Sürüm](https://img.shields.io/badge/s%C3%BCr%C3%BCm-7.0-1f6feb?style=for-the-badge)](https://github.com/zerotickapp/zerotick/releases)
[![Platform](https://img.shields.io/badge/Windows-10%20%7C%2011-0078d4?style=for-the-badge&logo=windows&logoColor=white)](https://zerotick.app)
[![Geri alma](https://img.shields.io/badge/geri%20alma-her%20zaman%20%C3%BCcretsiz-28d296?style=for-the-badge)](docs/FAQ.tr.md#her-şeyi-geri-alabilir-miyim)

[**İndir**](https://zerotick.app) · [Özellikler](#özellikler) · [Ekran görüntüleri](#ekran-görüntüleri) · [İndirmeyi doğrula](#indirmeyi-doğrula) · [SSS](docs/FAQ.tr.md) · [English](README.md)

<img src="docs/screenshots/01_dashboard_EN.png" alt="ZeroTick Optimizer ana panel" width="860">

</div>

> Bu depo ZeroTick Optimizer'ın herkese açık ana sayfasıdır: belgeler, ekran görüntüleri, sürüm bilgileri ve destek. Uygulamanın kaynak kodu kapalıdır ve burada yayınlanmaz.

## Neden ZeroTick

Çoğu "optimizer" yüzlerce ayarı değiştirir ve ne olduğunu bilmeden bırakır. ZeroTick bunun tersi bir fikirle yapıldı:

- **Uygulanmadan önce her değişikliği görürsünüz.** 62 ayarın her birinin araç ipucu, neye dokunduğunu söyler.
- **Her zaman geri dönebilirsiniz.** Orijinal değerler önce kaydedilir ve geri alma araçları her modda ücretsizdir.
- **Sisteminize saygı duyar.** Donanıma duyarlı profiller, anti-cheat'i gözeten varsayılanlar ve Hybrid profilde çalışmaya devam eden WSL2 / Docker.

## Özellikler

| | |
|---|---|
| **Atomic Rollback** | Kayıt defteri, servis, zamanlanmış görev, güç planı, ağ/DNS ve BCDEdit değişiklikleri kaydedilir ve doğrulanmış yedeklerden geri yüklenir. Güvenli Mod ile uyumlu bir kurtarma betiği dahildir. |
| **62 incelenebilir ayar** | 29 FPS ve Kernel, 26 Gizlilik ve Debloat, 7 GPU ve Ekran. `Hybrid`, `Extreme` veya `Custom` profilini seçin. |
| **ZeroMem** | Standby listesini yalnızca gerçekten gerektiğinde temizler, aktif oyun çalışma kümelerine dokunmaz. Canlı 0,50 ms timer servisi içerir. |
| **Smart Game Mode** | Ön plan önceliği, anti-cheat'i gözeten işleyiş (Vanguard / EAC / FACEIT) ve arka plan uygulamaları için EcoQoS. |
| **Oyun Benchmark** | Intel PresentMon ile FPS ve kare sürelerini ölçer, JSON / PNG rapor verir. |
| **Teşhis araçları** | PCIe / WDDM durumu, RawInput fare hızı testi, ping testi, bozuk tweak tarayıcı, hayalet PnP taraması, USB topolojisi ve WHQL sürücü taraması. |
| **Donanıma duyarlı** | Intel hibrit (P/E çekirdek), AMD X3D, dizüstü tespiti, NVIDIA / AMD / Intel GPU filtreleme. |
| **Güvenli güncelleme** | Güncellemeler kullanılmadan önce SHA-256 ile doğrulanır. |

## Ekran görüntüleri

| FPS ve Kernel | Gizlilik ve Debloat | GPU ve Ekran |
|---|---|---|
| ![FPS ve Kernel](docs/screenshots/02_fps_kernel.png) | ![Gizlilik ve Debloat](docs/screenshots/03_privacy_debloat.png) | ![GPU ve Ekran](docs/screenshots/04_gpu_display.png) |

| Sürücüler | Oyun ve Benchmark | ZeroMem |
|---|---|---|
| ![Sürücüler](docs/screenshots/05_drivers.png) | ![Oyun ve Benchmark](docs/screenshots/06_gaming.png) | ![ZeroMem](docs/screenshots/07_zeromem.png) |

| Araçlar ve Bakım |   |   |
|---|---|---|
| ![Araçlar ve Bakım](docs/screenshots/08_tools.png) |   |   |


## ZeroTick'i edinin

1. Kurulum dosyasını **[zerotick.app](https://zerotick.app)** adresinden indirin (tek resmi kaynak).
2. [Hash'i doğrulayın](#indirmeyi-doğrula).
3. `ZeroTick_Optimizer_Setup.exe` dosyasını çalıştırın.

Ücretsiz önizleme ile tüm ayarları inceleyebilir, teşhis araçlarını, ZeroMem'i ve geri alma araçlarını kullanabilirsiniz. Lisans, tüm optimizasyonları uygulama yeteneğini açar. Güncel fiyat için web sitesine bakın.

## İndirmeyi doğrula

İndirdiğiniz dosyanın SHA-256 değerini aşağıdakiyle karşılaştırın.

```powershell
Get-FileHash .\ZeroTick_Optimizer_Setup.exe -Algorithm SHA256
```

Sürüm **7.0**:

```
E7D67643ECC556B7C8CB7758D50A5361AB45BD62322F5C190D221D029A9911E6
```

Hash farklıysa dosyayı çalıştırmayın ve [bize bildirin](SECURITY.md). Güncel hash [`version.json`](version.json) dosyasında da yayınlanır.

## Destek ve geri bildirim

- **Soru ve fikirler:** [Tartışmalar](https://github.com/zerotickapp/zerotick/discussions)
- **Hata ve özellik istekleri:** [issue açın](https://github.com/zerotickapp/zerotick/issues/new/choose)
- **Güvenlik bildirimleri:** [SECURITY.md](SECURITY.md)
- **E-posta:** support@zerotick.app
- **Değişiklik geçmişi:** [CHANGELOG.md](CHANGELOG.md)

## Üçüncü taraf bileşenler

ZeroTick, FPS ölçümü için Intel imzalı açık kaynak [PresentMon](https://github.com/GameTechDev/PresentMon) ikilisini içerir.

## Lisans

Tüm hakları saklıdır. [LICENSE](LICENSE) ve [kullanım şartları](https://zerotick.app/terms) sayfasına bakın.
