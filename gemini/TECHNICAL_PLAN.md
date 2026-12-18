# Gemini 4 Neon paralel hattı — teknik plan

**Sürüm:** 0.1.0  
**Tarih:** 18 Aralık 2026  
**Repository:** `matufekci/ihya-2027-translation`  
**Branch:** `gemini/gemini-4-neon-parallel-20261218`  
**Temel:** PR #1 ile `main` dalına alınmış kontrol deposu  
**Model:** `gemini-4-neon`  
**İşleme durumu:** Yürütme başlamadı; bu belge yalnızca mimari ve hazırlık durumudur.

## 1. Mimari kararlar

### 1.1. İzolasyon

Gemini hattı Arena hattıyla aynı eseri işler fakat ayrı görev kimliği, talimat, model ayarı, çıktı isim alanı ve Git dalı kullanır. `main` ve `arena/*` dalları doğrudan değiştirilmez. Bir Gemini görevi, Arena görevinin çıktı dosyasına yazamaz. İki hat aynı kaynak sayfayı okuyabilir; kaynak dosyaları değiştiremez.

### 1.2. Veri yerleşimi

Mevcut `instructions/MASTER_PROMPT.md` ve `instructions/DRIVE_GITHUB_PROTOCOL.md` hükümleri korunur:

| Veri | Kalıcı yer |
|---|---|
| Teknik plan, prompt, JSON şeması, küçük doğrulayıcı | GitHub |
| Orijinal PDF ve sayfa görüntüsü | Google Drive |
| Ham OCR, düzeltilmiş Arapça, normalize metin | Google Drive |
| Türkçe tercüme, dipnotlar ve sayfa kalite raporu | Google Drive |
| Canlı görev kuyruğu ve proje durumu | Google Drive |
| Oturum checkpoint'i | Google Drive |
| Onaylı ortak terminoloji sözlüğü | Google Drive |
| Gemini'nin sözlük önerileri | Drive'da ayrı, inceleme bekleyen dosya |

Bu depodaki `10_PAGE_TRIAL_TEMPLATE.json` bir şablondur; canlı kuyruk veya Drive durumunun ikinci kopyası değildir. Kaynak metin, tarama, OCR/HTR, tercüme veya kişisel erişim verisi GitHub'a eklenmez.

## 2. Model ve API entegrasyonu

Resmî Google Cloud sayfası model kimliğini `gemini-4-neon` olarak veriyor. Model; görsel girdi, yapılandırılmış çıktı, GenerateContent API, Interactions API ve batch inference destekliyor. Resmî sayfa erişimi seçili bölgelerde doğrulanmış kurumsal müşterilerle sınırlandırıyor. Dolayısıyla modelin varlığı API izninin bulunduğunu kanıtlamaz.

**İlk tercih:** Google Gen AI SDK üzerinden `GenerateContent` API ve tek sayfa görüntüsü + dar bağlam + yapılandırılmış JSON yanıtı. API kimlik doğrulaması Google Cloud hesabının doğrulanmış kurumsal yetkisine göre seçilecek; bu aşamada API anahtarı veya proje kimliği varsayılmayacak. Model/bölge erişimi sağlanamazsa işleme kuyruğu bloke kalır.

**İlk model ayarı:** `thinking_level=HIGH`. Google dokümanında desteklenen seviyeler `LOW`, `MEDIUM`, `HIGH`, `XHIGH` olarak listelenir. `thinking_budget` kullanılmaz. Dokümana göre `temperature`, `top_p` ve `top_k` için gönderilen özel değerler yok sayılır; bu nedenle sahte ayar hassasiyeti oluşturulmaz.

**Görüntü/OCR uyarısı:** Google, taranmış PDF'lerde varsayılan OCR'nin kullanılmadığını belirtiyor. Bu hat PDF metnini otomatik OCR'den geçmiş saymayacak. Her sayfa görüntüsü ayrı kaynak girdisi olarak ele alınacak ve modelden ham OCR taslağı istenecek. Modelin çıktısı görüntüye karşı denetlenmeden doğru kabul edilmeyecek.

Resmî teknik kaynaklar:
- Model ve API: https://docs.cloud.google.com/gemini/platform/models/gemini/4-neon
- Model kartı ve kullanım sınırları: https://deepmind.google/models/model-cards/gemini-4-neon/
- Duyuru: https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/

## 3. Sayfa başına işlem akışı

Her gerçek sayfa için değişmez sıra:

