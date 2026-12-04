# Process Control Block Management Simulator — Üye 1

Bu eğitsel modül, gerçek işletim sistemi işlemlerini yönetmeden PCB kayıtlarını saklar ve doğrular. Kapsamı yalnızca Üye 1: PCB, veri yönetimi, CRUD ve JSON yüklemedir. Kuyruk, zamanlayıcı, durum geçiş algoritması, simülasyon motoru ve kullanıcı arayüzü diğer üyelerin sorumluluğundadır. member1_demo.py yalnızca API kullanım demosudur.

## Kurulum ve çalıştırma

Python 3.10 veya üzeri gerekir. Uygulama ve testler yalnızca standart kütüphaneyi kullanır; paket kurulumu gerekmez.

```powershell
cd "C:\Users\NK\Desktop\PCB simulator"
python member1_demo.py
python -m unittest discover -s tests -v
python -m compileall -q .
```

## Dosyalar

- pcb_model.py: yedi alanlı, doğrulanan, değiştirilemez PCB veri sınıfı; STATES ve PID kontrolü.
- pcb_manager.py: PID anahtarlı sözlükte kayıtlar ve beş CRUD metodu; atomik toplu ekleme.
- data_loader.py: UTF-8 JSON okuma ve tüm kayıtlar doğrulandıktan sonra ekleme.
- member1_demo.py: 25 kaydı yükler, listeler, örnek kayıt ekler/arar/günceller/siler ve duplicate hatasını gösterir. JSON dosyasına yazmaz.
- data/processes.json: 25 dönüştürülmüş kaynak kaydı.
- tests/test_pcb.py: modüle özel unittest testleri.
- PROJECT_PROPOSAL.md: proje önerisine eklenebilecek rapor bölümü ve AI beyanı.
- VERIFICATION.md: gerçekleşen çalıştırmalar ve kapsam kontrolü.
- backups/20261128_124357/: değişiklik öncesindeki dört Python dosyasının kopyaları.
- main copy.py: mevcut özgün demo, değiştirilmedi; PCB.display_info() desteği korundu.

## PCB ve alanları

PCB, işletim sisteminin bir işlemi tanımak ve izlemek için kullandığı bilgi kaydıdır. Bu projede dataclass ile temsil edilir.

| Alan | Tip | Anlam ve kural |
| --- | --- | --- |
| pid | int | Benzersiz, pozitif işlem kimliği; güncellenemez |
| process_name | str | İşlem adı; boş veya yalnızca boşluk olamaz |
| state | str | NEW, READY, RUNNING, WAITING veya TERMINATED |
| cpu_burst_time | int | Gereken CPU süresi; sıfırdan büyük |
| priority | int | 1–5 aralığında öncelik |
| arrival_time | int | Sisteme geliş zamanı; sıfır veya pozitif |
| remaining_time | int | Kalan CPU süresi; 0 ile cpu_burst_time arasında |

Süreler soyut simülasyon zaman birimleridir. Sayısal alanlarda bool, float ve sayısal metin kabul edilmez. Otomatik tip dönüşümü yapılmaz. Priority 1–5 sınırı proje tasarım kararıdır, öğretim görevlisinin zorunlu kuralı değildir. Bu kaynak veri setinde küçük sayı daha yüksek önceliktir (1 en yüksek, 4 en düşük). Durum ile kalan süre arasında ek yaşam döngüsü kuralı burada uygulanmaz; bu politika Üye 2'ye aittir.

## Veri yapısı ve CRUD

PCBManager, içeride dict[int, PCB] kullanır. PID ile arama/ekleme/silme ortalama O(1), listeleme O(n) maliyetlidir. processes özelliği dışarıya salt okunur canlı bir sözlük görünümü verir. PCB değerleri değiştirilemez; böylece yönetici doğrulaması atlanamaz.

- add_process(pcb): geçerli PCB'yi ekler ve eklenen nesneyi döndürür. Aynı PID varsa ValueError oluşur; eski kayıt korunur.
- remove_process(pid): kaydı sözlükten siler ve silinen PCB'yi döndürür. Bulunamazsa KeyError oluşur. Silme, TERMINATED durumuna geçirme değildir.
- update_process(pid, **changes): PID dışındaki altı alanı doğrular, yeni PCB oluşturur ve döndürür. Geçersiz güncelleme eski kaydı korur. Bilinmeyen alan ValueError üretir. PID'nin hem hedef parametresi hem güncelleme anahtarı olarak verilmesi Python tarafından TypeError ile reddedilir. Boş güncelleme eşdeğer yeni bir değer döndürür.
- search_process(pid): varsa PCB, yoksa None döndürür. Geçersiz PID için ValueError verir.
- display_processes(): eklenme sırasıyla yeni bir PCB listesi döndürür. Ekrana yazdırmayı çağıran arayüz yapar; boş depoda [] döner.

