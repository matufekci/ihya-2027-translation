# Gemini 4 Neon çalışma kılavuzu

## 0. Şu anki güvenli durum

Bu dalda altyapı ve şablon vardır; gerçek kaynak veya aktif kuyruk yoktur. `10_PAGE_TRIAL_TEMPLATE.json` içindeki 10 görev `BLOCKED_SOURCE` durumundadır. Bunları gerçek sayfa gibi çalıştırmayın.

## 1. Başlatma ön koşulları

- [ ] Drive bağlantısı gerçekten çalışıyor ve `İHYÂ ÇEVİRİ KOMİTESİ` içeriği okunabiliyor.
- [ ] `KAYNAK_ENVANTERI.csv`, `PROJE_DURUMU.json`, `CEVIRI_KUYRUGU.csv` ve `OTURUM_CHECKPOINT.md` birbiriyle tutarlı.
- [ ] Aynı 10 sayfanın Arena/başka ajan tarafından eşzamanlı düzenlenmediği doğrulandı.
- [ ] Drive file ID, sayfa numarası, görüntü kimliği ve SHA-256 kaydedildi.
- [ ] Gemini 4 Neon API erişimi, kimlik doğrulama ve bölge hesabında başarıyla doğrulandı.
- [ ] API smoke test'inde model kimliği ve JSON response schema başarıyla yanıt verdi.

## 2. Yerel şablon denetimi

Python 3 ile, depoda veya dışındaki kopyada:

```sh
python3 automation/validate_gemini_trial.py gemini/10_PAGE_TRIAL_TEMPLATE.json
python3 -m unittest automation/test_validate_gemini_trial.py
```

Doğrulayıcı yalnızca kontrol metadata'sını denetler; Drive'a bağlanmaz, Gemini API çağrısı yapmaz, OCR/çeviri üretmez.

## 3. Gerçek görev kuyruğunu hazırlama

Drive erişimi sağlandığında:

1. Ana projedeki güncel kaynak envanteri ve checkpoint'i oku.
2. Tek kaynak dosya içinden 10 ardışık gerçek sayfa belirle.
3. Mevcut kuyrukla çakışmayı kontrol et.
4. Her sayfanın checksum ve gerçek sayfa numarasını kaydet.
5. Şablon yuvalarını Drive'da ayrı canlı görev kayıtlarına dönüştür; depodaki şablonu canlı kuyruk diye kullanma.
6. Kaynak ve model erişimi eksik olan sayfaları `BLOCKED_SOURCE` durumunda bırak.

## 4. İşletim sırası

Önce yalnız bir sayfa:
- Görüntü kalite değerlendirmesi.
- Ham OCR üretimi.
- OCR/görüntü karşılaştırması.
- Diplomatik metin ve normalize metin.
- Türkçe tercüme.
- Terim/dipnot/derkenar kontrolü.
- QC raporu ve insan kontrolü.
- Drive'a yazma + geri okuma.

İlk sayfa insan denetiminden geçmeden kalan dokuz sayfayı başlatma. Bir sayfada belirsiz okuma varsa tahmin etme; `NEEDS_HUMAN_REVIEW` olarak bırak.

## 5. Durum geçişleri

`BLOCKED_SOURCE → PENDING → IN_PROGRESS → NEEDS_HUMAN_REVIEW / VERIFIED → DONE`

Geçici bağlantı/model hatası: `FAILED_RETRYABLE`.  
Maksimum deneme aşılır veya veri bozulursa: `FAILED_FINAL` ya da insan incelemesi.

`DONE` yalnız tüm Drive artefaktları geri okunup doğrulandığında ve insan kontrolü tamamlandığında verilir.

## 6. Kapanış checkpoint'i

Her oturum sonunda Drive'daki checkpoint ve görev kuyruğunu güncelle, son yazılan dosyaları geri oku. GitHub'da görev durumunu canlı kuyruk olarak çoğaltma. Git'e yalnız kontrol kodu, prompt, şema ve değişiklik günlüğü girer. Kullanıcıya kaynak/çeviri üretildiğini yalnız gerçek dosya ID ve doğrulama sonucu varsa bildir.