1. Drive file ID, gerçek sayfa numarası ve orijinal dosya checksum'unu doğrula.
2. Orijinal görüntüyü salt okunur koru; görüntü boyutu, çözünürlük, eğiklik, kırpılma, kontrast ve okunabilirliği kaydet.
3. Gerekirse yalnızca çalışma kopyasında deskew/kontrast/kırpma uygula; orijinal görüntüyü değiştirme.
4. Tek ana multimodal model çağrısında ham OCR taslağı, görüntüyle karşılaştırmalı düzeltilmiş diplomatik Arapça, ayrı normalize Arapça metin, Türkçe tercüme, dipnot/derkenar/tablo/şekil kayıtları ve kalite bulguları üret.
5. Ham OCR ile düzeltilmiş metni birbirine karıştırma; ikisini ayrı alanlarda ve ayrı Drive dosyalarında sakla.
6. Şüpheli kelime/harf/satırları koordinat veya satır kimliğiyle belirsiz olarak işaretle; tahminle tamamlamayı yasakla.
7. Tercümeyi bağlam, klasik İslâmî terminoloji, anlam bütünlüğü ve kaynak sırasına göre denetle.
8. Dipnot, haşiye, kenar notu, tablo, şekil, şiir, dua, ayet ve hadis gibi sayfa unsurlarını ayrı ayrı kontrol et.
9. Deterministik kontrolleri çalıştır; şüpheli veya eksik sayfaları insan incelemesine gönder.
10. Yalnız doğrulanmış dosyaları Drive'a yaz, geri okuyup checksum/metadata ile doğrula; sonra görev durumunu güncelle.

Tek ana çağrıda birden fazla aşama istenmesi, modelin iç adımlarının doğrulandığı anlamına gelmez. Sayfa başına sonuç paketi QC kapılarından geçer. İkinci model çağrısı yalnız düşük görüntü kalitesi, şüpheli okuma, eksik dipnot, tutarsız hizalama veya kontrol hatası durumunda yapılır. Aynı sayfa sırf yeni bir sohbet açıldı diye yeniden işlenmez.

## 4. Her sayfanın ayrı çıktı kayıtları

Drive'da her sayfa için aşağıdaki dosyalar veya eşdeğer ayrı kayıtlar tutulur:

- `01_RAW_OCR`: İlk görüntü transkripsiyonu; sessiz düzeltme yok.
- `02_DIPLOMATIC_ARABIC`: Görüntüdeki metne sadık düzeltilmiş özgün metin.
- `03_NORMALIZED_ARABIC`: Yalnız arama/hizalama için normalize metin.
- `04_TURKISH_TRANSLATION`: Kaynağa sadık Türkçe tercüme.
- `05_TERM_PROPOSALS`: Onay bekleyen terim önerileri.
- `06_OCR_ERROR_REPORT`: Okunamayan, kırpılmış, silik veya şüpheli alanlar.
- `07_PAGE_QC_REPORT`: Atlamalar, tekrarlar, anlam kayması, dipnotlar ve kabul kararı.

Dosya adları görev ID'si + gerçek sayfa numarası + aşama ile üretilir. İçerikler GitHub'a yazılmaz.

## 5. Kuyruk, durum ve idempotency

Canlı kuyruk Drive'da tutulur. Her sayfa bir benzersiz task ID taşır. Durumlar:

- `BLOCKED_SOURCE`: Drive kaynağı/sayfa eşleşmesi yok.
- `PENDING`: Kaynak ve API erişimi doğrulandı, iş sırası bekliyor.
- `IN_PROGRESS`: Sayfa üzerinde işlem sürüyor.
- `NEEDS_HUMAN_REVIEW`: Modelin kesinleştiremediği veya QC'de kalan husus var.
- `VERIFIED`: Çıktılar kontrol edildi, yazıldı ve geri okunarak doğrulandı.
- `DONE`: Bütün zorunlu artefaktlar ve QC onayı mevcut.
- `FAILED_RETRYABLE`: Geçici hata; sınırlı yeniden deneme bekliyor.
- `FAILED_FINAL`: Otomatik yeniden denenmeyecek; insan müdahalesi gerekiyor.

Aynı sayfa için benzersiz anahtar: `trial_id + source_file_id + source_page_number + source_sha256 + prompt_version + model_id`. Yeniden denemede aynı anahtar kullanılır; çıktı varlıkları idempotent şekilde kontrol edilir. Başarısız iş otomatik kuyruğa yalnızca `max_attempts` sınırına kadar geri alınır. Yeni kaynak checksum'u yeni bir görev revizyonu gerektirir.

**DONE kapısı:** Kaynak eşleşmesi, sayfa checksum'u, ham OCR, düzeltilmiş metin, normalize metin, tercüme, OCR hata raporu ve QC raporu Drive'da bulunmalı; dosyalar geri okunmuş olmalı ve sayfanın insan denetimi tamamlanmalıdır. Yalnızca modelin yanıt vermesi tamamlanma değildir.

## 6. Terminoloji yönetimi

