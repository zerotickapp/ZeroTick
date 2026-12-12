# Sık Sorulan Sorular

## ZeroTick güvenli mi?
Her değişiklik uygulanmadan önce kaydedilir ve uygula düğmesine basmadan hiçbir şey değişmez. Her ayarın ne yaptığını araç ipucundan görebilirsiniz. Hybrid profil, sanallaştırmanın (WSL2, Docker) çalışmaya devam etmesi için tasarlanmıştır.

## Her şeyi geri alabilir miyim?
Evet. Orijinal Windows değerleri ilk kullanımda kaydedilir ve **Atomic Rollback** bunları geri yükler. Geri alma ve IFEO / QoS kaldırma araçları her modda ücretsizdir. Windows normal açılmasa bile ayarları geri yükleyebilmeniz için Güvenli Mod ile uyumlu bir kurtarma betiği de oluşturulur.

## Anti-cheat (Vanguard, EAC, FACEIT) ile çalışır mı?
Profiller anti-cheat'i gözeten şekilde, bu sistemlerin sık işaretlediği ayarlardan kaçınacak biçimde hazırlanmıştır. Hiçbir optimizer, üçüncü taraf bir anti-cheat'in sistemi gelecekte nasıl değerlendireceğini garanti edemez. Emin değilseniz oyunun kendi yönergelerine bakın ve en temkinli set için Hybrid profili kullanın.

## Hangi Windows sürümleri destekleniyor?
Windows 10 ve Windows 11.

## ZeroMem nedir?
Standby belleği yüksek ve boş RAM düşükken Windows standby listesini temizleyen arka plan servisidir. Çalışan oyunların çalışma kümelerine dokunmaz. Servis çalışırken 0,50 ms timer çözünürlüğünü de aktif tutar.

## Neler ücretsiz, neler lisans gerektirir?
Önizleme ile 62 ayarın tamamını inceleyebilir, teşhis araçlarını, oyun benchmark'ını, ZeroMem'i, temel bakımı (DNS, geçici dosyalar, shader cache) ve tüm geri alma araçlarını kullanabilirsiniz. Lisans, tüm optimizasyonları uygulamayı ve gelişmiş özellikleri açar. Güncel fiyat ve iade koşulları için [zerotick.app](https://zerotick.app) adresine bakın.

## Nasıl kaldırırım?
Windows'ta *Uygulamalar ve özellikler* bölümünü açın, **ZeroTick Optimizer**'ı seçip kaldırın. Orijinal ayarlarınızın geri yüklenmesini istiyorsanız önce Atomic Rollback'i kullanın.

## Nereden indiririm, dosyayı nasıl doğrularım?
Yalnızca [zerotick.app](https://zerotick.app) adresinden. SHA-256 değerini [README](../README.tr.md#indirmeyi-doğrula) içindeki değerle karşılaştırın.

## Kaynak kodu açık mı?
Hayır. Uygulama kapalı kaynaklıdır. Bu depo belgeler, ekran görüntüleri, sürüm bilgileri ve herkese açık issue takibi içindir.

## Nasıl yardım alırım?
Sorular için [Tartışmalar](https://github.com/zerotickapp/zerotick/discussions), hatalar için [Issues](https://github.com/zerotickapp/zerotick/issues/new/choose), ya da support@zerotick.app adresine e-posta.
