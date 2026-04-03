# SecureMasker: Yerel Veri Anonimleştirme Aracı

SecureMasker, hassas verilerin (PII) kurum dışına veya internet ortamına çıkmadan, tamamen yerel ağda (on-premise) anonimleştirilmesi amacıyla geliştirilmiş bir yardımcı araçtır. KVKK ve GDPR uyumluluk süreçlerinde; log dosyaları, veritabanı dökümleri veya metin tabanlı dokümanlar üzerindeki hassas bilgilerin temizlenmesi ihtiyacına yönelik profesyonel bir çözüm sunar.

## Temel Özellikler

- Tam Yerel İşleme: Veri işleme mantığı tamamen yerel makinede çalışır; dış API çağrısı yapılmaz ve tarayıcı dışına veri iletilmez.
- Air-Gapped Uyumluluğu: İnternet erişimi kısıtlı veya tamamen kapalı devre sistemlerde çalışabilecek şekilde optimize edilmiştir.
- Esnek Veri Tanıma: TCKN, IBAN, Kredi Kartı numaraları, IP adresleri ve iletişim bilgileri gibi kritik veri türlerini Regex tabanlı motoruyla tespit eder.
- Çift Kanallı Anonimleştirme: İhtiyaca göre doğrudan maskeleme veya geri döndürülebilir tokenization (UUID) yöntemlerini destekler.
- Otomatik Raporlama: İşlem sonuçlarını ve istatistikleri kullanıcı dizini altında rapor olarak saklar.

## Mimari Yapı

Uygulama, performans ve hafiflik dengesi gözetilerek Python/FastAPI backend ve modern standartlarda HTML5/JS frontend mimarisi üzerine inşa edilmiştir. Dış kaynaklı font veya kütüphane bağımlılığı barındırmaz; bu sayede izole sistemlerde görsel kayıp yaşanmaz.

## Sürümler ve Kurulum Politikası

Proje, dağıtım senaryolarına göre iki farklı sürüm halinde sunulmaktadır:

### v1.1 - Standalone (Bağımsız) Sürüm
Bu sürüm, tüm kütüphane bağımlılıklarını paket içerisinde barındırır. Hiçbir aşamada internet bağlantısı gerektirmez.

1. Arşivi yerel bir dizine çıkartın.
2. `install.bat` dosyasını çalıştırın (Sanal ortam kurulumu yerel paketler üzerinden otomatik tamamlanacaktır).
3. `run.bat` dosyası ile uygulamayı başlatın.

### v1.0 - External (Harici) Sürüm
Bağımlılıkların kurulum anında indirilmesini gerektiren temel sürümdür.

1. `download_wheels.bat` dosyasını internet erişimi olan bir makinede çalıştırarak gereksinimleri indirin.
2. Hazırlanan klasörü hedef sisteme (air-gapped) taşıyın.
3. `install.bat` ve ardından `run.bat` komutlarını izleyin.

## Kullanım Rehberi

Uygulama başlatıldığında sisteminizdeki varsayılan tarayıcı üzerinden kontrol paneli açılacaktır. 

- Veri Girişi: Analiz edilecek dosyayı (TXT, CSV, XML, JSON, LOG) arayüze sürükleyip bırakın.
- Yöntem Seçimi: İş gereksinimlerinize göre maskeleme veya tokenization seçeneklerinden birini belirleyin.
- Sonuç ve Çıktı: İşlem tamamlandığında arayüz üzerinden sonuçları önizleyebilir ve anonimleştirilmiş dosyayı indirebilirsiniz. 
- Kayıt Lokasyonu: Tüm işlem çıktıları otomatik olarak sisteminizdeki PII_Anonymizer_Output klasöründe arşivlenir.

## Yasal Not ve Sorumluluk Reddi

Bu araç, veri anonimleştirme süreçlerini kolaylaştırmak için tasarlanmış teknik bir yardımcıdır. Veri setinin karmaşıklığına bağlı olarak tespit oranlarında farklılıklar oluşabilir. Kritik operasyonlarda manuel doğrulama yapılması ve sonuçların denetlenmesi önerilir.

---
Geliştirici: Tarık Cihangir Çanak
İletişim: [LinkedIn](https://www.linkedin.com/in/tcanak/)