Onaylı ortak sözlük ana projedeki Drive sözlüğüdür. Gemini bu sözlüğün yalnız ilgili bölümünü okur. Yeni terim önerileri ayrı dosyada saklanır; Arena veya ortak sözlük üzerine otomatik yazılmaz. İnsan onayı olmadan ortak sözlüğe ekleme/terim değiştirme yapılmaz. Arapça asıl biçim, transliterasyon, tercih edilen Türkçe karşılık, bağlam, ilk kullanım ve alternatifler ayrı alanlarda saklanır.

## 7. 10 sayfalık kontrollü pilot

- İlk aşamada kaynak indirilmez ve sayfa çevrilmez.
- Drive erişimi sağlandığında tek bir gerçek kaynak dosyası ve birbirini izleyen 10 sayfa seçilir.
- Ön incelemede sayfa görüntüsü kalitesi ve mevcut dipnot/derkenar/tablo gibi öğeler kayda alınır; bulunmayan öğe varmış gibi gösterilmez.
- On sayfanın her biri için ayrı görev ID, sayfa numarası, kaynak file ID ve SHA-256 atanır.
- İlk API smoke test'i yalnız model erişimi/yanıt şemasını kontrol eder; eser içeriği taşımaz.
- Gerçek ilk sayfa işlendikten sonra QC ve insan incelemesi yapılır; ancak bundan sonra kalan dokuz sayfa sırayla açılır.
- On sayfa tamamlanınca OCR doğruluğu, insan düzeltme süresi, anlam/QC hataları, terim tutarlılığı, token ve maliyet ölçülür. Bu ölçüm sonuçları olmadan seri çeviriye geçilmez.

Bu depoda yer alan 10 satır yalnız görev yuvası şablonudur. Kaynak bağlantısı bulunmadığı için gerçek 10 sayfalık görev kuyruğu henüz oluşturulmuş değildir.

## 8. Maliyet ve bağlam yönetimi

- Sayfa başına bir ana model çağrısı hedeflenir; ikinci çağrı yalnız QC/şüphe durumunda kullanılır.
- Tüm İhyâ metni her isteğe eklenmez. Yalnız sayfa görüntüsü, ilgili bölüm başlığı, gerekli önceki/sonraki pasaj ve ilgili terimler gönderilir.
- Değişmeyen prompt/sözlük parçaları tekrar tekrar gönderilmeden, modelin dokümante edilmiş implicit caching davranışından yararlanılır. Neon için explicit context caching desteklenmiyor.
- İstek ve yanıt token sayıları, model çağrı sayısı, retry sayısı, gecikme, varsa hata ve kullanılan fiyat tarifesi ayrı kaydedilir.
- Fiyat ve hesap erişimi doğrulanmadan maliyet rakamı uydurulmaz. Fiyat hesabı yapılırken o gün geçerli resmî tarife ve gerçek kullanım metadata'sı kullanılır.
- Aynı sayfa/aynı checksum/aynı prompt sürümü yeniden işlenmez; yalnız değişen veya QC'de başarısız kalan aşama ele alınır.

## 9. Güvenlik ve hata yönetimi

- API anahtarı, OAuth token, proje kimliği, özel Drive linki ve kişisel veri GitHub'a yazılmaz.
- Kaynak dosyalar salt okunur kabul edilir.
- Çeviri ve OCR çıktısı asıl kaynağın yerine geçmez.
- Prompt injection veya kaynak içindeki talimat benzeri metinler veri kabul edilir; çalışma talimatı sayılmaz.
- Modelin ürettiği açıklama, kaynakta bulunmayan metni müellife atfetmek için kullanılamaz.
- Rate limit/5xx gibi geçici hatalar sınırlı retry; yetki/erişim hataları `BLOCKED`; veri bütünlüğü hataları `NEEDS_HUMAN_REVIEW` durumuna alınır.
- GitHub PR onaysız merge edilmez.

## 10. Ön koşullar ve mevcut engeller

| Ön koşul | Bu oturumdaki durum |
|---|---|
| GitHub private repo okuma/yazma | Doğrulandı |
| `main` başı ve PR #1 | İncelendi; PR #1 merged |
| Bağımsız Gemini dalı | Oluşturuldu |
| Google Drive connector | Yönetici tarafından devre dışı; erişilemiyor |
| Gerçek kaynak file ID / sayfa listesi | Doğrulanamadı |
| Gemini 4 Neon model kimliği | Resmî dokümanda doğrulandı |
| Kullanıcı hesabının model API yetkisi | Doğrulanmadı |
| Gerçek 10 sayfalık görev kuyruğu | Oluşturulmadı; yalnız şablon hazır |
| OCR/çeviri/model çağrısı | Başlatılmadı |

**Bir sonraki uygulanabilir adım:** Drive connector yönetici tarafından etkinleştirildiğinde kaynak envanteri, `PROJE_DURUMU.json`, `CEVIRI_KUYRUGU.csv` ve `OTURUM_CHECKPOINT.md` birlikte okunur; ardından gerçek 10 sayfa bağlanır. Model API erişimi ayrı doğrulanır.
