# Sık Sorulan Sorular

## ZeroTick güvenli mi?
Bir ayar değişmeden önce orijinal değeri kaydedilir ve siz uygulamadan hiçbir ayar değişmez. Her ayarın ne yaptığını araç ipucundan görebilirsiniz. Hybrid Core modu, sanallaştırmanın (WSL2, Docker) çalışmaya devam etmesi için tasarlanmıştır.

## Her şeyi geri alabilir miyim?
Tüm ayar değişikliklerini geri alabilirsiniz. Orijinal Windows değerleri ilk değişiklikten önce kaydedilir ve **Atomic Rollback** bunları geri yükler. Geri alma ve IFEO / QoS kaldırma araçları her modda ücretsizdir. Windows normal açılmasa bile ayarları geri yükleyebilmeniz için Güvenli Mod ile uyumlu bir kurtarma betiği (`ZeroTick_Recovery.bat`) de oluşturulur.

Geri alma ayarları kapsar. Temizlik ve onarım işlemleri kalıcıdır: kaldırılan uygulamalar (Microsoft Store'dan yeniden kurabilirsiniz), silinen geçici dosyalar, Winsock sıfırlama, DISM / SFC onarımı ve kaldırılan hayalet aygıtlar. Sürücü kurulumundan önce ZeroTick bir Sistem Geri Yükleme Noktası oluşturmayı dener.

## Anti-cheat (Vanguard, EAC, FACEIT) ile çalışır mı?
Profiller anti-cheat'i gözeten şekilde, bu sistemlerin sık işaretlediği ayarlardan kaçınacak biçimde hazırlanmıştır. Her anti-cheat kendi kurallarını koyar ve değiştirebilir, bu yüzden oyunun kendi yönergelerini izleyin. En temkinli set Hybrid Core modudur.

## Extreme modu neleri değiştirir?
Extreme, en geniş hazır FPS ve Kernel ayar setini uygular, VBS / HVCI ile hypervisor katmanını kapatır. WSL2, Docker ve diğer sanallaştırma özellikleri bu katmana ihtiyaç duyar; bunları kullanıyorsanız Hybrid Core'u seçin. Geri alma, ikisini de eski hâline döndürür.

## Hangi Windows sürümleri destekleniyor?
Windows 10 ve Windows 11 (64 bit). Arayüz Türkçe, İngilizce, Rusça ve Çince olarak kullanılabilir.

## ZeroMem nedir?
Bellek sekmesidir. Boş, standby ve kullanımdaki belleği zaman içinde gösterir ve Windows standby listesini elle temizlemenizi sağlar; bu kısım ücretsizdir. Lisansla birlikte otomatik izleyici, listeyi yalnızca standby belleği yüksek ve boş RAM düşükken temizler, timer kilidi de 0,50 ms çözünürlüğü aktif tutar. Çalışan oyunların çalışma kümelerine dokunmaz ve sistem tepsisinden (yaklaşık 10 MB) çalışmaya devam edebilir.

## Koruma Modu nedir?
Windows güncellemeleri ve başka programlar bazen ayarları geri çevirir. Koruma Modu 20 dakikada bir (oyun sırasında asla) denetler ve geri dönen ayarları yeniden uygular. VBS ve hypervisor için yalnızca bildirim gösterir. Lisans gerektirir ve istediğiniz zaman kapatılabilir. Açıkken uygulama yaklaşık 10 MB'lık hafif tepsiye geçmez, tam olarak tepside kalır.

## Basit ve Gelişmiş görünüm arasındaki fark nedir?
Basit görünüm, Dengeli ve Maksimum paketleri olan tek ekrandır. Güvenlik korumalarını değiştirmez, uygulama kaldırmaz; ekran yenileme hızını yalnızca kendi düğmesine basarsanız değiştirir. Gelişmiş görünüm 79 ayarın tamamını ve bütün araçları gösterir. İstediğiniz zaman geçiş yapabilirsiniz.

## Oyun benchmark'ı neyi ölçer?
Intel PresentMon ile ortalama FPS, %1 ve %0,1 low FPS ile kare sürelerini ölçer. Windows olay izlerini okur, oyuna hiçbir şey enjekte etmez. Önce ölçümünü alın, değişiklikleri uygulayın, Sonra ölçümünü alıp karşılaştırın. Sonuçlar JSON veya PNG kart olarak dışa aktarılabilir.

## Neler ücretsiz, neler lisans gerektirir?
Ücretsiz önizleme ile 79 ayarın tamamını inceleyebilir, oyun benchmark'ı, ZeroMem, temel bakım (DNS, geçici dosyalar, shader cache) ve tüm geri alma araçları dahil 29 teşhis, ölçüm ve bakım aracını kullanabilirsiniz. Yedi temel ayar (arka plan oyun kaydı, pencereli oyun iyileştirmesi (Windows 11), Oyun Modu, güncelleme paylaşımı, sponsorlu uygulamalar, Yapışkan Tuşlar kısayolu ve görev çubuğu Widgets) ücretsiz uygulanır, geri yükleme noktası da oluşturulabilir. Bir PC için tek seferlik ömür boyu lisans, tüm optimizasyonları uygulamayı ve Smart Game Mode, Koruma Modu, otomatik standby izleyicisi gibi otomasyon özelliklerini açar. Lisans ₺199,99'dur ve bir kodla etkinleştirilir. Aynı bilgisayara yeniden Windows kurarsanız aynı kodla tekrar etkinleştirirsiniz. [Fiyatlandırma](https://zerotick.app/tr/pricing) ve [iade koşulları](https://zerotick.app/tr/refunds) sayfalarına bakın.

## Güncellemeler nasıl çalışır?
Uygulama açıldıktan iki dakika sonra ve ardından altı saatte bir yeni sürüm denetler, varsa bir bant gösterir. Güncellemeyi siz başlatmadan hiçbir şey kurulmaz. Kurmadan önce RSA-2048 imzası ve kurulum dosyasının SHA-256 değeri doğrulanır. Güncellemeler ücretsizdir.

## Nasıl kaldırırım?
Windows'ta *Uygulamalar ve özellikler* bölümünü açın, **ZeroTick Optimizer**'ı seçip kaldırın. Orijinal ayarlarınızın geri yüklenmesini istiyorsanız önce Atomic Rollback'i kullanın.

## Nereden indiririm, dosyayı nasıl doğrularım?
Yalnızca [zerotick.app](https://zerotick.app) adresinden. SHA-256 değerini [README](../README.tr.md#indirmeyi-doğrula) içindeki değerle karşılaştırın ya da dosyayı VirusTotal'da kontrol edin.

## Kaynak kodu açık mı?
ZeroTick tescilli bir yazılımdır ve kaynak kodu yayınlanmaz. Bu depo belgeler, ekran görüntüleri, sürüm bilgileri ve herkese açık issue takibi içindir.

## ZeroTick'i kim geliştiriyor?
ZeroTick'i tek bir geliştirici yapıyor ve geliştirme sırasında yapay zeka araçlarından da yararlanıyor. İçindeki ayarlar geliştiricinin kendi kullandığı, araştırdığı, güvenliğini denetlediği ve test ettiği ayarlardır. Her birinin araç ipucu neyi değiştirdiğini söyler.

## Nasıl yardım alırım?
Sorular için [Tartışmalar](https://github.com/zerotickapp/zerotick/discussions), hatalar için [Issues](https://github.com/zerotickapp/zerotick/issues/new/choose), ya da support@zerotick.app adresine e-posta. Lisans anahtarınızı lütfen herkese açık yerlerde paylaşmayın.
