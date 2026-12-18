<div align="center">

<img src="docs/icon.png" width="110" alt="ZeroTick Optimizer logosu">

# ZeroTick Optimizer

**Windows 10 / 11 için güvenli, tamamen geri alınabilir oyun ve düşük gecikme optimizasyon aracı.**
Çekirdek ve zamanlayıcı ayarları, 0,50 ms timer, GPU ayarları, ZeroMem Standby RAM temizleyici ve Smart Game Mode. Yapılan her değişiklik önce yedeklenir ve geri alınabilir.

[![Web sitesi](https://img.shields.io/badge/site-zerotick.app-28d296?style=for-the-badge)](https://zerotick.app)
[![Sürüm](https://img.shields.io/badge/s%C3%BCr%C3%BCm-7.1.0-1f6feb?style=for-the-badge)](CHANGELOG.md)
[![Platform](https://img.shields.io/badge/Windows-10%20%7C%2011-0078d4?style=for-the-badge&logo=windows&logoColor=white)](https://zerotick.app)
[![Geri alma](https://img.shields.io/badge/geri%20alma-her%20zaman%20%C3%BCcretsiz-28d296?style=for-the-badge)](docs/FAQ.tr.md#her-şeyi-geri-alabilir-miyim)
[![Diller](https://img.shields.io/badge/diller-TR%20%7C%20EN%20%7C%20RU%20%7C%20ZH-8b5cf6?style=for-the-badge)](https://zerotick.app)

[**İndir**](https://zerotick.app) · [Özellikler](#özellikler) · [Ekran görüntüleri](#ekran-görüntüleri) · [İndirmeyi doğrula](#indirmeyi-doğrula) · [SSS](docs/FAQ.tr.md) · [Değişiklikler](CHANGELOG.md) · [English](README.md)

<img src="docs/screenshots/tr/01_dashboard.png" alt="ZeroTick Optimizer ana panel" width="860">

</div>

> Bu depo ZeroTick Optimizer'ın herkese açık ana sayfasıdır: belgeler, ekran görüntüleri, sürüm bilgileri ve destek. Uygulamanın kaynak kodu kapalıdır ve burada yayınlanmaz.

## Neden ZeroTick

Çoğu "optimizer" onlarca ayarı değiştirir ve ne olduğunu bilmeden bırakır. ZeroTick bunun tersi bir fikirle yapıldı:

- **Uygulanmadan önce her değişikliği görürsünüz.** 79 ayarın her birinin araç ipucu, neye dokunduğunu söyler. Uygula'ya basmadan hiçbir şey değişmez.
- **Her zaman geri dönebilirsiniz.** Orijinal değerler önce kaydedilir ve geri alma araçları her modda ücretsizdir. Güvenli Mod ile uyumlu bir kurtarma betiği de oluşturulur.
- **Sisteminize saygı duyar.** Profiller donanımınızı dikkate alır, varsayılanlar anti-cheat'i gözetir ve Hybrid profil WSL2 ile Docker'ın çalışmasını korur.

## Özellikler

| | |
|---|---|
| **Atomic Rollback** | Kayıt defteri, servis, zamanlanmış görev, güç planı, ağ/DNS ve BCDEdit değişiklikleri kaydedilir ve doğrulanmış yedeklerden geri yüklenir. `ZeroTick_Recovery.bat` Güvenli Mod'dan da çalışır. |
| **79 incelenebilir ayar** | 29 FPS ve Kernel, 43 Gizlilik ve Debloat, 7 GPU ve Ekran ayarı. Üç mod altında toplanır: `Hybrid Core`, `Custom Matrix` ve `Extreme`. |
| **ZeroMem** | Standby listesini yalnızca standby belleği yüksek ve boş RAM düşükken temizler, çalışan oyunların çalışma kümelerine dokunmaz. Canlı 0,50 ms timer kilidi ve bellek geçmişi grafiği içerir. |
| **Smart Game Mode** | Ön plan önceliği, anti-cheat'i gözeten işleyiş (Vanguard, EAC, FACEIT) ve arka plan uygulamaları için EcoQoS. Bilgisayarınızdaki yüklü oyunları algılar. |
| **Oyun Benchmark** | Intel PresentMon ile (salt okunur ETW, oyuna enjeksiyon yok) ortalama FPS, %1 low ve kare sürelerini ölçer. Önce ve Sonra ölçümünü karşılaştırır, JSON veya PNG kart olarak dışa aktarır. |
| **Araçlar ve Bakım** | Disk temizliği, başlangıç yöneticisi, DISM / SFC onarımı, seçmeli UWP kaldırma, File Lock Unlocker, Drift Check, özel DNS, disk ve pil sağlığı, 30 günlük kararlılık geçmişi ve sistem raporu. |
| **Teşhis araçları** | PCIe / WDDM / VRR durumu, 8000 Hz RawInput fare testi, canlı ping, Sleep(1) timer jitter, bozuk tweak tarayıcı, hayalet PnP taraması, USB XHCI topolojisi ve WHQL sürücü taraması. |
| **Donanıma duyarlı** | Intel hibrit (P/E çekirdek), AMD X3D, dizüstü tespiti, NVIDIA / AMD / Intel GPU filtreleme. |
| **İmzalı güncelleme** | Otomatik güncelleyici, bir şey kurmadan önce RSA-2048 imzasını ve kurulum dosyasının SHA-256 değerini doğrular. |
| **Dört dil** | Türkçe, İngilizce, Rusça ve Çince. |

### Modlar

| Mod | Ne için |
|---|---|
| **Hybrid Core** | Dengeli ve temkinli set. Sanallaştırmayı (WSL2, Docker) açık tutar ve anti-cheat'i gözetir. |
| **Custom Matrix** | Her ayarı kendiniz seçersiniz, her kalemin araç ipucu vardır. |
| **Extreme** | MPO düzeltmesi, MSI modu ve doğrusal fare dışında tüm FPS ve Kernel ayarları (donanıma duyarlı olanlar bilgisayarınıza göre seçilir); 0,50 ms timer ve ağ ayarları dahil. VBS / HVCI ve hypervisor katmanını kapatır, bu yüzden geri alana kadar WSL2 ve Docker çalışmaz. |

### Ücretsiz önizleme ve lisans

Tek bir kurulum dosyası her şeyi kapsar. Ücretsiz önizleme ile 79 ayarın tamamını inceleyebilir, 29 teşhis, ölçüm ve bakım aracını kullanabilir, ZeroMem'i ve oyun benchmark'ını çalıştırabilir, tüm geri alma araçlarından yararlanabilirsiniz. Tek seferlik ömür boyu lisans (1 PC), tüm optimizasyonları uygulama yeteneğini ve otomasyon özelliklerini açar. Güncel fiyat ve iade koşulları [zerotick.app](https://zerotick.app) adresinde.

## Ekran görüntüleri

| FPS ve Kernel | Gizlilik ve Debloat | GPU ve Ekran |
|---|---|---|
| ![FPS ve Kernel](docs/screenshots/tr/02_fps_kernel.png) | ![Gizlilik ve Debloat](docs/screenshots/tr/03_privacy_debloat.png) | ![GPU ve Ekran](docs/screenshots/tr/04_gpu_display.png) |

| Sürücüler | Oyun | Oyun Benchmark |
|---|---|---|
| ![Sürücüler](docs/screenshots/tr/05_drivers.png) | ![Oyun](docs/screenshots/tr/06_gaming.png) | ![Oyun Benchmark](docs/screenshots/tr/07_game_benchmark.png) |

| ZeroMem | Araçlar ve Bakım |
|---|---|
| ![ZeroMem](docs/screenshots/tr/08_zeromem.png) | ![Araçlar ve Bakım](docs/screenshots/tr/09_tools.png) |

## ZeroTick'i edinin

1. Kurulum dosyasını **[zerotick.app](https://zerotick.app)** adresinden indirin, tek resmi kaynak burasıdır.
2. [Hash'i doğrulayın](#indirmeyi-doğrula).
3. `ZeroTick_Optimizer_Setup.exe` dosyasını çalıştırın.

Kaldırmak için Windows'ta *Uygulamalar ve özellikler* bölümünden **ZeroTick Optimizer**'ı kaldırın. Orijinal ayarlarınızın geri yüklenmesini istiyorsanız önce Atomic Rollback'i kullanın.

## İndirmeyi doğrula

İndirdiğiniz dosyanın SHA-256 değerini aşağıdakiyle karşılaştırın.

```powershell
Get-FileHash .\ZeroTick_Optimizer_Setup.exe -Algorithm SHA256
```

Sürüm **7.1.0** (Build 7.1.0.0, 4,45 MB):

```
7FB26AB2968AFD0B1EBE0CD803560FE7199D54036E89A6F9FBD94A4F26C86930
```

Dosyayı [VirusTotal](https://www.virustotal.com/gui/file/7fb26ab2968afd0b1ebe0cd803560fe7199d54036e89a6f9fbd94a4f26c86930) üzerinde de kontrol edebilirsiniz. Hash farklıysa dosyayı çalıştırmayın ve [bize bildirin](SECURITY.md). Güncel hash her zaman [`version.json`](version.json) dosyasındadır.

## Proje hakkında

ZeroTick tek bir geliştirici tarafından, yapay zeka araçlarının (Claude ve diğer modeller) yardımıyla geliştirildi. İçindeki ayarlar geliştiricinin kendi kullandığı, araştırdığı, güvenliğini denetlediği ve test ettiği ayarlardır, her biri araç ipucuyla listelenir ve kendiniz değerlendirebilirsiniz. Geri alma sisteminin amacı da bu: hiçbir ayarı körü körüne kabul etmek zorunda kalmamalısınız.

## Destek ve geri bildirim

- **Soru ve fikirler:** [Tartışmalar](https://github.com/zerotickapp/zerotick/discussions)
- **Hata ve özellik istekleri:** [issue açın](https://github.com/zerotickapp/zerotick/issues/new/choose)
- **Güvenlik bildirimleri:** [SECURITY.md](SECURITY.md)
- **E-posta:** support@zerotick.app
- **Değişiklik geçmişi:** [CHANGELOG.md](CHANGELOG.md)

Lisans anahtarınızı lütfen herkese açık yerlerde paylaşmayın.

## Üçüncü taraf bileşenler

ZeroTick, FPS ölçümü için Intel imzalı açık kaynak [PresentMon](https://github.com/GameTechDev/PresentMon) 2.6.1 ikilisini (MIT lisansı) içerir. Bildirimler [zerotick.app](https://zerotick.app/third-party-notices.txt) adresinde.

## Lisans

Tüm hakları saklıdır. [LICENSE](LICENSE) ve [kullanım şartları](https://zerotick.app/terms) sayfasına bakın.
