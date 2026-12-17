# Sık Sorulan Sorular

## ZeroTick güvenli mi?
Her değişiklik uygulanmadan önce kaydedilir ve uygula düğmesine basmadan hiçbir şey değişmez. Her ayarın ne yaptığını araç ipucundan görebilirsiniz. Hybrid Core modu, sanallaştırmanın (WSL2, Docker) çalışmaya devam etmesi için tasarlanmıştır.

## Her şeyi geri alabilir miyim?
Evet. Orijinal Windows değerleri ilk kullanımda kaydedilir ve **Atomic Rollback** bunları geri yükler. Geri alma ve IFEO / QoS kaldırma araçları her modda ücretsizdir. Windows normal açılmasa bile ayarları geri yükleyebilmeniz için Güvenli Mod ile uyumlu bir kurtarma betiği (`ZeroTick_Recovery.bat`) de oluşturulur.

## Anti-cheat (Vanguard, EAC, FACEIT) ile çalışır mı?
Profiller anti-cheat'i gözeten şekilde, bu sistemlerin sık işaretlediği ayarlardan kaçınacak biçimde hazırlanmıştır. Hiçbir optimizer, üçüncü taraf bir anti-cheat'in sistemi gelecekte nasıl değerlendireceğini garanti edemez. Emin değilseniz oyunun kendi yönergelerine bakın ve en temkinli set için Hybrid Core modunu kullanın.

## Extreme modu bir şeyi bozar mı?
Extreme, VBS / HVCI ve hypervisor katmanını kapatır. Bu yüzden değişikliği geri alana kadar WSL2, Docker ve diğer sanallaştırma özellikleri çalışmaz. Onlara ihtiyacınız varsa Hybrid Core modunda kalın.

## Hangi Windows sürümleri destekleniyor?
Windows 10 ve Windows 11 (64 bit). Arayüz Türkçe, İngilizce, Rusça ve Çince olarak kullanılabilir.

## ZeroMem nedir?
Standby belleği yüksek ve boş RAM düşükken Windows standby listesini temizleyen arka plan servisidir. Çalışan oyunların çalışma kümelerine dokunmaz. Servis çalışırken 0,50 ms timer çözünürlüğünü de aktif tutar ve çok düşük bellek kullanımıyla sistem tepsisinden çalışmaya devam edebilir.

## Oyun benchmark'ı neyi ölçer?
Intel PresentMon ile ortalama FPS, %1 low FPS ve kare sürelerini ölçer. Windows olay izlerini okur, oyuna hiçbir şey enjekte etmez. Önce ölçümünü alın, değişiklikleri uygulayın, Sonra ölçümünü alıp karşılaştırın. Sonuçlar JSON veya PNG kart olarak dışa aktarılabilir.

## Neler ücretsiz, neler lisans gerektirir?
Ücretsiz önizleme ile 79 ayarın tamamını inceleyebilir, oyun benchmark'ı, ZeroMem, temel bakım (DNS, geçici dosyalar, shader cache) ve tüm geri alma araçları dahil 29 teşhis, ölçüm ve bakım aracını kullanabilirsiniz. Bir PC için tek seferlik ömür boyu lisans, tüm optimizasyonları uygulamayı ve Smart Game Mode ile otomatik standby izleyicisi gibi otomasyon özelliklerini açar. Güncel fiyat ve iade koşulları için [zerotick.app](https://zerotick.app) adresine bakın.

## Güncellemeler nasıl çalışır?
Uygulama yeni sürümleri kontrol eder ve bir şey kurmadan önce kurulum dosyasının RSA-2048 imzasını ve SHA-256 değerini doğrular. Güncellemeler ücretsizdir.

## Nasıl kaldırırım?
Windows'ta *Uygulamalar ve özellikler* bölümünü açın, **ZeroTick Optimizer**'ı seçip kaldırın. Orijinal ayarlarınızın geri yüklenmesini istiyorsanız önce Atomic Rollback'i kullanın.

## Nereden indiririm, dosyayı nasıl doğrularım?
Yalnızca [zerotick.app](https://zerotick.app) adresinden. SHA-256 değerini [README](../README.tr.md#indirmeyi-doğrula) içindeki değerle karşılaştırın ya da dosyayı VirusTotal'da kontrol edin.

## Kaynak kodu açık mı?
Hayır. Uygulama kapalı kaynaklıdır. Bu depo belgeler, ekran görüntüleri, sürüm bilgileri ve herkese açık issue takibi içindir.

## Yapay zeka ile mi yapıldı?
Kısmen evet. ZeroTick tek bir geliştirici tarafından yapay zeka araçlarının yardımıyla geliştirildi. İçindeki ayarlar geliştiricinin kendi kullandığı, araştırdığı, güvenliğini denetlediği ve test ettiği ayarlardır, her biri araç ipucuyla listelenir ve kendiniz değerlendirebilirsiniz.

## Nasıl yardım alırım?
Sorular için [Tartışmalar](https://github.com/zerotickapp/zerotick/discussions), hatalar için [Issues](https://github.com/zerotickapp/zerotick/issues/new/choose), ya da support@zerotick.app adresine e-posta. Lisans anahtarınızı lütfen herkese açık yerlerde paylaşmayın.
