<div align="center">

<img src="docs/icon.png" width="96" alt="ZeroTick Optimizer logosu">

# ZeroTick Optimizer

**Oyununu ölç, Windows'u ayarla, istediğinde geri dön.**<br>
Uygulamadan önce okuyabileceğin 79 ayar. Orijinal değerler önce kaydedilir, geri alma her zaman ücretsizdir.

[![Web sitesi](https://img.shields.io/badge/site-zerotick.app-28d296?style=for-the-badge)](https://zerotick.app)
[![Sürüm](https://img.shields.io/badge/s%C3%BCr%C3%BCm-7.5.0-1f6feb?style=for-the-badge)](CHANGELOG.md)
[![Platform](https://img.shields.io/badge/Windows-10%20%7C%2011-0078d4?style=for-the-badge&logo=windows&logoColor=white)](https://zerotick.app)
[![Geri alma](https://img.shields.io/badge/geri%20alma-her%20zaman%20%C3%BCcretsiz-28d296?style=for-the-badge)](docs/FAQ.tr.md#her-şeyi-geri-alabilir-miyim)
[![Diller](https://img.shields.io/badge/diller-TR%20%7C%20EN%20%7C%20RU%20%7C%20ZH-8b5cf6?style=for-the-badge)](https://zerotick.app)

[**İndir**](https://zerotick.app) · [Hızlı başlangıç](#hızlı-başlangıç) · [Oyunlar neden takılır](#oyunlar-neden-takılır) · [Özellikler](#özellikler) · [Geri alma](#değişiklikleri-geri-alma) · [İndirmeyi doğrula](#indirmeyi-doğrula) · [SSS](docs/FAQ.tr.md) · [Değişiklikler](CHANGELOG.md) · [English](README.md)

</div>

![ZeroTick turu: Basit görünüm, Ana panel, FPS ve Kernel, Gizlilik ve Debloat, GPU ve Ekran, Sürücüler, Oyun, ZeroMem ve Araçlar](docs/screenshots/tr/tour.webp)

<div align="center"><sub><a href="https://zerotick.app/tr/">zerotick.app</a> üzerindeki etkileşimli önizlemeden kaydedildi, örnek veri gösterir.</sub></div>

<details>
<summary><b>Diğer ekran görüntüleri</b> (görmek için tıklayın)</summary>

| FPS ve Kernel | Gizlilik ve Debloat | GPU ve Ekran |
|---|---|---|
| ![FPS ve Kernel](docs/screenshots/tr/02_fps_kernel.jpg) | ![Gizlilik ve Debloat](docs/screenshots/tr/03_privacy_debloat.jpg) | ![GPU ve Ekran](docs/screenshots/tr/04_gpu_display.jpg) |

| Sürücüler | Oyun * | ZeroMem |
|---|---|---|
| ![Sürücüler](docs/screenshots/tr/05_drivers.jpg) | ![Oyun](docs/screenshots/tr/06_gaming.jpg) | ![ZeroMem](docs/screenshots/tr/08_zeromem.jpg) |

| Araçlar ve Bakım | Basit görünüm * | Oyun Benchmark * |
|---|---|---|
| ![Araçlar ve Bakım](docs/screenshots/tr/09_tools.jpg) | ![Basit görünüm](docs/screenshots/tr/00_simple_view.webp) | ![Oyun Benchmark](docs/screenshots/tr/07_game_benchmark.webp) |

\* Sitedeki etkileşimli önizlemeden alındı, örnek veri gösterir.

</details>

---

ZeroTick, Windows 10 ve 11 için oyun ve düşük gecikme optimizasyon programıdır. Çekirdek, zamanlayıcı, GPU ve gizlilik ayarlarını düzenler, standby belleği temizler, oyunlarınızı algılar ve FPS ile %1 low değerlerini ölçer; böylece önceki ve sonraki durumu kendi bilgisayarınızda karşılaştırırsınız.

- **Her değişikliği uygulanmadan önce görürsünüz.** Her ayarın araç ipucu neye dokunduğunu söyler.
- **Geri dönebilirsiniz.** Bir ayar yazılmadan önce orijinal değeri kaydedilir.
- **Sonucu kendiniz ölçersiniz.** Yerleşik benchmark ortalama FPS, %1 ve %0,1 low ile kare sürelerini kaydeder.
- **Sisteminize saygı duyar.** Profiller donanımınızı dikkate alır, Hybrid Core modu WSL2 ile Docker'ın çalışmasını korur.

> [!NOTE]
> **Orijinal değerler ilk değişiklikten önce kaydedilir ve geri alma araçları her modda ücretsizdir.**

---

## Hızlı başlangıç

1. `ZeroTick_Optimizer_Setup.exe` dosyasını tek resmi kaynak olan **[zerotick.app](https://zerotick.app)** adresinden indirin.
2. [Hash'i doğrulayın](#indirmeyi-doğrula).
3. Kurulum dosyasını çalıştırın.

## İlk açılış

1. ZeroTick **Basit görünüm** ile açılır: sağlık puanı ve iki paket.
2. **Dengeli** (Windows güç planınızı korur) ya da **Maksimum** (performans güç planı) paketini seçip uygulayın. Ücretsiz önizleme yedi [temel ayarı](#ücretsiz-önizleme-ve-lisans) uygular; diğerleri lisans ister.
3. ZeroTick isterse Windows'u yeniden başlatın.
4. Oyununuzu oynayın, ardından benchmark'ta **Önce** ve **Sonra** ölçümünü karşılaştırın.
5. İstediğiniz gibi olmadıysa [değişiklikleri geri alın](#değişiklikleri-geri-alma).

## Oyunlar neden takılır

### Bellek önbellekle dolar
Windows yakın zamanda kullanılan dosyaları standby bellekte tutar. Standby yüksek ve boş RAM düşük olduğunda ZeroMem bu listeyi temizler, çalışan oyunların belleğine dokunmaz.

### Arka plan uygulamaları oyunla yarışır
Tarayıcılar, launcher'lar ve servisler siz oynarken uyanır. Smart Game Mode oyuna ön plan önceliği verir, arka plan uygulamalarını EcoQoS'a alır.

### Sistem zamanlayıcısı kaba kalır
ZeroMem, Windows timer'ını 0,50 ms'de tutabilir ve canlı değeri gösterir.

### Kayıt ve telemetri arka planda çalışır
Arka plan oyun kaydı, güncelleme paylaşımı ve telemetri ayarları tek tek listelenir; kullanmadığınızı kapatırsınız.

### Güncellemeler ayarları geri çevirir
Koruma Modu 20 dakikada bir, oyun sırasında asla, denetler ve geri çevrilen ayarları yeniden uygular.

---

## Özellikler

| | |
|---|---|
| **Basit görünüm** | Yeni kurulumlar tek ekranla açılır: sağlık puanı, iki paket (Dengeli ve Maksimum), otomatik oyun hızlandırma ve tek tıkla bakım. Tam arayüz bir tık ötede, Gelişmiş görünümde. |
| **Atomic Rollback** | Kayıt defteri, servis, zamanlanmış görev, güç planı, ağ/DNS ve BCDEdit değişiklikleri kaydedilir ve doğrulanmış yedeklerden geri yüklenir. `ZeroTick_Recovery.bat` Güvenli Mod'dan da çalışır. |
| **79 incelenebilir ayar** | 29 FPS ve Kernel, 43 Gizlilik ve Debloat, 7 GPU ve Ekran ayarı. Üç mod altında toplanır: `Hybrid Core`, `Custom Matrix` ve `Extreme`. |
| **ZeroMem** | Standby listesini yalnızca standby belleği yüksek ve boş RAM düşükken temizler, çalışan oyunların çalışma kümelerine dokunmaz. Canlı 0,50 ms timer kilidi ve bellek geçmişi grafiği içerir. |
| **Smart Game Mode** | Ön plan önceliği, anti-cheat'i gözeten işleyiş (Vanguard, EAC, FACEIT) ve arka plan uygulamaları için EcoQoS. Bilgisayarınızdaki yüklü oyunları algılar. Oyuna özel dört ayar (işlemci önceliği, ekran kartı, tam ekran iyileştirmesi, ağ önceliği) her oyun için tek yerden açılıp kapanır. |
| **Koruma Modu** | Windows'un ya da başka bir programın geri çevirdiği ayarları 20 dakikada bir (oyun sırasında asla) denetler ve yeniden uygular. VBS ve hypervisor için yalnızca bildirim gösterir. |
| **Oyun Benchmark** | Intel PresentMon ile (salt okunur ETW, oyuna enjeksiyon yok) ortalama FPS, %1 ve %0,1 low FPS ile kare sürelerini ölçer. Önce ve Sonra ölçümünü karşılaştırır, JSON veya PNG kart olarak dışa aktarır. |
| **Araçlar ve Bakım** | Disk temizliği, başlangıç yöneticisi, DISM / SFC onarımı, seçmeli UWP kaldırma, dosya kilidi çözücü, ayar sapması kontrolü, özel DNS, disk ve pil sağlığı, 30 günlük kararlılık geçmişi ve sistem raporu. |
| **Teşhis araçları** | PCIe / WDDM / VRR durumu, 8000 Hz RawInput fare testi, canlı ping, Sleep(1) timer jitter, bozuk tweak tarayıcı, hayalet PnP taraması, USB XHCI topolojisi ve WHQL sürücü taraması. |
| **Donanıma duyarlı** | Intel hibrit (P/E çekirdek), AMD X3D, dizüstü tespiti, NVIDIA / AMD / Intel GPU filtreleme. |
| **İmzalı güncelleme** | Uygulama yeni sürümü arka planda denetler ve bir bant gösterir. Güncellemeyi siz başlattığınızda, kurmadan önce RSA-2048 imzasını ve kurulum dosyasının SHA-256 değerini doğrular. |
| **Dört dil** | Türkçe, İngilizce, Rusça ve Çince. |

### Modlar

| Mod | Ne için |
|---|---|
| **Hybrid Core** | Dengeli ve temkinli set. Sanallaştırmayı (WSL2, Docker) açık tutar ve anti-cheat'i gözetir. |
| **Custom Matrix** | Her ayarı kendiniz seçersiniz, her kalemin araç ipucu vardır. |
| **Extreme** | MPO düzeltmesi, MSI modu ve doğrusal fare dışında tüm FPS ve Kernel ayarları (donanıma duyarlı olanlar bilgisayarınıza göre seçilir); 0,50 ms timer ve ağ ayarları dahil. VBS / HVCI ve hypervisor katmanı kapalı çalışır; WSL2 veya Docker kullanıyorsanız Hybrid Core'u seçin. |

### Ücretsiz önizleme ve lisans

Tek bir kurulum dosyası her şeyi kapsar. Ücretsiz önizleme ile 79 ayarın tamamını inceleyebilir, 29 teşhis, ölçüm ve bakım aracını kullanabilir, standby belleği elle temizleyebilir, oyun benchmark'ını çalıştırabilir, tüm geri alma araçlarından yararlanabilirsiniz. Yedi temel ayar da ücretsiz uygulanır: arka plan oyun kaydı, pencereli oyun iyileştirmesi (Windows 11), Oyun Modu, güncelleme paylaşımı, sponsorlu uygulamalar, Yapışkan Tuşlar kısayolu ve görev çubuğu Widgets. Tek seferlik ömür boyu lisans (₺199,99, 1 PC) diğer ayarları uygulamayı ve otomasyon özelliklerini açar: Smart Game Mode, Koruma Modu, timer kilidi ve otomatik standby izleyicisi. [Fiyatlandırma](https://zerotick.app/tr/pricing) ve [iade koşulları](https://zerotick.app/tr/refunds) sayfalarına bakın.

---

## Değişiklikleri geri alma

| Ne istiyorsunuz | Ne kullanırsınız |
|---|---|
| Basit görünüm paketini geri almak | Basit görünümdeki **Paketi geri al** düğmesi |
| Kayıt defteri, servis, görev, güç planı, ağ ve açılış ayarlarını geri yüklemek | **Atomic Rollback** |
| Windows normal açılmıyor | Güvenli Mod'dan da çalışan `ZeroTick_Recovery.bat` |

Geri alma ayarları kapsar. Kaldırılan uygulamalar ve silinen geçici dosyalar gibi temizlik ve onarım işlemleri kalıcıdır. [Geri almanın neleri kapsadığına](docs/FAQ.tr.md#her-şeyi-geri-alabilir-miyim) bakın.

---

## Gereksinimler

- Windows 10 veya 11, 64 bit
- Yönetici izni
- Lisans etkinleştirme ve güncellemeler için internet bağlantısı

ZeroTick'i kaldırmak için Windows'ta *Uygulamalar ve özellikler* bölümünden **ZeroTick Optimizer**'ı kaldırın. Orijinal ayarlarınızı geri istiyorsanız önce Atomic Rollback'i kullanın.

---

## İndirmeyi doğrula

İndirdiğiniz dosyanın SHA-256 değerini aşağıdakiyle karşılaştırın.

```powershell
Get-FileHash .\ZeroTick_Optimizer_Setup.exe -Algorithm SHA256
```

Sürüm **7.5.0** (Build 7.5.0.0, 5,79 MB):

```
1F70ECA5B85ECC3E68F5A8315C6027877E12CD42FB9AFE9BC1F979642B708643
```

Dosyayı [VirusTotal](https://www.virustotal.com/gui/file/1f70eca5b85ecc3e68f5a8315c6027877e12cd42fb9afe9bc1f979642b708643) üzerinde de kontrol edebilirsiniz. Kurulum dosyasında henüz kod imzalama sertifikası yoktur, bu yüzden Windows SmartScreen ilk çalıştırmada "Bilinmeyen yayıncı" bildirimi gösterebilir. Hash aynıysa elinizdeki dosya özgündür. Farklıysa dosyayı silin, zerotick.app'ten yeniden indirin ve [bize bildirin](SECURITY.md). Güncel hash her zaman [`version.json`](version.json) dosyasındadır.

## Rehberler

- [FPS ve %1 low ölçümü](https://zerotick.app/tr/ozellikler/fps-benchmark)
- [Standby RAM: temizlik ne zaman işe yarar](https://zerotick.app/tr/ozellikler/standby-ram-temizleyici)
- [Windows 11 gizlilik ve arka plan ayarları](https://zerotick.app/tr/ozellikler/windows-11-debloat)
- [WHQL sürücü güncellemeleri](https://zerotick.app/tr/ozellikler/whql-surucu-guncelleme)
- [Güvenlik, geri alma ve anti-cheat](https://zerotick.app/tr/guvenlik)

## Proje hakkında

ZeroTick'i tek bir geliştirici yapıyor ve geliştirme sırasında yapay zeka araçlarından da yararlanıyor. İçindeki ayarlar geliştiricinin kendi kullandığı, araştırdığı, güvenliğini denetlediği ve test ettiği ayarlardır. Her birinin araç ipucu neyi değiştirdiğini söyler ve orijinal değeri kaydedildiği için geri dönebilirsiniz.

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

---

> Bu depo ZeroTick Optimizer'ın herkese açık ana sayfasıdır: belgeler, ekran görüntüleri, sürüm bilgileri ve destek. ZeroTick tescilli bir yazılımdır ve yalnızca [zerotick.app](https://zerotick.app) üzerinden dağıtılır.
