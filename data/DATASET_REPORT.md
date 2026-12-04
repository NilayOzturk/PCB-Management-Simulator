# Veri Seti Dönüşüm Raporu

## Kaynak ve kapsam

Kaynak: https://github.com/hazaltugrul/os-cpu-scheduling/blob/main/input.txt
Ham indirme: https://raw.githubusercontent.com/hazaltugrul/os-cpu-scheduling/main/input.txt
Sütun açıklaması: https://github.com/hazaltugrul/os-cpu-scheduling/blob/main/README.md
İndirme tarihi: 28 Kasım 2026.

Bu, kamuya açık CPU zamanlama simülasyonu deposundaki örnek girdidir. Gerçek işletim sisteminden toplanmış ölçüm olduğu iddia edilmez; kaynak böyle bir veri toplama yöntemi belirtmez. RAM ve CPU kullanımının birimleri kaynak README'sinde belirtilmediği için varsayılmamıştır.

Orijinal dosya başlıksız, virgülle ayrılmış altı sütunlu 25 kayıt içerir. data/raw/input.txt indirilen baytlarla aynen saklanmıştır; satır sonları ve boşluklar değiştirilmemiştir. Kaynak README açıklaması data/raw/README.source.md içinde korunmuştur. İkinci indirmeyle bayt eşitliği doğrulanmıştır.

## Orijinal sütunlar ve dönüşüm

| Sıra | Kaynak alan | Açıklama | PCB karşılığı |
| --- | --- | --- | --- |
| 1 | process_name | P1–P25 işlem tanımlayıcısı | process_name aynen; P öneki çıkarılarak tamsayı pid |
| 2 | arrival_time | Sisteme geliş zamanı | arrival_time aynen |
| 3 | priority | 0 en yüksek, 1 yüksek, 2 orta, 3 düşük | priority = kaynak + 1 |
| 4 | burst_time | Gerekli CPU süresi | cpu_burst_time aynen |
| 5 | ram_required | RAM gereksinimi | JSON'dan çıkarıldı; ham dosyada korundu |
| 6 | cpu_usage | CPU kullanımı | JSON'dan çıkarıldı; ham dosyada korundu |

Virgül çevresindeki ve satır sonundaki boşluklar yalnızca ayrıştırma sırasında temizlendi. Kaynak sayısal değerler değiştirilmedi. Yeni alan state her kayıtta NEW; remaining_time kaynak burst_time değerine eşit olarak başlatıldı.

Modelin proje tasarım kararı olan 1–5 öncelik aralığına uymak için kaynak 0–3 değerlerine 1 eklendi ve 1–4 elde edildi. Bu monoton dönüşüm sıralamayı ve eşitlikleri korur; 1 en yüksek, 4 en düşük önceliktir. Bu veri setinde 5 kullanılmaz. Herhangi bir zamanlama algoritması uygulanmamıştır.

## Doğrulama ve sonuç

25 satırın tamamı incelendi ve dönüştürüldü. Kontroller: altı kaynak sütunu; P ile başlayan pozitif sayısal kimlik; sayısal alanların geçerliliği; kaynak önceliğinin 0–3 olması; sonuçta tam yedi alan; benzersiz pozitif tamsayı PID; pozitif CPU süresi; 1–4 veri seti önceliği (genel model 1–5); negatif olmayan geliş zamanı; geçerli NEW durumu; 0 <= remaining_time <= cpu_burst_time ve başlangıçta eşitlik; tam 25 kayıt. PCB modelinin doğrulaması ve yöneticinin duplicate kontrolü kullanılmıştır. Hatalı kayıt atlanmaz: dönüşüm hata vererek durur.

Başlangıç: 25 kayıt. Sonuç: 25 kayıt. Düşürülen kayıt: 0. Kaynak değer hatası düzeltmesi: 0. Yalnızca belgelenen biçim/tip, PID ve öncelik dönüşümleri yapıldı. Tüm işlemler P1–P25 sırasını korur. CPU süreleri 1–4; geliş zamanları 0–24; dönüştürülmüş öncelikler 1–4 aralığındadır.

## Tekrarlanabilirlik ve entegrasyon

`python convert_dataset.py` ham dosyadan tekrar doğrular; mevcut JSON aynıysa değiştirmez, farklıysa üzerine yazmayı reddeder. Çıktıyı yenilemek için önce mevcut JSON'u yedekleyip hedef konumdan taşıyın. Veri setini yüklemek için mevcut `load_processes(manager)` kullanılır. Aynı yöneticide PID çakışması hata üretir; yeniden başlatma için yeni PCBManager oluşturulur. Dönüşüm aracı standart kütüphaneyi kullanır.

Önceki JSON, test, README, proje önerisi ve doğrulama kaydı backups/dataset_20261128 altında korunmuştur. Model, yönetici ve yükleyici kodlarının değiştirilmesi gerekmedi. Üye 2 ve Üye 3 modülleri uygulanmadı. AI desteği: dönüşüm kodu, testler ve bu rapor OpenAI Codex yardımıyla hazırlandı.

## Üç kaynak kayıt ve temizlenmiş karşılığı

Kaynak: `P1,0, 1, 2, 574, 4`

```json
{
  "pid": 1,
  "process_name": "P1",
  "state": "NEW",
  "cpu_burst_time": 2,
  "priority": 2,
  "arrival_time": 0,
  "remaining_time": 2
}
```

Kaynak: `P2,1, 0, 1, 50, 6`

```json
{
  "pid": 2,
  "process_name": "P2",
  "state": "NEW",
  "cpu_burst_time": 1,
  "priority": 1,
  "arrival_time": 1,
  "remaining_time": 1
}
```

Kaynak: `P3,1, 3, 2, 515, 8`

```json
{
  "pid": 3,
  "process_name": "P3",
  "state": "NEW",
  "cpu_burst_time": 2,
  "priority": 4,
  "arrival_time": 1,
  "remaining_time": 2
}
```

## Kaynak bütünlük özeti

Ham dosya boyutu: 499 bayt. SHA-256: `f2679367a8ddff75e5359d57cac2fa1326e2ac6fafa43e3472c1b00474ed8507`.
