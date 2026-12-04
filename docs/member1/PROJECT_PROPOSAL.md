# PCB Structure and Data Management

Bu bölüm Üye 1'in PCB ve veri yönetimi katkısını açıklar. Python standart kütüphanesi kullanılarak işlemlerin kimlik ve çalışma bilgilerini saklayan bağımsız bir modül geliştirilmiştir. Gerçek işletim sistemi işlemlerine müdahale edilmez.

PCB sınıfı PID, Process Name, Process State, CPU Burst Time, Priority, Arrival Time ve Remaining Time alanlarını içerir. İşlem adı ve durum metin, diğer alanlar tamsayıdır. Değiştirilemez veri nesneleri, kayıtların doğrulama dışında değiştirilmesini engeller. Güncelleme mevcut nesneyi değiştirmek yerine doğrulanmış yeni bir nesne üretir.

Kayıtlar PID anahtarlı bir Python sözlüğünde tutulur. Bu seçim kimlik üzerinden hızlı erişim ve benzersizlik kontrolü sağlar. Dış modüller salt okunur görünüm veya listeleme metodu üzerinden verilere ulaşır. Arayüzün gösterim biçimi veri yönetiminden bağımsızdır.

JSON veri setinde kamuya açık hazaltugrul/os-cpu-scheduling deposunun input.txt dosyasından dönüştürülmüş 25 örnek işlem bulunur. P1–P25 kimlikleri ad olarak korunmuş, sayısal kısımları PID yapılmıştır. Kaynak geliş ve CPU süreleri korunmuş, önceliklere 1 eklenerek 0–3 aralığı 1–4 aralığına taşınmıştır; 1 en yüksek önceliktir. RAM ve CPU kullanım alanları yalnızca çıktıdan çıkarılmış, ham kaynak korunmuştur. Tüm kayıtlar NEW durumundadır ve kalan süreleri CPU sürelerine eşittir. Hiçbir kayıt atılmamış, gerçek işletim sistemi ölçümü iddia edilmemiştir. Ayrıntılar data/DATASET_REPORT.md içindedir.

Beş temel işlem uygulanmıştır: add_process yeni kayıt ekler; remove_process kaydı siler; update_process PID dışındaki izin verilen alanları günceller; search_process PID ile arar; display_processes kayıt listesini döndürür. Silme işlemi kaydın depodan kaldırılmasıdır; sürecin TERMINATED durumuna geçirilmesiyle aynı değildir.

Doğrulama kapsamında pozitif ve benzersiz PID, boş olmayan ad, geçerli durum, pozitif CPU süresi, negatif olmayan geliş zamanı ve CPU süresini aşmayan kalan süre kontrol edilir. Priority için 1–5 sınırı ekip tasarım kararıdır; öğretim görevlisinin zorunlu koşulu olarak sunulmaz. Tamsayı alanlar bool ve kesirli değerleri kabul etmez. JSON yükleme tüm kayıtları doğruladıktan sonra toplu ekleme yapar. Herhangi bir hata veya PID çakışması durumunda mevcut kayıtlar korunur.

Modül durum adlarını doğrular; durum geçişleri, CPU seçimi ve kuyruk davranışı Üye 2 tarafından uygulanacaktır. Üye 3 aynı yönetici üzerinden CRUD sonuçlarını arayüze aktaracaktır. Güncelleme yeni nesne döndürdüğünden tüketicilerin dönen değeri kullanması veya PID ile yeniden sorgulaması gerekir. Öncelikte küçük değer daha yüksektir; simülasyon yaşam döngüsü kuralları ekip entegrasyonunda kararlaştırılacaktır.

Modülün doğruluğu unittest ile CRUD, sınır değerler ve hatalı dosyalar üzerinden kontrol edilmiştir. AI kullanım beyanı: başlangıç kodları kullanıcı tarafından sağlanmış; geliştirme, hata giderme, test ve dokümantasyon OpenAI Codex yardımıyla yapılmıştır. Öğrenci kodu incelemekten, anlamaktan ve katkısını doğru beyan etmekten sorumludur.