PCB.to_dict(), arayüz için yedi alanlı bağımsız sözlük üretir. PCB.display_info() eski demonun yazdırma yardımcısıdır. İş mantığı kullanıcı girdisi istemez ve başarı mesajı basmaz.

## Veri seti ve yükleme politikası

GitHub hazaltugrul/os-cpu-scheduling deposundan 25 kayıt kullanılır. PID 1–25, adlar P1–P25; CPU süresi 1–4, öncelik 1–4, geliş zamanı 0–24 aralığındadır. Önceliğe 1 eklenerek kaynak sırası korunmuştur: 1 en yüksek, 4 en düşük. Tüm başlangıç durumları NEW ve remaining_time = cpu_burst_time değerindedir. Gerçek işletim sistemi ölçümü iddiası yoktur. Kaynak sütunları, dönüşüm ve bütünlük özeti data/DATASET_REPORT.md içindedir. Ham girdi data/raw/input.txt konumundadır. `python convert_dataset.py` dönüşümü tekrar doğrular; farklı bir JSON'un üzerine yazmaz.

load_processes(manager, path) bir JSON dizi bekler; varsayılan yol modül konumuna göre çözülür ve çalışma dizinine bağlı değildir. Her öğe tam yedi alanlı nesne olmalıdır. Eksik/fazla alan, yinelenen JSON anahtarı, hatalı tip/değer, dosya içi veya depodaki duplicate PID reddedilir. Eksik/okunamayan dosya, bozuk JSON ve bozuk UTF-8 açıklamalı ValueError üretir. Kayıt numaraları 1'den başlar. Herhangi bir hata varsa hiçbir kayıt eklenmez. Boş JSON dizisi geçerlidir.

Aynı yöneticiye tekrar yükleme duplicate hatası üretir; sessiz üzerine yazma yoktur. Testi tekrarlamak veya veri setini sıfırlamak için yeni PCBManager oluşturun. CRUD değişiklikleri bellektedir; diske kaydetme bu kapsamda uygulanmamıştır.

## Üye 2 ve Üye 3 entegrasyonu

İki modül de aynı PCBManager örneğini kullanmalıdır:

```python
from pcb_model import PCB
from pcb_manager import PCBManager
from data_loader import load_processes

manager = PCBManager()
load_processes(manager)
manager.add_process(PCB(201, "Worker", "NEW", 6, 2, 0, 6))
process = manager.search_process(201)
updated = manager.update_process(201, priority=3)
rows = [process.to_dict() for process in manager.display_processes()]
```

Üye 2 geçişin uygunluğunu kendi modülünde kontrol ettikten sonra state ve remaining_time alanlarını update_process ile birlikte güncelleyebilir. Bu modül yalnızca alan değerlerini denetler; geçiş sırası belirlemez. Nesnelere doğrudan atama yapılamaz. Güncelleme yeni PCB döndürdüğü için eski referanslar eski değeri gösterir: dönen değeri kullanın veya PID ile yeniden arayın. Kuyrukta PID tutmak bu sözleşmeyle uyumludur; kuyruğun kendisi burada yoktur.

Üye 3 dönüş değerlerini gösterir; ValueError doğrulama/yükleme hatasını, KeyError bulunamayan güncelleme/silmeyi temsil eder. Arama sonucunda None kontrol edilmelidir. Alan adları JSON, PCB ve arayüzde aynıdır. Döngüsel import yoktur: model bağımsızdır, yönetici modele, yükleyici modele bağlıdır; main bunları birleştirir. Çok iş parçacıklı erişim için senkronizasyon sağlanmaz.

## Test kapsamı ve AI beyanı

23 unittest metodu; beş CRUD işlemi, tüm alanlarda hatalı tip ve sınırlar, duplicate PID, atomik güncelleme/toplu yükleme, olmayan kayıt, eksik alan, yanlış JSON yapısı, bozuk/eksik dosya, yeniden yükleme ve salt okunur depolamayı kapsar. Alt testler aynı metot içinde farklı değerleri sınar. Gerçek çalıştırma sonuçları VERIFICATION.md içindedir.

Kodun geliştirilmesi, testler ve dokümantasyon OpenAI Codex yardımıyla hazırlanmıştır. Başlangıç kodları kullanıcıya aittir. Öğrenci çözümü incelemeli, tasarım kararlarını anlamalı ve bireysel sözlü değerlendirmede açıklayabilmelidir. Bu modülün birim testleri Üye 3'ün genel entegrasyon ve simülasyon testlerinin yerine geçmez.

Veri seti güncellemesi: convert_dataset.py ve tests/test_dataset_conversion.py eklendi. Önceki veri seti ve güncellenen belgeler backups/dataset_20261128 altında korundu. Güncel veri setinde öncelik yönü kaynakla tanımlıdır; Üye 2 bu sözleşmeyi kullanmalıdır.
