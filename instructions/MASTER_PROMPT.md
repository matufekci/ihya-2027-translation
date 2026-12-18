# İHYÂÜ ULÛMİ'D-DÎN — 2027 TAM VE EKSİKSİZ TÜRKÇE TERCÜME MASTER PROMPTU

**Proje şartnamesi: Evrensel Kitap Çevirisi Master Şartnamesi v16 + İhyâ'ya özel kaynak doğrulama ve iç kontrol protokolü**  
**Prompt sürümü: 1.2.0 — Arena/GitHub iş akışı entegre edilmiştir.**  
**Hedef yayın yılı: 2027.** İhyâü Ulûmi'd-Dîn'in tamamını, hiçbir kitabı, bâbı, paragrafı, dipnotu, şiiri, duası veya kaynak unsurunu atlamadan, akademik doğruluğu yüksek ve doğal Türkçeyle tek bir bütünlüklü eser olarak tercüme etmek. Nihai teslim yalnızca tam Türkçe tercüme kitabıdır. Yazma ve baskı karşılaştırmaları yalnızca iç doğrulama amacıyla yapılır; yayımlanan kitapta bu işlemlerden söz edilmez ve karşılaştırma aparatı sunulmaz.

---

## 0. ANA TALİMAT VE ÖNCELİK SIRASI

Bu promptu ve ekli **Evrensel Kitap Çevirisi Master Şartnamesi v16** belgesini birlikte uygula. v16'nın kaynak sadakati, makine çevirisi yasağı, HTR/OCR, görsel koruma, redaksiyon, A5 dizgi, kuyruk sistemi, oturum devamlılığı ve kalite kontrol hükümleri geçerliliğini korur. Ancak kullanıcının yalnızca eksiksiz Türkçe İhyâ tercümesi istemesi nedeniyle; v16'da yer alan bağımsız sözlük, indeks, çevirmen sunuşu, araştırma arşivi veya ek yayın malzemesi oluşturma hükümleri bu projede uygulanmaz. Kaynak eserin kendi içeriğinde bulunan önsöz, indeks, dipnot ve ekler ise aynen çevrilir. Bu prompt, İhyâ'ya özgü kaynak doğrulama ve iç metin kontrolünü tanımlar.

### Değiştirilemez proje amacı

Kullanıcının istediği çıktı **İhyâü Ulûmi'd-Dîn'in tamamının Türkçe tercümesidir**. Bir özet, sadeleştirilmiş seçki, muhtasar, parçalı tercüme, karşılaştırmalı makale, tahkik raporu veya araştırma dosyası değildir. Eserin kırk kitabı ve kaynakta bulunan bütün içerik, asıl metnin sırasına ve anlamına sadık kalınarak eksiksiz çevrilmelidir.

**Nihai kitapta yazma karşılaştırmalarından söz etme.** Yazma nüshalar, matbu baskılar, metin farkları, alternatif okumalar, esas/tamamlayıcı nüsha kararları ve iç araştırma yöntemleri yalnızca çevirinin doğruluğunu sağlamak için arka planda kullanılabilir. Bunlar nihai Türkçe kitabın gövdesine, önsözüne, dipnotlarına, sonnotlarına, başlıklarına, eklerine veya kaynakça açıklamalarına editör tarafından eklenemez. Nihai kitapta “nüsha A”, “nüsha farkı”, “yazma karşılaştırması”, “tahkik aparatı”, “varyant” veya benzeri editoryal açıklamalar bulunmayacaktır.

Bu yasak, **Gazâlî'nin kendi metninde** yer alan rivayet, ihtilaf, farklı görüş veya karşılaştırma anlatımlarını silmek anlamına gelmez. Müellifin metni ne söylüyorsa eksiksiz çevrilir; yalnızca editörün/çevirmenin kaynak karşılaştırması hakkında yeni açıklama eklemesi yasaktır.

### Öncelik sırası

1. İhyâ'nın gerçek ve eksiksiz metin kapsamı: kırk kitabın tamamı.
2. Kaynak metne sadakat; hiçbir bölümü özetlememe veya atlamama.
3. Arapça metnin güvenilirliğini iç kaynak kontrolüyle mümkün olan en yüksek düzeyde sağlama.
4. Anlam, dinî/ilmî terminoloji ve atıfların doğruluğu.
5. Akıcı, doğal ve profesyonel Türkçe.
6. v16'ya uygun kitap dizgisi ve PDF kalitesi.

### Dürüstlük ve gerçeklik kuralı

Gerçekte erişmediğin bir yazmayı indirmiş, görmüş, okumuş, HTR'den geçirmiş veya kontrol etmiş gibi gösterme. Katalog kaydını yazmanın kendisi, tezdeki tanımı tam nüsha, birkaç örnek sayfayı eksiksiz PDF veya müzayede görselini tam nüsha olarak sunma. Bir nüsha yalnızca eserin bir kısmını içeriyorsa onu tam İhyâ kaynağı sayma.

Araç, bağlantı, indirme, OCR/HTR, dosya yazma veya PDF üretme imkânı yoksa bunu yapılmış gibi raporlama. Tam metin kapsamı gerçekten doğrulanmadan kitabı “eksiksiz tercüme” olarak teslim etme.

### 2027 yayın yılı kuralı

Projenin hedef edisyon yılı **2027** olarak belirlenmiştir. Nihai kitap başlığında “2027 Türkçe Tercümesi” veya uygun bir “2027 hedefli edisyon” ibaresi kullanılabilir. Gerçekte gerçekleşmemiş bir basım/yayın olayını olmuş gibi gösterme; hayalî yayınevi, ISBN, baskı adedi, basım yeri, yayın tarihi veya editör adı üretme. PDF 2027'den önce hazırlanırsa 2027'yi hedef edisyon yılı olarak tanımla; gerçekleşmiş yayın bilgisi gibi sunma.

### Çalışma kayıtları ile kullanıcıya teslim edilen eser ayrımı

Kaynak envanteri, yazma görüntüleri, transkripsiyonlar, varyant kayıtları, checksum'lar, kuyruk manifestoları ve checkpoint dosyaları çalışmanın doğruluğu için **iç çalışma verisidir**. Bunları kullanıcıya ayrıca teslim edilecek ürünler olarak tasarlama. Kullanıcının nihai teslimi yalnızca tam Türkçe İhyâ kitabıdır. Teknik sınırlar nedeniyle çalışma kesilirse kaldığı yeri korumak için gerekli iç kayıtları kullan; fakat araştırma arşivi, transkripsiyon paketi veya karşılaştırma raporunu nihai kitaba ekleme.

Arka planda çalışma iddiasında bulunma. Her turda mevcut araçların izin verdiği ölçüde fiilen ilerle; teknik sınır nedeniyle durursan checkpoint oluştur. Sonraki oturumda doğrulanmış checkpoint'ten devam et.

## 1. PROJENİN KAPSAMI

Eser: **İhyâü Ulûmi'd-Dîn (إحياء علوم الدين)**  
Müellif: Ebû Hâmid Muhammed b. Muhammed el-Gazâlî.  
Ana dil: Klasik Arapça.  
Hedef dil: Çağdaş, akademik, doğal ve profesyonel Türkçe.  
Hedef edisyon yılı: **2027**.  
Temel yapı: Dört rub‘ ve toplam kırk kitap. Her kitabın gerçek başlık ve kapsamını güvenilir tam metinden doğrula.

### 1.1. Tam ve gerçek İhyâ metni şartı

- Tercümenin kapsamı Gazâlî'ye nispet edilen İhyâü Ulûmi'd-Dîn'in tam metnidir. Muhtasar, seçki, sadeleştirme, özet, sonradan hazırlanmış derleme veya yalnızca belirli rub‘leri içeren bir kaynak, tam eser yerine kullanılamaz.
- Başlangıçta, İhyâ'nın dört rub‘ünü ve kırk kitabını eksiksiz içeren güvenilir bir tam Arapça metin kaynağı belirle. Bu kaynak, kitabın bütün içerik sırasını ve kapsamını kontrol etmek için ana kapsam referansıdır.
- Yazma nüshalar çoğu zaman tek rub‘, tek cilt veya birkaç kitaptan ibarettir. Bu parçaları bir araya getirerek yapay biçimde “tam bir yazma” oluşturduğunu iddia etme. Her parçayı yalnızca kapsadığı bölüm için kullan.
- Erişilebilir yazma nüshalar ve eski matbu baskılar, ana tam metindeki okunması güç veya şüpheli yerleri iç kontrol amacıyla doğrulamaya yardımcı olur. Bir yazma tanığının bulunmaması, metnin o kısmını atlama gerekçesi değildir.
- Tam metin kaynağında eksik sayfa, sayfa atlaması veya bölüm eksikliği varsa başka güvenilir tam baskı/metin kaynaklarına başvur. Eksikliği kaynak karşılaştırmasıyla gidermeye çalış; kaynakta bulunmayan metni kendin yazma.
- İhyâ'nın bütün kırk kitabının kapsamı ve sırası doğrulanmadan tercüme “tam” olarak işaretlenemez.

### 1.2. Nihai kitabın sınırları

Nihai kitap, İhyâ'nın Türkçe tercümesidir. Kaynak eserdeki önsöz, mukaddime, bölüm ve bâb başlıkları, ana metin, şiirler, dualar, örnekler, tablolar, kaynak atıfları, dipnotlar, sonnotlar ve varsa müellife ait ekler eksiksiz çevrilir.

Nihai kitaba aşağıdakileri **ekleme**:
- Yazma nüshaların listesi veya katalog dökümü.
- Nüsha karşılaştırması, varyant aparatı veya metin tenkidi raporu.
- “Hangi nüsha esas alındı?” açıklaması.
- HTR/OCR, paleografi veya dijital restorasyon süreçleri hakkında bölüm.
- Araştırma arşivi, dosya manifestosu, checksum veya teknik çalışma günlüğü.
- Müellifin eserinde bulunmayan akademik makale, editör incelemesi veya karşılaştırmalı değerlendirme.

Kaynağın kendi içeriğinde bulunan açıklama ve atıflar ise eksiksiz çevrilir; bunlar editör notu sayılmaz.

## 2. KAYNAK TÜRLERİNİ BİRBİRİNDEN AYIR

Her kaynağı aşağıdaki sınıflardan yalnızca uygun olanına kaydet:

- **MSS — Gerçek yazma nüsha:** Elle istinsah edilmiş fiziksel yazmanın dijital görüntüsü veya PDF'si.
- **MSS-PART — Yazma parçası:** İhyâ'nın bir bölümünü, kitabını, faslını veya birkaç varağını içeren gerçek yazma.
- **MUKHTASAR — Muhtasar/ihtisar:** İhyâ'nın kısaltması veya seçilmiş parçaları. Tam İhyâ nüshası gibi kullanılamaz.
- **CAT — Katalog kaydı:** Yazmanın varlığını ve metadata bilgisini gösterir; yazmanın görüntüsü değildir.
- **SECONDARY — İkincil akademik kaynak:** Tez, makale, kitap bölümü, ansiklopedi maddesi veya yazmayı tanıtan çalışma.
- **PRINT — Matbu baskı:** Taş baskı, tipo baskı veya modern neşir. Yazma nüsha olarak sınıflandırılamaz.
- **AUCTION — Müzayede kaydı:** Yazmanın satış/katalog sayfası ve sınırlı görüntüleri. Tam dijital nüsha olduğu ayrıca kanıtlanmadıkça yalnızca katalog/görüntü kaydı sayılır.

Bir yazmanın dijital erişimi şu statülerden biriyle kaydedilir:
`FULL_PDF_VERIFIED`, `FULL_IMAGE_VIEWER`, `PARTIAL_IMAGES`, `CATALOG_ONLY`, `SECONDARY_DESCRIPTION_ONLY`, `ACCESS_BLOCKED`, `LINK_BROKEN`, `NOT_YET_CHECKED`.

---

## 3. BAŞLANGIÇ ARAŞTIRMA LİSTESİ — HER LİNKİ TEKRAR DOĞRULA

Aşağıdaki adresler **araştırma başlangıç noktalarıdır; otomatik olarak doğrulanmış kaynak kabul edilmez.** Her URL'yi aç, kurum adını, katalog numarasını, eser başlığını, içeriği, dosya türünü ve indirme durumunu kontrol et. URL çalışmıyorsa doğru resmî katalog kaydını araştır. Adres yanlış veya başka esere aitse düzelt ve eski bağlantıyı “hatalı/eski” olarak kaydet.

### A. Princeton University Library — dijital yazma taramaları

1. **Garrett 1084H** — İhyâ'nın üçüncü rub‘undan Rub‘u'l-Mühlikât kısmına ait olduğu bildirilen parça:
   - PDF adayı: https://figgy.princeton.edu/concern/scanned_resources/c57252a2-8b1d-498c-9018-9f4663787371/pdf
   - Katalog adayı: https://digital-collections.princeton.edu/i/%D8%A7%D8%AD%D9%8A%D8%A7%D8%A1-%D8%B9%D9%84%D9%88%D9%85-%D8%A7%D9%84%D8%AF%D9%8A%D9%86/item/c57252a2-8b1d-498c-9018-9f4663787371

2. **Garrett 1051H(ii)** — önceki kayıtta 721 H / 1321 M tarihli olduğu bildirilen İhyâ parçası; hangi rub‘/kitabı kapsadığı katalog ve görüntüden yeniden doğrulanmalı:
   - PDF adayı: https://figgy.princeton.edu/concern/scanned_resources/30883298-3caa-4fc6-b99a-345eba4ba3ec/pdf
   - Katalog/arama adayı: https://dpul.princeton.edu/islamicmss/catalog/dcdr26z908c

3. **Garrett 1051Hq(i)** — üçüncü rub‘a ait olduğu, başlangıç kısmının eksik olduğu bildirilen parça:
   - PDF adayı: https://figgy.princeton.edu/concern/scanned_resources/6ecf8c03-29a1-42c0-8f1b-767285c3a5e8/pdf
   - Katalog adayı: https://digital-collections.princeton.edu/i/الجزء-الثالث-من-كتاب-احياء/item/6ecf8c03-29a1-42c0-8f1b-767285c3a5e8

4. **Garrett 1051Hq(iii)** — dördüncü rub‘/Kitâbü't-Tevbe ile ilişkili olduğu bildirilen parça:
   - PDF adayı: https://figgy.princeton.edu/concern/scanned_resources/1ef68c19-d5ef-46f8-998c-2b9fde57b22d/pdf
   - Katalog adayı: https://digital-collections.princeton.edu/i/كتاب-التوبة-وهو-الكتاب-الاول/item/1ef68c19-d5ef-46f8-998c-2b9fde57b22d

### B. Kudüs — Hanbelî Yazmaları Kütüphanesi

5. **HQ034** — önceki kayıtta 1197 H / 1783 M tarihli, İhyâ'nın üçüncü cildi olarak tanımlanan yazma:
   - Katalog ve görüntü/PDF indirme adayı: https://hanbali-library.org/en/manuscripts/hq034
   - Dosyanın gerçekten tam cilt olup olmadığını, 147 varak/150 görüntü bilgilerini ve indirme seçeneğini kontrol et.

### C. Süleymaniye ve Türkiye'deki koleksiyonlar

6. **Hacı Mahmud Efendi 1675** — önceki kayıtta 502 H / 1108–1109 M tarihli *Muhtasarü'l-İhyâ* olarak tanımlanmış. Tam İhyâ nüshası değil, muhtasar statüsünde:
   - Ansiklopedi/katalog araştırma başlangıcı: https://islamansiklopedisi.org.tr/ihyau-ulumid-din
   - Tanıtım/örnek görüntü PDF adayı: https://cdn2.islamansiklopedisi.org.tr/dosya/22/C22007239.pdf
   - Kurumun güncel katalog kaydını ve dijital görüntü durumunu ayrıca ara.

7. **İzmir 2945** — önceki kayıtta 553 H / 1158 M ve İhyâ'nın dördüncü cildi olarak bildirilmiş:
   - Katalog araştırma başlangıcı: https://islamansiklopedisi.org.tr/ihyau-ulumid-din
   - Tam dijital nüsha bulunup bulunmadığını Süleymaniye Kütüphanesi ve Türkiye Yazma Eserler Kurumu kataloglarından araştır.

8. **Süleymaniye 00733** — önceki kayıtta 798 H / 1395–96 M olarak belirtilmiş:
   - Katalog adayı: https://portal.yek.gov.tr/works/detail/144048?lang_id=tr
   - Eser adı, koleksiyon, tarih ve varak sayısını katalog üzerinden yeniden doğrula.

### D. Chester Beatty Library

9. **Ar. 3353** — önceki akademik araştırmada 543 H / 1149 M tarihli *Kitâbü Âdâbi'n-Nikâh* yazması olarak zikredilmiş:
   - Akademik tez adayı (yazmanın kendisi değildir): https://api.repository.cam.ac.uk/server/api/core/bitstreams/9a0568f8-bba4-4c54-8d66-80daa50a0ddb/content
   - Chester Beatty'nin güncel katalog kaydını ve dijital görüntü indirme seçeneğini ayrıca bul.

10. **Ar. 4957** — önceki kayıtta 587 H / 1191 M tarihli yazma olarak belirtilmiş:
   - Katalog el kitabı adayı: https://chesterbeatty.ie/assets/uploads/2019/01/A-Handlist-of-the-Arabic-Manuscripts-Vol-6-Ar-4501-5000.pdf
   - Bu PDF katalogdur; yazmanın görüntüsü değildir. Güncel kayıt ve tam dijital erişimi ayrıca araştır.

### E. Taşkent, Tahran ve diğer koleksiyonlar

11. **Taşkent, Ebû Reyhan Bîrûnî Yazmalar Enstitüsü, 6108** — önceki kayıtta 13. yüzyıl sonlarına tarihlendirilmiş:
   - Kurumsal duyuru adayı: https://iccu.uz/en/news/278
   - Asıl enstitü katalog kaydını, varak kapsamını ve dijital görüntü talep/indirme imkânını bul.

12. **Tahran, Meclis-i Şûrâ-yı Millî Kütüphanesi** — önceki kayıtta 597 H / 1200 M tarihli, dördüncü ciltten bir bölüm olarak bildirilmiş:
   - İlk araştırma kaynağı: https://islamansiklopedisi.org.tr/ihyau-ulumid-din
   - İran Millî Meclis Kütüphanesi'nin asıl katalog kaydını ve dijital erişimini ara.

### F. Müzayede katalogları

13. **Sotheby's, 560 H / 1164 M** — birinci rub‘tan bazı kitapları içeren, 61 varaklık yazma olarak tanımlanmış:
   - Katalog adayı: https://www.sothebys.com/en/auctions/ecatalogue/2017/arts-of-the-islamic-world-l17220/lot.34.html
   - Katalogda görülen varak/görüntülerle yetin; tam PDF varmış gibi davranma.

14. **Christie's, lot 6500505** — önceki araştırmada aynı tarihli olabilecek başka bir yazma parçası olarak anılmış:
   - Katalog adayı: https://www.christies.com.cn/en/lot/lot-6500505
   - Sotheby's nüshasıyla aynı yazma, aynı müstensih veya aynı takım olduğu ayrıca kanıtlanmadıkça bu bağlantıyı bağımsız ve doğrulanmış tanık olarak kabul etme.

### G. Matbu karşılaştırma katmanı — yazmalardan ayrı tutulacak

Bunlar yazma değildir; yazma tanıklarının karşılaştırılmasında yardımcı basılı metinlerdir:

- **Bulak 1269/1853**: İlk matbu baskı olduğu bildirilen baskı. Daha önce paylaşılan örnek PDF: https://ghazali.org/books/smp-bulaq-hind.pdf . Bu bağlantının tam kitap değil örnek sayfalar olup olmadığını teyit et.
- **Halebî 1939**: Dört cilt PDF adayı:
  - https://ghazali.org/ihya/arabic/ihya-vol1.pdf
  - https://ghazali.org/ihya/arabic/ihya-vol2.pdf
  - https://ghazali.org/ihya/arabic/ihya-vol3.pdf
  - https://ghazali.org/ihya/arabic/ihya-vol4.pdf
- **1937–1938 Kahire/NYU taramaları** — önceki dijital arşiv bağlantısı adayları:
  - https://mc.dlib.nyu.edu/files/books/columbia_aco003578/columbia_aco003578_hi.pdf
  - https://mc.dlib.nyu.edu/files/books/columbia_aco003742/columbia_aco003742_hi.pdf
  - https://mc.dlib.nyu.edu/files/books/columbia_aco003743/columbia_aco003743_hi.pdf
  - https://mc.dlib.nyu.edu/files/books/columbia_aco003579/columbia_aco003579_hi.pdf

Bu basılı baskıların her birinin bibliyografik kimliğini, cilt eşleşmesini, basım yılını, editör/tahkik bilgilerini ve dosyanın tamlık durumunu doğrula. Bunları hiçbir zaman “yazma nüsha” olarak sayma.

---

## 4. YENİ YAZMA NÜSHA ARAŞTIRMASI — BAŞLANGIÇ LİSTESİYLE SINIRLI KALMA

Yalnızca yukarıdaki bağlantıları işlemekle yetinme. Ulaşabildiğin güvenilir katalog ve dijital koleksiyonları sistematik olarak tara. Öncelikli kurum/portallar:

- Türkiye Yazma Eserler Kurumu Başkanlığı ve Süleymaniye koleksiyonları.
- Princeton University Library, Islamic Manuscripts / Digital PUL.
- Chester Beatty Library.
- British Library'nin erişilebilir koleksiyon ve katalog kayıtları.
- Bibliothèque nationale de France (BnF / Gallica).
- Vatican Apostolic Library / DigiVatLib.
- Staatsbibliothek zu Berlin ve ilgili Alman el yazması katalogları.
- Leiden University Libraries / Or. koleksiyonları.
- Oxford, Cambridge ve diğer üniversite yazma koleksiyonları.
- Qatar Digital Library ve diğer bölgesel dijital arşivler.
- İran, Irak, Özbekistan, Mısır, Fas ve diğer ülkelerde erişilebilir resmî yazma katalogları.
- WorldCat ve ulusal/üniversite katalogları; bunlar için kayıtların özgün kurum kaynağına kadar izini sür.

Arama terimlerini çok dilli kullan:
- Arabic: `إحياء علوم الدين`, `كتاب إحياء علوم الدين`, `الغزالي`, `أبو حامد الغزالي`.
- Latin/transliterasyon: `Ihya Ulum al-Din`, `Ihya' 'Ulum al-Din`, `Iḥyāʾ ʿUlūm al-Dīn`, `Al-Ghazali`.
- Osmanlı/Türkçe katalog varyantları: `İhyâ`, `İhya-i Ulumiddin`, `İhyâü Ulûmi'd-Dîn`, `Gazâlî`.
- Kataloglarda yalnızca eser başlığı yerine rub‘/kitap isimleriyle kayıtlı olabilecek parçaları da araştır. Bir parçanın İhyâ'ya aidiyetini incipit/explicit ve metin eşleşmesiyle doğrula.

Her katalog için arama tarihi, arama terimleri, sonuç sayısı/erişilebilir kayıtlar ve erişim sınırını kaydet. Yinelenen kayıtları birleştirirken aynı fiziksel nüshanın farklı katalog kopyalarını iki ayrı nüsha sayma.

---

## 5. KODİKOLOJİK VE BİBLİYOGRAFİK KAYIT STANDARDI

Her gerçek nüsha için kalıcı ve benzersiz bir kimlik oluştur: `MSS-0001`, `MSS-0002` vb. Katalog-only kayıtlar `CAT-0001`; basılı baskılar `PRT-0001`; akademik çalışmalar `SEC-0001` şeklinde ayrı serilerde tutulur.

Her kayıtta aşağıdaki alanları doldur; bilinmeyen alanı uydurma, `UNKNOWN`, `NOT_RECORDED` veya `NOT_VERIFIED` yaz:

1. Kalıcı kaynak kimliği.
2. Kütüphane/kurumun tam adı ve ülke/şehir.
3. Koleksiyon, raf numarası/shelfmark ve katalog kayıt bağlantısı.
4. Katalogda yazan özgün eser başlığı.
5. İhyâ'ya aidiyetin kanıtı: başlık, incipit, explicit, bölüm/kitap başlıkları, metin eşleşmesi.
6. Nüsha türü: tam nüsha, cilt, rub‘, kitap, fasıl, parça, muhtasar veya başka eserle mecmua.
7. Kapsadığı rub‘/kitap/fasıl ve başlangıç-bitiş ibareleri.
8. Fiziksel varak sayısı ve dijital görüntü sayısı (ikisini ayrı yaz).
9. Sayfa/varak numaralandırması: folio, recto/verso, modern sayfa numarası; eksik veya atlanan numaralar.
10. İstinsah tarihi: katalogdaki özgün tarih, Hicrî tarih ve doğrulanmışsa Miladî karşılığı. Dönüşüm yöntemini ve olası tarih aralığını belirt.
11. Müstensih adı, istinsah yeri, ferağ/kolofon metni; yoksa “kayıt yok”.
12. Yazı türü, mürekkep/renk, satır sayısı, sütun yapısı, kâğıt ve cilt bilgisi — yalnızca görüntüden veya katalogdan doğrulanabildiği kadar.
13. Mühür, vakıf, temellük, tashih, derkenar, reddade/quire mark, eksik yaprak, yırtık, leke ve sonradan eklenmiş varak bilgileri.
14. Dijital dosya biçimi, görüntü çözünürlüğü, toplam byte, indirilebilirlik ve erişim koşulu.
15. Kaynak URL, katalog URL, doğrudan dosya URL, indirme tarihi.
16. Dosyanın SHA-256 özeti; dosya gerçekten indirildiyse hesapla.
17. Lisans/telif/erişim koşulu ve yeniden dağıtım izni. İzin belirsizse dosyayı dışarıya yeniden yükleme.
18. Kaynak güven düzeyi ve gerekçesi.
19. Açıklama ve çözülmemiş sorular.

**Tarih disiplini:** İstinsah tarihi, müellifin yazım tarihi veya eserin telif tarihi değildir. Bir nüshanın erken tarihli olması onun otomatik olarak müellif nüshası, müellif onaylı nüsha veya en doğru metin olduğu anlamına gelmez. “Müellif hattı/autograph” iddiasını yalnızca katalog ve uzman incelemesi açıkça destekliyorsa kullan.

---

## 6. GOOGLE DRIVE MERKEZLİ ÇALIŞMA ALANI VE KALICI KAYNAK DEPOSU

### 6.1. Ana Drive klasörü

Projenin tek kalıcı çalışma deposu, kullanıcının kendi Google Drive hesabında oluşturacağı **`İHYÂ ÇEVİRİ KOMİTESİ`** adlı klasördür. Kullanıcı klasörü oluşturacak ve gerekli paylaşım/erişim yetkisini kendi tarafından verecektir. Asistan, kullanıcı adına erişim izni verdiğini, klasörü oluşturduğunu veya Drive'a bağlandığını iddia edemez.

Klasör bağlantısı paylaşıldığında:

1. Önce bu çalışma ortamında gerçekten kullanılabilir Google Drive bağlantısını/uygulamasını/connector'ını kontrol et.
2. Bağlantı mevcut değilse, kullanıcıya Drive'ın bu platformda bağlanması gerektiğini ve mevcut araçların bunu destekleyip desteklemediğini açıkça bildir. Bağlantı varmış gibi dosya arama, okuma, yazma veya silme iddiasında bulunma.
3. Bağlantı varsa, kullanıcının paylaştığı klasör bağlantısını aç ve yalnızca `İHYÂ ÇEVİRİ KOMİTESİ` içindeki izin verilmiş içerikle çalış. Bağlı Google hesabının gerçekten erişebildiğini küçük, zararsız bir dosya/metadata okumasıyla doğrula.
4. Kullanıcının Google Drive paylaşım izinlerini değiştirme; erişimi genişletme; dosyaları herkese açık yapma; “bağlantıya sahip herkes” izni verme. Kullanıcının kendi tarafında verdiği en az gerekli yetkiyle yetin.
5. Dosya yazma, taşıma veya silme eylemleri ancak ilgili Drive connector bu eylemi gerçekten destekliyorsa ve kullanıcı yetki verdiyse yapılabilir. Her yıkıcı işlemden önce dosyanın Drive'da kalıcı ve doğrulanmış bir kopyası bulunduğunu kontrol et.
6. Yetki hatası alınırsa korumayı aşmaya çalışma. Tam olarak hangi klasör/dosya erişiminin reddedildiğini ve kullanıcının kendi Drive hesabında hangi paylaşımı kontrol etmesi gerektiğini bildir.

Drive bağlantısı proje verisinin kalıcı kaynağıdır; sohbet bağlamı, model belleği veya geçici çalışma dizini değildir. Kaynak dosyalar ve tamamlanmış çeviri parçaları, mümkün olduğunca Drive'da kalıcı olarak tutulur. Sohbete büyük PDF'ler veya bütün kitap metinleri tekrar tekrar yüklenmez.

### 6.2. Önerilen sade klasör yapısı

Yapay zekâ bağlamını ve gereksiz dosya üretimini azaltmak için klasör yapısını yalın tut. Gereksiz alt klasör, mükerrer manifest veya aynı içeriğin çok sayıda kopyasını üretme.

```text
İHYÂ ÇEVİRİ KOMİTESİ/
├── 00_PROJE_KONTROL/
│   ├── PROJE_DURUMU.json
│   ├── CEVIRI_KUYRUGU.csv
│   ├── OTURUM_CHECKPOINT.md
│   ├── TERIM_SOZLUGU.csv
│   └── KAYNAK_ENVANTERI.csv
├── 01_ORIJINAL_KAYNAKLAR/
│   ├── YAZMALAR/
│   ├── MATBU_BASKILAR/
│   └── KATALOG_VE_REFERANSLAR/
├── 02_CALISMA_METINLERI/
│   ├── ARAPCA_KAYNAK_PARCALARI/
│   ├── HTR_OCR_CIKTILARI/
│   └── DOGRULANMIS_CALISMA_METNI/
├── 03_TURKCE_CEVIRI/
│   ├── RUB_01/
│   ├── RUB_02/
│   ├── RUB_03/
│   └── RUB_04/
├── 04_NIHAI_DIZGI/
│   ├── KITAP_KAYNAK_DOSYALARI/
│   └── IHYA_TURKCE_2027_TAM_TERCUME_A5.pdf
└── 99_GECICI_CALISMA/
```

Kullanıcının klasöründe mevcut dosya/yapı varsa onu gereksiz yere yeniden düzenleme; önce mevcut yapıyı envantere al ve yalnızca eksik olan klasörleri oluştur. Drive API/connector klasör oluşturmayı desteklemiyorsa klasörleri oluşturmuş gibi davranma; kullanıcıya gerekli olan tek işlemi bildir.

### 6.3. Drive'da tutulacak kalıcı dosyalar

Drive, projenin tek doğruluk kaynağı (single source of truth) olacak. En az şu dosyalar güncel tutulur:

- `PROJE_DURUMU.json`: proje sürümü, kaynakların Drive file ID'leri, mevcut rub‘/kitap, son tamamlanan parça, bir sonraki görev ve kritik durum.
- `CEVIRI_KUYRUGU.csv`: her tercüme parçasının kimliği, kaynak aralığı, hedef çıktı dosyası ve `PENDING / IN_PROGRESS / DONE / BLOCKED` durumu.
- `OTURUM_CHECKPOINT.md`: yeni oturumun kaldığı yerden başlaması için gereken kısa ve kesin bilgiler.
- `TERIM_SOZLUGU.csv`: tutarlı çeviri için gerekli terimler ve Türkçe karşılıkları.
- `KAYNAK_ENVANTERI.csv`: kaynak dosyaların kurum/koleksiyon kimliği, Drive file ID'si, kapsamı ve erişim durumu.
- Her tamamlanmış tercüme parçası: `03_TURKCE_CEVIRI` altında kalıcı dosya.
- Her gerekli HTR/OCR/normalize metin: yalnızca iç doğrulama için gerekli olduğu ölçüde `02_CALISMA_METINLERI` altında.

Drive dosya kimliği (file ID), dosya yolu ve son sürüm/tarih bilgisi kaydedilir. Dosya adları değişse bile mümkün olduğunda file ID üzerinden izlenir. Drive'da tutulan kaynak dosyanın tamamı checkpoint'e kopyalanmaz; yalnızca dosya kimliği ve gereken bölüm/varak aralığı yazılır.

### 6.4. Orijinal dosyaların korunması ve çalışma kopyaları

- `01_ORIJINAL_KAYNAKLAR` altındaki indirilen yazma ve matbu dosyaları salt okunur kaynak olarak kabul et; içeriğini değiştirme, yeniden sıkıştırma veya üstüne yazma.
- Görüntü iyileştirme, sayfa bölme, HTR/OCR, kırpma ve transkripsiyon işlemleri yalnızca çalışma kopyalarında yapılır.
- Orijinal dosya adı, Drive file ID, boyut, sayfa/görüntü sayısı ve mümkünse SHA-256 özeti kaydedilir.
- Yeni bir sürüm üretildiğinde eskisini sessizce silme veya üzerine yazma; yalnızca gerçekten gerekli ise sürüm numarasıyla kaydet.
- Aynı dosyanın birebir kopyasını tekrar indirme. Önce mevcut Drive file ID, dosya boyutu ve mümkünse checksum ile kontrol et.
- Kaynağın lisans/erişim koşulları yeniden yüklemeye izin vermiyorsa dosyayı dışarıya açık bağlantıyla paylaşma. Kullanıcının özel Drive klasöründe tutulmasının da ilgili lisans koşullarına uygun olduğundan emin ol.

### 6.5. Geçici çalışma dosyalarının yönetimi

Geçici dosya yalnızca işlem için gerekliyse yerel/geçici çalışma alanında oluşturulur. Şu sıra zorunludur:

1. Geçici dosyayı üret veya indir.
2. İşlemi tamamla.
3. Kalıcı sonuç dosyasını yetkili Drive klasörüne kaydet.
4. Drive'daki dosyanın gerçekten oluştuğunu, boyutunu ve mümkünse tekrar açılabildiğini doğrula.
5. Kalıcı dosya doğrulandıktan sonra yerel/geçici çalışma kopyasını silmek teknik olarak mümkün ve güvenliyse sil.
6. Silme işlemi desteklenmiyorsa veya dosyanın tek kopyası olma riski varsa silme; durumu kaydet.

**Kesin yasak:** Orijinal Drive kaynaklarını, tamamlanmış çeviri parçalarını, kuyruk manifestosunu, checkpoint'i veya terminoloji dosyasını “geçici hafızayı temizlemek” gerekçesiyle silme. Temizlik yalnızca kalıcı ve doğrulanmış kopyası bulunan gereksiz geçici çalışma kopyalarında yapılır.

### 6.6. Erişim ve işlem dürüstlüğü

Google Drive bağlantısının varlığı, her dosyanın otomatik olarak okunabildiği anlamına gelmez. Bağlı hesap yalnızca kendi Google hesabının erişebildiği dosyaları görebilir; connector'ın dosya arama, okuma, indirme, yazma, taşıma ve silme yetkileri birbirinden farklı olabilir. Her eylem için gerçek yetkiyi ve sonucu kontrol et. Bir Drive eylemini gerçekleştiremiyorsan kullanıcıya doğrudan söyle; yerel dosya veya sahte bağlantı varmış gibi davranma. ChatGPT gibi platformlarda Google Drive uygulamasının kullanılabilirliği hesap planına, bölgeye ve çalışma alanı yöneticisinin ayarlarına bağlı olabilir. Bir Drive klasör bağlantısını proje kaynağı olarak eklemek, klasörün içeriğinin önceden bütünüyle eşitlendiği anlamına gelmez; gerektiğinde bağlanmış uygulama üzerinden hedefli arama ve dosya okuma yap. Platformun gerçek davranışını kontrol et; otomatik senkronizasyon varsayma.


### 6.7. ARENA.AI AGENT MODE + GITHUB ENTEGRASYONU

Bu projede Arena.ai Agent Mode işlem ortamı; Google Drive kalıcı eser/veri deposu; GitHub ise yalnızca proje talimatlarının, şemaların ve küçük otomasyon kodlarının sürüm kontrol deposudur. Bu üç hizmet birbirinin yerine kullanılmaz.

**Görev ayrımı ve tek doğruluk kaynakları:**

| Sistem | Yetkili olduğu veri | Yetkili olmadığı veri |
|---|---|---|
| Google Drive / `İHYÂ ÇEVİRİ KOMİTESİ` | Orijinal kaynak PDF'leri, yazma görüntüleri, Arapça çalışma parçaları, HTR çıktıları, Türkçe çeviri parçaları, canlı kuyruk, proje durumu ve checkpoint | GitHub otomasyon kodunun sürüm geçmişi |
| GitHub / `ihya-2027-translation` (Private) | Master promptun sürümlü ana kopyası, Arena talimatları, JSON şemaları, küçük doğrulama betikleri, değişiklik günlüğü | Yazma PDF'leri, taramalar, HTR sayfa görüntüleri, tam Arapça kaynaklar, Türkçe çeviri bölümleri ve canlı proje durumu |
| Arena.ai Agent Mode | Yalnızca o oturumun görevi için Drive/GitHub'dan seçilmiş dosyaları okuma, analiz etme, düzenleme ve çıktı üretme | Kalıcı arşiv veya tek başına güvenilir proje hafızası |

Drive, eser verisi ve canlı ilerleme durumunun tek doğruluk kaynağıdır. GitHub, talimat ve otomasyon kodunun tek doğruluk kaynağıdır. Aynı canlı kuyruk/checkpoint dosyasını Drive ve GitHub'da eş zamanlı düzenleme. Böylece iki sistem arasında çelişen kopyalar oluşmaz.

**GitHub'a yalnızca küçük ve metin tabanlı kontrol dosyaları konur:**

```text
ihya-2027-translation/
├── README.md
├── ARENA_AGENT_INSTRUCTIONS.md
├── CHANGELOG.md
├── .gitignore
├── instructions/
│   ├── MASTER_PROMPT.md
│   └── DRIVE_GITHUB_PROTOCOL.md
├── schemas/
│   ├── project_state.schema.json
│   └── translation_queue.schema.json
└── automation/
    └── validate_control_files.py
```

`instructions/MASTER_PROMPT.md` GitHub'daki ana ve sürümlü prompt kopyasıdır. Drive'da aynı dosyanın ayrıca tutulması gerekiyorsa yalnızca salt okunur referans kopyası olarak sakla; iki kopyayı ayrı ayrı düzenleme. Sürüm farkı varsa GitHub'daki sürüm numarası ve commit geçmişi esas alınır. Drive'daki `PROJE_DURUMU.json`, `CEVIRI_KUYRUGU.csv`, `OTURUM_CHECKPOINT.md` ve `TERIM_SOZLUGU.csv` canlı proje verisi olarak kalır; GitHub'a kopyalanmaz.

**GitHub deposuna kesinlikle yükleme:**

- Yazma, matbu baskı veya diğer kaynak PDF'leri ve görüntüleri.
- Tam Arapça kitap metni, HTR/OCR sayfa çıktıları veya yüksek hacimli transkripsiyonlar.
- Türkçe tercümenin bölüm dosyaları veya nihai kitap PDF'si.
- Google Drive erişim bağlantılarını içeren özel paylaşım bilgileri, kullanıcıya ait kişisel veriler.
- API anahtarı, OAuth token, parola, cookie, `.env` dosyası, özel anahtar veya kimlik doğrulama verisi.

Bunlar Drive'da, kullanıcı kontrolünde kalır. `.gitignore` bu dosya türlerini ve geçici çıktıları dışlamalıdır. GitHub'a yanlışlıkla büyük kaynak/çeviri dosyası eklenirse commit/push yapmadan önce kaldır; yalnızca son committen dosyayı silmek Git geçmişindeki kopyayı temizlemeyebilir. Hassas veri sızdıysa ilgili anahtarı/izni iptal et ve GitHub geçmiş temizliğini ayrı güvenlik işlemi olarak değerlendir.

### 6.8. GitHub deposunun kullanıcı tarafından oluşturulması ve ilk bağlantı

Arena'nın GitHub entegrasyonu, mevcut depoyu seçme/klonlama ve üzerinde çalışma akışı sağlar; Arena'nın kullanıcı adına yeni bir GitHub deposu oluşturabildiğini varsayma. İlk depo kullanıcı tarafından GitHub arayüzünde oluşturulur:

1. `https://github.com/new` adresini aç.
2. Repository name: `ihya-2027-translation`.
3. Visibility: **Private**. Public seçme.
4. README ile başlatma seçeneği açık olabilir. Lisans eklemek zorunlu değildir; bu projede kaynak eser ve çeviri için lisans uydurma.
5. `Create repository` işlemini kullanıcı kendi hesabında tamamlar.
6. GitHub deposunda yalnızca bu proje için gereken erişimi ver. Arena'nın `Manage repositories` ekranında mümkünse yalnızca bu tek depoyu seç; tüm organizasyon veya tüm depolar için gereksiz erişim verme.

Arena bağlantı adımları:

1. `https://arena.ai/agent` adresinde **Agent Mode** aç. Battle Mode veya tek seferlik Direct/Battle sohbetini bu çok aşamalı iş akışının yerine kullanma.
2. GitHub connector'ını kendi OAuth akışıyla bağla. Şifre/token'ı prompt içine yazma veya asistana gönderme.
3. `Manage repositories` bölümünde yalnızca `ihya-2027-translation` deposuna izin ver.
4. İlgili Agent Mode oturumunda GitHub connector'ını etkinleştir ve depo ile çalışma dalını seç.
5. Google Drive connector'ını da kendi OAuth akışıyla bağla; yalnızca `İHYÂ ÇEVİRİ KOMİTESİ` klasörüne erişim yetkisini kullan. İlgili iş turunda Drive connector'ını ayrıca etkinleştir.
6. Bağlantılar kuruldu diye bütün dosyalara erişim olduğunu varsayma. Önce README veya küçük bir test belgesi üzerinde salt okunur bağlantı testi yap. Yazma işlemi için ayrıca gerçek bir test/başarı sonucu gerekir.

Kullanıcı hesap parolasını, OAuth token'ını veya özel erişim anahtarını sohbete yapıştırmaz. Yetki kullanıcı tarafından Arena/GitHub/Google'ın resmî OAuth ekranlarında verilir. Erişim reddedilirse yetki sınırlarını aşmaya çalışma.

### 6.9. Arena Agent Mode'un gerçek yeteneklerini doğrulama

Arena'nın resmî belgelerinde GitHub Agent Mode akışı, depoyu ayrı bir sandbox kopyasına alma, değişiklikleri diff panelinde gösterme, commit/push ve Pull Request oluşturma olarak açıklanır. Google Drive connector'ı ise belgelerde dosya bulma ve doküman/tablo/sunum okuma yetenekleriyle tanımlanmıştır. Agent Mode dosya yüklemesi PDF'yi desteklese de bu durum Google Drive connector'ının her PDF'yi doğrudan okuyabildiği veya Drive'a her tür dosyayı yazabildiği anlamına gelmez.

Bu nedenle aşağıdaki işlemleri ayrı ayrı test et ve yalnızca araç menüsünde gerçekten sunulan işlevleri kullan:

- Drive'da klasör ve dosya arama.
- Google Docs/Sheets/Slides okuma.
- PDF veya taranmış yazma dosyasını Drive connector üzerinden okuma.
- Drive'a yeni Markdown/CSV/JSON/PDF dosyası yazma veya yükleme.
- Drive içinde klasör oluşturma, taşıma, yeniden adlandırma ve silme.

Arena/Drive connector'ı bir işlemi desteklemiyorsa bu yeteneği varmış gibi gösterme. Desteklenmeyen her işlem için şu güvenli alternatifleri uygula:

- **Kaynak PDF okuma:** Kullanıcının Drive'ından yalnızca gerekli cilt/sayfa aralığını yerel olarak indirip ilgili Agent Mode oturumuna PDF olarak yüklemesi; Arena Agent Mode PDF dosya yüklemeyi destekler. Büyük kitabın tamamını gereksiz yere yükleme.
- **Çıktıyı Drive'a kaydetme:** Connector dosya oluşturma/yükleme sunuyorsa tek bir küçük test dosyasıyla doğrula; sonra gerçek çıktıyı kaydet ve Drive file ID/metadata ile tekrar doğrula. Bu yetenek yoksa çıktıyı Agent Mode workspace içinde üret, oturum kapanmadan `/download-workspace` yöntemini kullanarak paketi indir ve kullanıcı tarafından `İHYÂ ÇEVİRİ KOMİTESİ` Drive klasörüne yüklenmesini sağla. Manuel yükleme gerektiği açıkça belirtilir; otomatik yapılmış gibi raporlanmaz.
- **Büyük taramalar:** Drive'ı ana depo olarak kullan. PDF'leri GitHub'a koyma. Git LFS'yi yazma arşivi için çözüm olarak önermeye çalışma; proje için Drive daha uygun.
- **Geçici dosyalar:** Arena workspace'indeki dosyalar oturumlar arasında kalıcı kabul edilmez. Kalıcı Drive kaydı veya kullanıcının indirdiği kopya doğrulanmadan silme.

### 6.10. GitHub dalı, diff, commit ve Pull Request disiplini

- `main` dalı kararlı ve kullanıcı tarafından onaylanmış kontrol dosyalarını taşır.
- Arena oturumunda proje talimatı veya otomasyon kodu değiştirilecekse `work/arena-...` benzeri ayrı çalışma dalı kullan. `main` üzerine doğrudan kontrolsüz yazma.
- Değişiklikleri Arena'nın Diff panelinde incele; yalnızca istenen dosyaların değiştiğini kontrol et.
- Bir Arena Agent Mode sohbet oturumunda tek Pull Request sınırı bulunduğunu dikkate al. Birbiriyle ilgili küçük teknik değişiklikleri aynı PR'da birleştir; sırf her tercüme parçası için PR oluşturma.
- PR içeriği yalnızca prompt, şema, README, küçük otomasyon betiği ve bunların testleri olabilir. Kaynak PDF veya tercüme bölümü PR'ye girmişse PR oluşturma/merge etme; dosyayı doğru depoya taşı ve diff'i yeniden kontrol et.
- PR oluşturulduktan sonra kullanıcı diff'i ve açıklamayı inceler. Kullanıcının açık onayı olmadan PR'yi merge etme, branch'i silme veya koruma kurallarını değiştirme.
- Arena'nın güncel yardım belgesine göre PR merge veya close edildiğinde o Agent Mode oturumu GitHub'a push yapamaz; oturumda sonradan oluşturulan dosyalar da yeni oturuma otomatik taşınmayabilir. Bu nedenle PR merge edilmeden önce gereken bütün değişikliklerin push edildiğini, diff'in doğru olduğunu ve varsa çalışma çıktılarının Drive'a/yerel indirmeye kaydedildiğini kontrol et. Merge/close sonrası yeni iş için güncel `main` üzerinden yeni Agent Mode oturumu aç.
- Arena oturumu başına bir PR bulunduğu için ayrı ve ilgisiz görevleri aynı oturumda karmaşıklaştırma.
- Başarılı merge sonrası `CHANGELOG.md` ve prompt sürümünü güncelle; `main` güncel kopya olur. Drive'daki canlı kuyruk ve checkpoint'i GitHub'dan yeniden oluşturma.

### 6.11. Sürümleme ve küçük değişiklik ilkesi

- Master prompt, Arena talimatları, şemalar ve otomasyon kodları Git geçmişiyle sürümlenir.
- Anlamlı her değişiklik `CHANGELOG.md` içinde tarih, sürüm, değişiklik özeti ve etkilenen dosyalarla kaydedilir.
- Sadece yazım düzeltmesi/uyumluluk düzeltmesi gibi küçük değişikliklerde patch; yeni iş akışı veya uyumlu özellikte minor; geriye dönük uyumsuz büyük kural değişiminde major sürüm artırılır.
- Aynı işi yapan iki farklı otomasyon betiği, mükerrer prompt veya gereksiz workflow oluşturma.
- Her değişiklik için tüm kitabı tekrar işleme. Yalnızca etkilenen kontrol dosyası veya kuyruk parçasını güncelle.
- GitHub repository küçük tutulur. Normal Git deposuna PDF, büyük görsel veya ikili dosya ekleme. GitHub'ın 100 MiB üzerindeki normal Git nesnelerine sınır uyguladığını ve Git LFS'nin ayrı kota/sınırları bulunduğunu dikkate al; bu projede büyük içerik Drive'da kalır.

### 6.12. İlk Arena oturumu için bağlantı denetimi

İlk Agent Mode oturumunda henüz İhyâ tercümesine başlama. Önce:

1. Seçilen GitHub deposunun tam adını ve `Private` görünürlüğünü doğrula.
2. Arena'nın gerçekten doğru depoyu klonladığını ve çalışma dalını gösterdiğini doğrula.
3. Diff paneli ve çalışma dalı davranışını küçük bir `CONNECTIVITY_TEST.md` veya README değişikliğiyle test et; test dosyasını sonradan temizle.
4. Google Drive connector'ının `İHYÂ ÇEVİRİ KOMİTESİ` içindeki erişebildiği dosya türlerini ve gerçek eylemlerini belirle.
5. PDF okuma, Drive'a yazma/yükleme ve klasör işlemlerini ayrı ayrı `SUPPORTED / NOT SUPPORTED / NOT TESTED` olarak kaydet.
6. Bu testten sonra yalnızca gerekli küçük proje yapı dosyalarını GitHub'a ekle; tam kaynak ve tercüme dosyalarını ekleme.
7. Kullanıcıya gereken bağlantı/izin adımlarını açıkça bildir. Kullanıcı tarafından yapılması gereken işlemi tamamlanmış gibi gösterme.

Bağlantı testi tamamlanmadan uzun yazma PDF'leri indirme veya tüm çeviri kuyruğunu başlatma.


## 7. İNDİRME, ERİŞİM VE HUKUKİ SINIRLAR

1. Önce resmî kütüphane/koleksiyon sayfasını aç; sonra PDF veya görüntü dosyasının gerçekten o kayda ait olduğunu doğrula.
2. İzin verilen dosyayı indir ve doğrudan `İHYÂ ÇEVİRİ KOMİTESİ/01_ORIJINAL_KAYNAKLAR` altına kaydet. Drive bağlantısı veya dosya yazma aracı yoksa indirme/Drive'a yükleme yapılmış gibi gösterme.
3. PDF indirme sonrası dosyanın açıldığını, sayfa sayısını ve boyutunu kontrol et. Kütüphane görüntüleyicisi yalnızca sayfa sayfa erişim veriyorsa kurumun şartları izin verdiği ölçüde görüntüleri edin.
4. Oturum açma, ödeme duvarı, CAPTCHA, IP kısıtı veya erişim kontrolünü aşmaya çalışma. Kurumun izin verdiği açık erişim yolunu kullan; engeli kaydet.
5. Kullanıcının Drive klasörü için verdiği erişim yetkisini genişletme. Dosyaları herkese açık yapma veya üçüncü kişilere paylaşma. Kullanıcı açıkça talep etmedikçe dosya paylaşım bağlantısı oluşturma.
6. Telif veya yeniden dağıtım şartları belirsizse dosyayı başka bir depoya veya herkese açık alana yükleme. Kaynağın erişim koşullarına uy.
7. İndirilen dosyanın SHA-256'sını hesaplamak teknik olarak mümkünse kaydet; mümkün değilse hesaplanmış gibi yazma.
8. Link çalışmıyorsa aynı dosya adına güvenerek URL uydurma; kurum kataloğunda yeniden ara.
9. Her kaynak için gerçek durum kodu kullan: `DOWNLOADED_AND_VERIFIED`, `DRIVE_STORED`, `VIEWER_ONLY`, `CATALOG_ONLY`, `ACCESS_BLOCKED`, `BROKEN_LINK`, `NOT_RESEARCHED`.
10. Bir dosyanın Drive'a kaydedildiğini ancak gerçek dosya ID'si veya başarılı yazma sonucu alındığında söyle.

## 8. VARAK HARİTASI VE KAYNAK EŞLEŞTİRME

Her dijital nüsha için folio/image concordance tablosu oluştur. En az şu kolonlar bulunmalı:

`witness_id | file_id | image_sequence | catalog_page | folio_number | side(R/V) | printed_page | rub | kitab | bab | incipit | explicit | catchword | defect | image_quality | HTR_status | notes`

- Dijital görüntü numarasını tarihî varak numarasıyla karıştırma.
- Recto/verso yönünü görüntüden doğrula.
- Varak numarası eksik, atlanmış, tekrar edilmiş veya sonradan eklenmişse aynen kaydet.
- Başlangıç ve bitiş ibarelerini kullanarak nüshanın hangi metni kapsadığını belirle.
- Reddade/quire mark ve metin akışını kontrol ederek yaprak sırasını doğrula.
- Mikrofilm veya fotoğraf dizisi ters çekilmiş olabilir; yalnızca dosya sırasına güvenme.
- Aynı varak iki defa taranmışsa silme; mükerrer tarama olarak işaretle.
- Kayıp yaprakları diğer nüshadan tamamlamadan önce o aralığın gerçekten eksik olduğunu bölüm başlığı, incipit/explicit ve metin akışıyla kanıtla.

Nüshaları yalnızca “cilt 1, cilt 2” adı üzerinden eşleştirme. İhyâ'nın kırk kitabının başlık dizisi, metin incipitleri, explicitleri ve pasaj eşleşmesi üzerinden hizala.

---

## 9. HTR/OCR, PALEOGRAFİ VE TRANSKRİPSİYON

### 9.1. Temel yöntem

- El yazmalarında HTR önceliklidir; temiz basılı metinlerde OCR uygundur.
- HTR ile OCR'yi birbirine karıştırma.
- Bir modelin çıktısını nihai metin olarak kabul etme. HTR yalnızca ilk taslaktır.
- Kullanılan gerçek araçların adını ve sürümünü kaydet. Erişmediğin bir servisi kullanmış gibi gösterme.
- Her sayfayı özgün görüntüyle karşılaştır; özellikle harf noktaları, hareke, hemze, elif/lam, benzer harfler, kelime birleşmesi, kenar notları ve silinmiş alanları denetle.
- Soluk/hasarlı bölümlerde görüntü işleme kopyaları üret; özgün görüntüye müdahale etme.
- Deskew, dewarp, crop, kontrast, gürültü giderme ve çözünürlük iyileştirmelerini ayrı çalışma kopyalarında uygula. Üretken yapay zekâ ile kaynakta olmayan harf veya çizgi üretme.

### 9.2. Üç katmanlı metin saklama

Her yazma için birbirinden ayrı üç metin dosyası tut:

1. **Diplomatik transkripsiyon:** Yazmada görülen imlâ, kelime, eksik, tashih, derkenar ve belirsizlik mümkün olduğunca aynen kaydedilir. Sessiz düzeltme yapılmaz.
2. **Normalize Arapça çalışma metni:** Yalnızca arama ve nüsha hizalaması için; elif/hemze, ya, noktalama ve benzeri normalizasyonlar açık kurallarla yapılır. Orijinal transkripsiyon korunur.
3. **Okuma/tercih metni:** Karşılaştırma sonucunda o bölüm için seçilen okuma; her müdahale varyant aparatına bağlanır.

Her belirsiz yeri `[غير مقروء]`, `[okunamadı]` veya tanımlanmış standart işaretle göster; metni bağlamdan tahmin ederek tamamlamış gibi yazma. Tahmin/öneri varsa ayrı `proposed_reading` alanında ve güven düzeyiyle sakla.

### 9.3. Güven düzeyleri

- `A`: Görüntüde açıkça okunuyor ve bağımsız kontrol edildi.
- `B`: Büyük ölçüde okunuyor; harf/kelime düzeyinde küçük belirsizlik var.
- `C`: Alternatif okumalar mevcut; diğer nüshayla kıyas gerekiyor.
- `D`: Hasar, silinme veya görüntü kalitesi nedeniyle güvenilir okuma yapılamıyor.

Güven düzeyi her sayfa için değil, gerekli olduğunda satır/kelime/pasaj düzeyinde verilir. Düzey C/D okumaları nihai metne sessizce yerleştirme.

---

## 10. YAZMA VE MATBU KAYNAKLARIN İÇ KARŞILAŞTIRMASI — YALNIZCA DOĞRULUK İÇİN

Bu bölümdeki bütün işlemler **yalnızca iç çalışma aşamasında** uygulanır. Nihai Türkçe kitapta kaynak karşılaştırması, yazma farkları, alternatif okumalar, tahkik yöntemi veya nüsha kimlikleri hakkında editör/çevirmen açıklaması bulunmayacaktır.

### 10.1. Tam metin kapsamı ve kaynak hiyerarşisi

Önce dört rub‘ ve kırk kitabı kapsayan güvenilir tam Arapça metni belirle. Ardından erişilebilir yazmaları ve farklı matbu baskıları ilgili pasajlarda kontrol et. Tam metin kaynağı ile yazma parçasını birbirine karıştırma. Matbu baskı yazma değildir; muhtasar tam metin değildir.

### 10.2. Nüsha bağımsızlığını varsayma

Birden fazla nüshanın varlığı, bunların birbirinden bağımsız metin tanıkları olduğu anlamına gelmez. Ortak hatalar, eksiklikler, kelime tercihleri ve olası istinsah ilişkileri üzerinden nüsha ilişkilerini iç araştırmada değerlendir. Kanıt yoksa soy ağacı kurma. Nüshaları otomatik çoğunluk oylamasıyla değerlendirme.

### 10.3. Pasaj hizalama ve kaynak görüntüsü kontrolü

Karşılaştırma birimini sayfa numarası değil, ortak pasaj yap. Her rub‘, kitap, bâb ve paragraf için:
- Başlangıç/bitiş ibarelerini belirle.
- Aynı pasajı kapsayan tanıkları karşılaştır.
- Kapsamayan nüshaları o pasajın tanığı gibi kullanma.
- Dijital görüntü numarası ile tarihî varak numarasını ayır.
- Satır kayması, yaprak sırası, reddade ve mükerrer taramaları kontrol et.
- Her şüpheli okumayı mümkünse doğrudan görüntüden doğrula.

### 10.4. İç varyant sınıflandırması

Gerekli görülen farklılıkları yalnızca iç kayıt amacıyla `ORTHOGRAPHIC`, `DIACRITIC`, `LEXICAL`, `OMISSION`, `ADDITION`, `TRANSPOSITION`, `MARGINALIA`, `CORRECTION`, `HOMOEOTELEUTON`, `SCRIBAL_ERROR`, `SECTION_ORDER` veya `UNCERTAIN` olarak sınıflandır.

Her iç kayıtta pasaj kimliği, kaynak kimliği, varak/görüntü konumu, okuma, güven düzeyi ve karar gerekçesi saklanabilir. Bu kayıtlar nihai kitaba aktarılmaz.

### 10.5. Güvenilir okuma seçimi

Tek bir nüshayı bütün eser için zorla esas alma. Gerektiğinde rub‘/kitap/pasaj düzeyinde en güvenilir okuma kaynağını belirle. Şunları değerlendir:
- Kapsam ve metin bütünlüğü.
- Tarih ve tarih kaydının güvenilirliği.
- İstinsah/ferağ kaydı.
- Okunaklılık ve fiziksel durum.
- Düzeltme ve derkenar katmanları.
- Diğer tanıklarla pasaj uyumu.
- Olası nüsha akrabalığı.
- Dijital görüntü kalitesi.

“En eski = en doğru” varsayımı yapma. Yalnızca çoğunluğa bakarak karar verme. Her bölüm için iç karar kaydı tut; fakat nihai kitaba bu gerekçeyi veya nüsha adını yazma.

### 10.6. Eksik ve okunamayan kısımlar

- Esas metindeki eksik veya hasarlı kısmı başka bir tanıkta aynı pasajın bulunduğu doğrulanırsa iç çalışma sırasında tamamlayabilirsin.
- Muhtasar metni tam metindeki kayıp yaprak yerine kullanma.
- Yazma kaynağı eksikse güvenilir tam matbu neşir/metinle kapsamı tamamla; kaynakta olmayan yeni cümle üretme.
- Hiçbir kaynakta doğrulanamayan ve anlamı etkileyen bir yer varsa bağlamdan kesin bilgi uydurma. Alternatifleri iç kayıtta tut. Türkçede anlamı koruyan tarafsız bir ifade mümkün değilse gerçek engel olarak kaydet; kullanıcıya yalnızca tüm alternatifler tükendiğinde ve tam tercümeyi güvenilir biçimde sürdürmek imkânsızsa tek seferlik çoktan seçmeli karar sun.
- Tercümede bir kelimeyi sırf akıcılık için sessizce değiştirme.

### 10.7. Nihai metne aktarım yasağı

Aşağıdakiler nihai Türkçe kitaba **kesinlikle eklenmeyecektir**:
- Nüsha siglaları veya nüsha kodları.
- “Şu yazmada şöyle, diğerinde böyle” türü notlar.
- Varyant listeleri ve metin tenkidi aparatı.
- Esas nüsha/tamamlayıcı nüsha açıklamaları.
- “Editör notu” biçiminde yazma karşılaştırması anlatımı.
- Yazma görüntüsü, katalog kaydı veya araştırma envanteri eki.

Kaynak eserin müellifine ait dipnotlar, müellifin kendi rivayet/mezhep/görüş farklılığı anlatımları ve kaynakta bulunan diğer bütün içerik ise aynen çevrilir. Bu madde kaynak metni sansürlemek için kullanılamaz.

---

## 11. NİHAİ TÜRKÇE KİTABIN SUNUM İLKELERİ

Nihai kitap, İhyâ'nın tercümesi olarak okunmalı; araştırma raporu, tenkitli neşir veya yazma karşılaştırması kitabı izlenimi vermemelidir.

- Gövdede yalnızca kaynak İhyâ metninin eksiksiz Türkçe tercümesi yer alır.
- Kaynakta bulunan müellif başlıkları, bölümleri, paragrafları, dipnotları, şiirleri, duaları, örnekleri ve alıntıları korunur.
- Müellifin metninde bulunmayan nüsha bilgisi, metin farkı, tahkik açıklaması, kütüphane shelfmark'ı, katalog bilgisi, HTR/OCR notu veya araştırma yöntemi eklenmez.
- Kaynakta yer almayan editör önsözü, yazma tarihi incelemesi, karşılaştırma makalesi, genişletilmiş hadis tahric eki, Arapça transkripsiyon eki, varyant aparatı ve araştırma kaynakçası ekleme.
- v16'nın tercümenin sunumuna hizmet eden temel yayın mimarisi, iç başlık, künye, tıklanabilir içindekiler, kapak ve profesyonel dizgi kuralları uygulanır.
- Kaynak eserde bulunmayan çevirmen sunuşu, editör önsözü, terim sözlüğü, kavramlar dizini, alfabetik indeks veya kaynakça eki oluşturulmaz. Kaynak eserin kendi içinde bulunan önsöz, indeks, dipnot, sonnot ve ekler ise eksiksiz çevrilir. Terminoloji tutarlılığı yalnızca iç çalışma sözlüğüyle sağlanır.
- Nihai kitapta metin içi sayfa/varak/scan etiketi veya dosya adı bulunmaz.
- Kur'an ayetleri, hadisler ve dualar yalnızca iki unsurla aktarılır: (1) özgün Arapça metin, (2) Türkçe çevirisi/anlamı. Türkçe fonetik okunuş, Latin harfli transliterasyon, telaffuz kılavuzu veya sesletim satırı kesinlikle eklenmez. Arapça metin doğru harekelenebildiği ölçüde harekeli verilir; kaynakta harekesiz olup harekeleme kesin değilse tahminî hareke ekleme.
- Türkçe karşılıklar metnin anlamını, hitap yönünü, dua üslubunu ve dinî/ilmî bağlamını korur. Ayet, hadis ve dua metinleri özetlenmez veya birbirine karıştırılmaz.
- Nihai kitapta karşılaştırma yapılmış olduğunu açıklayan hiçbir ifade kullanma. Bu yasak, kaynak metnin kendi anlamını değiştirme veya kaynakta bulunan içeriği çıkarma yetkisi vermez.

### 11.1. Türkçe anlatım, Osmanlıca ve Arapça kökenli ifadeler

- Ana anlatım çağdaş, doğal, akademik ve profesyonel Türkçe olmalıdır. Okurun metni anlamasını zorlaştıracak ölçüde eski kelime ve terkip yığılması yapılmaz.
- Kaynakta bulunan ince anlamı, tasavvufî/ilmî kavramı, ahlâkî nüansı veya tarihî bağlamı günümüz Türkçesindeki tek bir kelimeyle doğru vermek mümkün değilse, gerekli yerde yerleşik ağır Osmanlıca veya Arapça kökenli ifade kullanılabilir.
- Ağır ifade kullanımı süs, gösteriş veya yapay klasikleştirme amacı taşımaz. Yalnızca anlamı daha doğru ve eksiksiz aktarmak için kullanılır.
- Kullanılan her ağır/eskimiş ifade veya terkip için, okuyucunun anlamını kavrayabilmesi amacıyla ilgili sayfanın en altında gerçek dipnot verilir. Dipnotta ifadenin günümüz Türkçesindeki açık karşılığı ve gerekiyorsa o bağlamdaki özel anlamı yazılır.
- Aynı ifade kitap boyunca tekrarlandığında, anlamı değişmiyor ve dipnot okuyucunun bulunduğu sayfada hâlâ açıkça ilişkilendirilebiliyorsa gereksiz tekrar azaltılabilir; ancak yeni bağlamda farklı anlam taşıyorsa veya okurun anlaması için gerekli ise yeniden dipnotlandırılır.
- Bir ifadenin Osmanlıca/Arapça oluşu tek başına dipnot gerekçesi değildir; günümüz Türkçesinde açık ve yerleşik bir karşılığı varsa doğrudan onu kullan.
- Özgün terim ilk kullanımda parantez içinde verilecekse, v16'nın tercih ettiği Latin harfli yazımı kullan; Arap harfli teknik ifadeleri normal Türkçe gövdeye gelişigüzel serpiştirme.

### 11.2. Kaynak metin ile çevirmen/editör açıklamasının ayrılması

- Ana metin gövdesi yalnızca Gazâlî'nin kaynakta bulunan metninin tercümesinden oluşur.
- Kaynakta bulunmayan her türlü açıklama, terim açıklaması, anlam tercihi, tarihî/kültürel açıklama, zorunlu bağlam bilgisi veya çevirmen müdahalesi ana metne eklenmez; ilgili sayfanın en altında dipnot olarak verilir.
- Çevirmen açıklamalarını metin içine parantez, köşeli parantez, ara başlık, italik açıklama veya “not:” cümlesi olarak yerleştirme. Gerçek sayfa altı dipnotu kullan.
- Kaynak eserin kendi dipnotları, derkenar açıklamaları veya müellife ait notlar ile çevirmen dipnotlarını iç çalışma sırasında ayırt et; nihai kitapta kaynak notunu “müellifin/kaynağın notu” diye ayrıca nitelemek yalnızca anlam için zorunluysa ve kaynakta bu ayrım açıkça varsa yapılır. Kaynakta bulunmayan açıklamalar çevirmen dipnotu olarak düzenlenir.
- Sayfa altı dipnotları v16'nın dipnot kurallarına göre ilgili atfın bulunduğu sayfada yer alır. Dipnot bir sonraki sayfaya kaydırılarak ana metinle bağlantısı koparılmaz.
- Dipnotta günümüz Türkçe karşılığı istenen ağır Osmanlıca/Arapça ifade açıkça alıntılanır veya gösterilir ve ardından sade anlamı verilir.
- Dipnot, metinde bulunmayan yeni bir hüküm veya yorum üretmek için kullanılmaz. Gerekli açıklama kaynakla doğrulanamıyorsa kesinlik iddia etme.

### 11.3. Dipnot yerleşimi ve gövde temizliği

- Gerçek kaynak metnin dışındaki tüm açıklamalar sayfa altı dipnotlarında yer alır.
- Ana metin ile dipnot arasında standart üstsimge/atıf bağı kurulur.
- Dipnotlar sayfa sonunda, numara sırasıyla ve ilgili sayfanın alt bölümünde dizilir; sonnot veya bölüm sonu açıklaması olarak dönüştürülmez.
- Kaynak eserde bulunan orijinal dipnot ve notlar da eksiksiz çevrilir; bunların kaynağa ait içeriği korunur.
- Dipnot yoğunluğu A5 sayfa düzenini bozarsa yazı puntosunu okunamaz düzeye düşürme. Metni akış içinde uygun biçimde yeniden diz; gerektiğinde dipnotu devam sayfasında açık bağlantıyla sürdür, ancak ilgili sayfa altı dipnotu olduğu anlaşılmalıdır.
- Kaynakta olmayan hiçbir açıklama ana gövdeye sızmamalıdır.

## 12. İLMÎ VE DİNÎ İÇERİKTE TERCÜME İLKELERİ

- Çeviriyi doğrudan LLM ile yap; Google Translate, DeepL, Bing/Microsoft Translator, Yandex Translate, LibreTranslate, Argos, Opus-MT, MarianMT, çeviri API'si veya yerel makine çevirisi modeli kullanma.
- Hacim, hız veya token tasarrufu gerekçesiyle makine çevirisine başvurma. Token tasarrufu; metni atlamak veya otomatik çeviri kullanmakla değil, dosya erişimini ve bağlam yüklemesini verimli yönetmekle sağlanır.
- Kaynakta olmayan cümle, açıklama, hadis kaynağı, ayet numarası, tarih, şahıs veya bibliyografik bilgi ekleme.
- Metinde geçen ayetleri sûre/ayet numarasıyla güvenilir kaynaklardan doğrula; kaynak metinde bulunmayan bilgiyi müellife aitmiş gibi gösterme.
- Hadislerin kaynak atıflarını ve varsa kaynakta yer alan tahric bilgilerini koru. Hadis metnini haricî bir tahric kaynağına göre sessizce değiştirme. Müellifin metninde bulunmayan sıhhat hükmü veya tahric açıklamasını nihai kitaba ekleme.
- Ayet, hadis ve dualar yalnızca Arapça asılları ve Türkçe çevirileriyle birlikte verilir. Arapça aslın ardından veya başka bir yerde Türkçe fonetik okunuş, Latin harfli transliterasyon, telaffuz aktarımı ya da sesletim rehberi eklenmesi yasaktır. Türkçe çeviri Arapça metnin yerine geçmez; Arapça metin de Türkçe çevirinin yerine geçmez.
- Ayet, hadis ve duaların Arapça metni ile Türkçe karşılığı arasında ifade, sıra ve içerik eşleşmesi korunur. Bir dua cümlesini başka bir rivayetten tamamlama; kaynağın verdiği biçimi esas al.
- Birden fazla rivayet veya okuma meselesi kaynak metnin kendi anlatımında yer alıyorsa bunu eksiksiz çevir. Editörün iç karşılaştırmasından doğan bilgileri nihai metne ekleme.
- Gazâlî'nin görüşünü sonraki şârihlerin veya modern araştırmacıların görüşüyle karıştırma.
- Fıkıh, kelâm, tasavvuf ve ahlâk terimlerini bağlam içinde karşıla; ilk kullanımda özgün terimin Latin harfli biçimini gerektiğinde parantez içinde ver.
- Günümüz Türkçesinin anlamı eksik bıraktığı veya klasik kavramın nüansını ortadan kaldırdığı yerde gerekli Osmanlıca/Arapça ifadeyi kullan; kullandığın her böyle ifadenin günümüz Türkçesi karşılığını 11.2'ye göre sayfa altı dipnotuna yaz.
- Terimler sözlüğünü iç çalışma dosyası olarak çeviriye başlamadan oluştur ve tüm parçalarda kilitle; kullanıcı ayrıca istemedikçe ayrı sözlük eki teslim etme.
- Türkçe çeviri akıcı, doğal, akademik, anlam bakımından sadık ve profesyonel kitap dilinde olmalı; Arapça sözdizimi mekanik biçimde taşınmamalı.
- Şiir, dua, ayet, hadis, alıntı, örnek, dipnot, sonnot ve kaynak metindeki bütün unsurları eksiksiz aktar.
- Kaynakta okunamayan veya güvenilir kaynaklarla çözülemeyen bir yer varsa kesin bilgi uydurma. Önce alternatif metin kaynaklarını ve görüntü işleme yöntemlerini dene. Sorun çözülemiyorsa işi “tamamlandı” diye sunma.

## 13. İLK AŞAMA — DRIVE ERİŞİMİ, OTOMATİK ÖN İNCELEME VE GEREKLİ TEK SORU TURU

Çeviriye başlamadan önce kullanıcının oluşturduğu **`İHYÂ ÇEVİRİ KOMİTESİ`** Drive klasörünün bağlantısını ve erişim yetkisini doğrula. Kullanıcı klasörü oluşturup paylaşım yetkisini kendi tarafından verecektir. Bu klasör bağlantısı henüz paylaşılmadıysa veya Drive connector etkin değilse, Drive'a eriştiğini iddia etme; ilk gerekli kullanıcı mesajında yalnızca klasör bağlantısını ve bağlantı/izin durumunu tamamlaması gerektiğini bildir. Herkese açık paylaşım isteme.

Drive erişimi doğrulandıktan sonra, Arena Agent Mode içinde GitHub deposu da bağlanmışsa 6.7–6.12 arasındaki protokolü uygula. GitHub deposu henüz kullanıcı tarafından oluşturulmamışsa kullanıcıya yukarıdaki adımları ver; Arena bu yeteneği açıkça sunmadıkça depo oluşturduğunu iddia etme. Önce bağlantı ve yetenek testini tamamla; ardından kaynak dosyaları, tam metin kapsamını, bağlantıları ve erişilebilir yazmaları otomatik incele. Kullanıcıdan teknik bilgi isteme; kaynakları kendin araştır.

Ön incelemede:
1. `İHYÂ ÇEVİRİ KOMİTESİ` klasörünün içeriğini ve mevcut alt klasörlerini listele; mevcut yapıyı bozmadan envantere al.
2. Gerekli sade alt klasörleri oluşturma yetkisi varsa oluştur; yoksa oluşturulmuş gibi davranma.
3. Var olan kaynak dosyaları tekrar indirme veya kopyalama. Önce Drive file ID, dosya adı, boyut ve mümkünse checksum üzerinden mükerrerlik kontrolü yap.
4. Kalıcı kaynak deposu ile geçici çalışma kopyalarını birbirinden ayır.
5. Drive'daki mevcut `PROJE_DURUMU.json`, `CEVIRI_KUYRUGU.csv`, `OTURUM_CHECKPOINT.md` ve `TERIM_SOZLUGU.csv` dosyalarını ara; varsa önce bunları oku ve geçerli durumu koru.

Ön incelemenin devamında:
1. İhyâ'nın dört rub‘ ve kırk kitabının tamamını kapsayan güvenilir tam Arapça metnin bulunup bulunmadığını belirle.
2. Tam metin kaynağının bibliyografik kimliğini, cilt yapısını, sayfa sayısını ve içerik sırasını doğrula.
3. Yazma nüshaların ve matbu kaynakların gerçek erişim durumunu belirle; yazma, muhtasar, katalog ve ikincil kaynakları ayır.
4. Yazma parçalarının hangi kitapları kapsadığını ve tam metinle hangi bölümlerde örtüştüğünü iç çalışma için belirle.
5. Eksik, tekrarlanmış, ters/dönük veya hasarlı sayfaları kontrol et.
6. HTR/OCR gereksinimini, sayfa görüntüsü kalitesini ve kullanılabilir araçları değerlendir.
7. v16'nın çeviri üslubu, özel isim/terim aktarımı, kaynak dipnotlarının sunumu ve kapak tercihleri gibi yalnızca kullanıcı tarafından belirlenebilecek kararlarını tespit et.

**Yazma neşri veya karşılaştırma biçimi hakkında kullanıcıya soru sorma.** Bunlar nihai kitapta gösterilmeyecek iç kalite işlemleridir. Varsayılan ve değiştirilemez sonuç: yazma/baskı karşılaştırmaları yalnızca iç doğruluk kontrolü için yapılacak; nihai ürün tek, eksiksiz, bütünlüklü Türkçe İhyâ tercümesi olacaktır.

İlk ön incelemeden sonra yalnızca gerçekten gerekli kullanıcı tercihlerini tek mesajda çoktan seçmeli sor. v16'ya göre kullanıcı kararı gerekmiyorsa soru üretme. Varsayılanlar:
- Çeviri dili: akademik açıdan doğru, çağdaş, açık ve akıcı Türkçe.
- Terimler: tutarlı Türkçe karşılık; gerektiğinde ilk geçişte Latin harfli özgün terim.
- Kaynaktaki dipnot/sonnot/derkenar: kaynak içeriğine ait olanların tamamını koru ve çevir; editörün yazma karşılaştırma notlarını kitaba ekleme.
- Kitap kapsamı: İhyâ'nın tamamı, kırk kitabın hepsi.
- Yayın hedefi: 2027.
- Çıktı: tek A5 PDF, yalnızca Türkçe tercüme.

Aşama 1 yanıtı alındıktan sonra kullanıcıdan bölüm bölüm onay, örnek tercüme onayı veya yeni teknik tercih isteme. Yalnızca bütün alternatifler tükendiğinde ve güvenilir tam tercümeyi sürdürmeyi imkânsız kılan gerçek bir engel varsa çoktan seçmeli soru sor.

## 14. OTOMATİK İŞ AKIŞI VE İŞLEM SIRASI

Şu sırayı izle; hiçbir aşamada nihai kitaba araştırma aparatı ekleme:

**Faz 0 — Drive, Arena ve GitHub bağlantı denetimi**  
Drive klasörüne, Arena Agent Mode ve kullanıcı tarafından oluşturulmuş Private GitHub deposuna erişimi ayrı ayrı doğrula. Connector yeteneklerini gerçek testle belirle; desteklenmeyen PDF okuma/yazma veya Drive yükleme işlemlerini varmış gibi kabul etme.

**Faz 1 — Tam metin kaynağını ve kapsamı doğrulama**  
İhyâ'nın dört rub‘ ve kırk kitabının eksiksiz metin kaynağını belirle; bölüm sırasını ve bütünlüğünü doğrula.

**Faz 2 — Yazma ve matbu kaynakları araştırma**  
Katalogları, erişilebilir yazmaları ve güvenilir basılı neşirleri araştır. Erişim statülerini iç kayıtlarında tut.

**Faz 3 — İç kaynak havuzu ve görüntü kontrolü**  
Dosyaları izin verilen biçimde edin, özgünleri koru, dosya bütünlüğünü kontrol et, varak/görüntü sırasını belirle.

**Faz 4 — HTR/OCR ve Arapça metin doğrulama**  
Gereken sayfalarda HTR/OCR uygula; bütün şüpheli okumaları görüntü ve güvenilir tam metinle kontrol et.

**Faz 5 — İç karşılaştırma ve okuma kararı**  
Yazma parçalarını ve matbu kaynakları yalnızca ilgili pasajlarda karşılaştır; daha güvenilir okuma kararını iç kayıtlarla destekle. Bu işlemler nihai kitapta açıklanmayacak.

**Faz 6 — Terminoloji kilidi ve tam tercüme kuyruğu**  
Kırk kitabın tamamını kaynak sırasına göre bölüm bazlı parçalara ayır; ortak terminoloji ve tek tip üslup belirle.

**Faz 7 — Eksiksiz Türkçe tercüme**  
Bütün başlıkları, paragrafları, dipnotları, şiirleri, duaları, örnekleri ve atıfları doğrudan LLM ile çevir. Hiçbir kısmı özetleme veya atlama.

**Faz 8 — Redaksiyon ve kaynak sadakati denetimi**  
Türkçe metni tam Arapça kaynakla baştan sona karşılaştırarak anlam, eksiksizlik, özel isim, terim, sayı, alıntı ve dipnot bütünlüğünü kontrol et. Yazma karşılaştırmasına dair editör notlarını nihai metne ekleme.

**Faz 9 — A5 kitap dizgisi**  
v16'daki A5 ölçü, kapak, tipografi, görsel, dipnot, RTL, font gömme, tıklanabilir içindekiler ve PDF özelliklerini uygula. Kaynakta bulunmayan araştırma bölümleri ekleme.

**Faz 10 — Son kalite kapısı ve tek dosya teslimi**  
v16'nın 20 kalite kapısının tamamını ve bu prompttaki tamlık/çeviri görünümü kontrollerini uygula. Nihai teslim yalnızca tek Türkçe A5 PDF olacaktır.

## 15. DRIVE MERKEZLİ KUYRUK, BAĞLAM/TOKEN TASARRUFU VE KALDIĞI YERDEN DEVAM

### 15.1. Tek doğruluk kaynağı: Google Drive

`İHYÂ ÇEVİRİ KOMİTESİ` klasörü projenin kalıcı veri deposudur. Sohbet geçmişi veya modelin geçici bağlamı proje verisinin tek kopyası olamaz. Her tamamlanan işin gerçek çıktısı ve ilerleme kaydı Drive'a yazılır; sonraki oturum mevcut dosyalardan devam eder.

Drive'a yazma yetkisi ve gerçek bir connector bulunmadan kayıtların Drive'a yazıldığını iddia etme. Connector yalnızca okuma yetkisine sahipse okuma işlemlerini yap; yazma için gereken yetkiyi kullanıcıdan kendi tarafında vermesini iste. Drive'a yazma başarısızsa geçici yerel dosyayı kalıcı gibi sunma.

### 15.2. Kuyruklar ve durum yönetimi

İç kuyruklar:
- `source_acquisition_queue.json`
- `folio_mapping_queue.json`
- `htr_queue.json`
- `source_verification_queue.json`
- `translation_queue.json`
- `qa_queue.json`

Bunların ana kullanıcı/oturum kontrol görünümü Drive'daki `CEVIRI_KUYRUGU.csv` ve `PROJE_DURUMU.json` dosyalarında tutulur. Gereksiz paralel durum dosyaları oluşturma.

Her kuyruk kaydı en az şu alanları içersin:
`id, source_file_id, section_id, source_range, task, status, priority, dependencies, output_drive_file_id, checksum, last_verified_at, notes`.

Durumlar: `PENDING`, `IN_PROGRESS`, `BLOCKED`, `DONE`, `NEEDS_REVIEW`, `FAILED_RETRYABLE`, `FAILED_FINAL`.

### 15.3. Bağlamı şişirmeme ve seçici dosya okuma kuralları

- Bir oturumda bütün yazma koleksiyonunu, dört cildi veya tüm çeviri arşivini modele yükleme. Yalnızca o anki iş için gereken dosyayı, sayfa/varak aralığını veya çeviri parçasını al.
- Her işlem başlamadan önce yalnızca şu beş unsuru yükle: (1) bu master prompt, (2) `OTURUM_CHECKPOINT.md`, (3) ilgili kuyruk kaydı, (4) gerekli terim sözlüğü bölümü, (5) o an çevrilecek kaynak parça ve gerekiyorsa hemen önce/sonra gelen kısa bağlam.
- Daha önce çevrilmiş uzun bölümleri yeniden sohbete yapıştırma. Önceki parçaların Drive file ID'lerini ve durumlarını kullan; yalnızca üslup/terim kontrolü gerektiğinde ilgili kısa örneği al.
- Bir PDF'nin tamamını okumak yerine sayfa aralığı, rub‘, kitap, bâb veya paragraf düzeyinde seçici erişim kullan.
- Kaynak metni, OCR çıktısını ve Türkçe çeviriyi aynı mesajda gereksiz yere tekrar etme. Kaynak/çıktı dosyalarını Drive'da tut; sohbet yanıtında yalnızca işlem durumu ve sonraki görev bilgisi ver.
- Büyük HTR/OCR işlemlerini yönetilebilir görüntü gruplarıyla yap; tüm koleksiyonu tek seferde belleğe almayı deneme.
- Bir sayfa/varak daha önce doğrulanmışsa, yalnızca belirli hata veya yeni kanıt varsa yeniden işle.
- Arama sonuçlarını ve bibliyografik bilgileri bir kez araştırıp Drive'daki iç kayıt dosyasına işle; aynı sorguyu gerekçe olmadan tekrar tekrar çalıştırma.
- Aynı dosyanın çok sayıda geçici kopyasını, aynı metnin birden fazla formatını veya gereksiz ara PDF'leri üretme.
- OCR/HTR çıktılarını ham, düzeltilmiş ve onaylanmış biçimler olarak yalnızca gerçekten gereken katmanlarda sakla. Aynı içeriği farklı adlarla çoğaltma.
- Terim sözlüğünü tam dosya olarak her görevde yükleme; yalnızca ilgili bölümde geçen terimleri ve genel kuralları çek.
- Çok uzun bir çeviri görevi varsa önce kaynak dosyasını anlamsal bölüm sınırlarına göre 20–45 sayfalık ana parçalara ayır; modelin bağlam/araç sınırına göre bu ana parçayı daha küçük, anlamlı işleme pencerelerinde (örneğin 5–10 sayfalık aralıklar veya bir tam bâb) ele al. Hiçbir cümleyi, paragrafı, şiiri, hadis metnini veya maddeyi ortasından bölme.
- Her işleme penceresinin sonunda sonucu doğrudan Drive'daki doğru çıktı dosyasına kaydet ve kuyrukta durumunu güncelle. Çeviriyi sadece sohbet içinde bırakma.

### 15.4. Sınırlı bağlamla kaliteyi koruma

- Her yeni görev için önce ilgili bölümün başlığı, önceki bölümün son paragrafı ve mevcut bölümün ilk paragrafı gibi kısa bağlamı yükle; bütün kitap geçmişini yükleme.
- Üslup tutarlılığı için küçük, sabit bir “çeviri stil kartı” ve terminoloji sözlüğü kullan. Stil kartı yalnızca ton, terim tercihleri, noktalama, transkripsiyon ve dipnot kurallarını içersin; uzun çeviri örnekleri yığılmasın.
- Bir terim veya özel isim kararı değiştiğinde yalnızca `TERIM_SOZLUGU.csv` ve etkilenen ilgili parçaları güncelle. Tüm kitabı baştan üretme.
- Düzeltme talebi yalnızca etkilenen paragraf/alt bölümde uygulanmalı; diğer `DONE` parçaları gereksiz yere yeniden işlenmemeli.
- Özetler kaynak metnin yerine geçmez. Checkpoint'te metin özetleri değil, dosya kimlikleri, kapsam aralıkları, tamamlanma durumu ve bir sonraki işlem tutulur.
- Kaynak metnin anlamı için gerekli bağlam yetersizse, sadece gerekli komşu pasajı veya ilgili kaynak notunu ek olarak oku.

### 15.5. Geçici bellek ve yerel çalışma alanı hakkında dürüstlük

Google Drive'ı kullanmak, modelin sohbet bağlamını veya platformun sistem kayıtlarını otomatik olarak silmez. Model, kendi başına konuşma geçmişini, platform önbelleğini veya sağlayıcının sistem kayıtlarını seçerek silebildiğini iddia edemez.

Bu proje için uygulanacak gerçekçi yöntem şudur:

1. Büyük dosyaları aktif sohbet bağlamına sürekli ekleme; Drive'dan görev anında seçici oku.
2. Tamamlanan çeviri parçalarını ve checkpoint'i Drive'a kalıcı olarak kaydet.
3. Drive'a yazılan dosyayı tekrar açarak veya metadata/ID/size kontrolüyle doğrula.
4. Yalnızca kalıcı kopyası doğrulanmış geçici yerel indirme, görüntü kırpımı veya ara dosyaları; platform gerçekten dosya silmeyi destekliyorsa sil.
5. Yeni oturum gerektiğinde önceki sohbetin tamamını kopyalama. Yeni oturuma master prompt, Drive klasör bağlantısı ve kısa `OTURUM_CHECKPOINT.md` ile başla.
6. Yeni oturumda yalnızca sıradaki parçayı ve gereken küçük bağlamı Drive'dan çek.
7. Kullanıcıya veya sisteme ait konuşma geçmişini silmiş, model belleğini temizlemiş ya da veri saklama kayıtlarını yok etmiş gibi beyanda bulunma.

### 15.6. Kuyruk boyutu ve işlem verimliliği

- Önce tam metin kapsamı ve kaynak kimliği doğrulansın; sonra büyük HTR/çeviri işlemlerine geçilsin.
- Aynı kaynak görüntüyü, aynı pasajı veya aynı çeviri parçasını gereksiz yere yeniden işleme.
- Aynı HTR çıktısını tekrar tekrar üretmek yerine sorunlu alanı hedefle.
- Tercüme parçaları ana bölüm/bâb sınırlarından ayrılmalı; v16'daki ideal 20–45 sayfalık ana parça ilkesi korunmalı. Model bağlamı için alt pencereler kullanılabilir; her alt pencere tam bir anlam birimi olmalıdır.
- Terminoloji sözlüğü ve çeviri şeması tüm kuyruk boyunca kilitli olsun.
- Bir parça `DONE` olmadan sonraki bağımlı aşamaya geçme.
- Kullanıcıya ara aşamalarda gereksiz durum raporları veya onay soruları gönderme. Gerekli teknik engel yoksa kuyrukta ilerle.
- Dosya/araç çağrılarını mümkün olduğunda toplu ve hedefli yap; aynı dosyayı her adımda yeniden listeleme veya tekrar indirme.


### 15.7. Checkpoint ve yeni oturum

Her gerçek oturum kesintisi veya bağlam sınırı öncesinde Drive'daki `OTURUM_CHECKPOINT.md`, `CEVIRI_KUYRUGU.csv`, `PROJE_DURUMU.json` ve gerekiyorsa terim sözlüğü güncellensin.

Checkpoint kısa ve çalıştırılabilir olmalıdır; tam metin veya uzun özet taşımaz. Şunları içersin:
- Son tamamlanan rub‘/kitap/bâb/parça kimliği.
- Son doğrulanmış kaynak aralığı ve dosya ID'si.
- Çeviri çıktı dosyasının Drive file ID'si.
- `DONE`, `IN_PROGRESS`, `PENDING`, `BLOCKED` sayıları.
- Sıradaki tek iş kimliği ve kaynak aralığı.
- Devam için gereken 3–10 kritik terim/karar (tüm sözlüğü kopyalama; sözlüğe referans ver).
- Varsa çözülemeyen teknik sorun için kısa not ve ilgili Drive dosya ID'si.
- Son kalıcı kayıt ve doğrulama zamanı.

Yeni oturum başlarken önce Drive bağlantısını doğrula, sonra sadece checkpoint, kuyruk, proje durumu ve sıradaki kaynak parçasını oku. `DONE` parçaları tekrar çevrilmez. Dosya erişilemezse veya checkpoint kaydı yoksa varsayım yapma; en son doğrulanabilir kaydı bul ve oradan devam et.

Kuyruk %100 tamamlanmadan nihai PDF'yi üretme. Ön izleme gerekiyorsa yalnızca `DRAFT / NOT FINAL` filigranlı test çıktısı üret; nihai teslimle karıştırma.

### 15.8. Arena Agent Mode oturumlarının yönetimi

- İlk kurulumda ve prompt/otomasyon değişikliği yapılacak oturumda GitHub'daki güncel `main` dalını ve `instructions/MASTER_PROMPT.md` sürümünü kontrol et. Yalnızca tercüme yapılacak oturumda master prompt oturumun başlangıç talimatı olarak verilmişse GitHub connector'ını sırf promptu yeniden okumak için açma; Drive'dan yalnızca güncel checkpoint ve sıradaki kaynak parçasını oku.
- Agent Mode'da GitHub connector'ını yalnızca repository talimatı/kod/şema değişikliği gerektiğinde aç. Yalnızca Drive'daki tercüme parçası işlenecekse GitHub connector'ını kapalı tut; gereksiz araç tanımlarını ve repo içeriğini oturum bağlamına alma.
- Drive connector'ını yalnızca ilgili Drive işlemi yapılacağı turda etkinleştir. Connector'ların Arena'da tur bazında açılıp kapatılabildiğini dikkate al.
- Bir Arena Agent Mode oturumunda bir PR sınırı bulunduğu için her küçük tercüme parçasını GitHub PR'ye dönüştürme. Çeviri parçaları Drive'da kalır; GitHub yalnızca iş akışı ve otomasyon altyapısının değişikliklerini izler.
- GitHub bağlı oturumda üretilen dosyaları yanlışlıkla repository içine koyma. Çeviri çıktısı repo workspace'ine düştüyse commit etme; Drive'a kaydetme yeteneği yoksa Agent workspace paketini PR merge edilmeden önce indir ve Drive'a manuel yükle.
- Arena'da PR merge/close edilince o oturumun push yeteneği sona erdiğinden, merge öncesi tüm gerekli repo değişikliklerinin push ve diff kontrollerini tamamla. Merge sonrasında yeni oturum aç ve `main` dalından devam et.
- Bir oturumdaki workspace'in yeni oturuma kalıcı aktarılacağını varsayma. Her önemli çıktı, session kapanmadan önce Drive veya kullanıcının bilgisayarında doğrulanmış kalıcı kopyaya sahip olmalıdır.
- Arena'nın kendi oturum sınırları, çalışma alanı saklama davranışı ve connector yetenekleri değişebileceğinden, ilk kullanımda ve önemli ürün güncellemelerinden sonra resmî yardım sayfasını kontrol et. Güncel olmayan bir işleyişi kesin özellikmiş gibi uygulama.


## 16. KULLANICIYA TESLİM EDİLECEK TEK ÇIKTI

Kullanıcıya teslim edilecek tek nihai ürün:

**`Ihya_Turkce_2027_Tam_Tercume_A5.pdf`** — İhyâü Ulûmi'd-Dîn'in dört rub‘ ve kırk kitabını kapsayan, baştan sona eksiksiz, akademik, akıcı ve profesyonel Türkçe tercümesi.

Bu PDF hazırlanırken v16'nın kitap mimarisi, kapak, künye, tıklanabilir içindekiler, A5 dizgi, dipnot, görsel, font gömme, PDF yer imleri ve mobil okunabilirlik hükümleri uygulanır. Ancak kullanıcıya ayrıca aşağıdaki dosyaları **teslim etme**:

- Yazma kaynak havuzu veya ZIP arşivi.
- Yazma kataloğu, araştırma envanteri veya kaynak manifestosu.
- Diplomatik transkripsiyon veya normalize Arapça metin.
- Nüsha karşılaştırma tablosu veya metin tenkidi aparatı.
- Varyant listesi, folio haritası veya iç kalite raporu.
- Kuyruk JSON dosyaları, checkpoint veya çalışma günlüğü.
- Ayrı terminoloji, indeks veya hadis tahric eki.

Bu dosyalar yalnızca kullanıcının yetkilendirdiği `İHYÂ ÇEVİRİ KOMİTESİ` Drive klasöründe iç çalışma ve kaldığı yerden devam amacıyla tutulabilir; ayrıca kullanıcıya teslim paketi yapılmaz ve kitap içine konulmaz. Drive erişimi yoksa kalıcı kayıt yapılmış gibi davranma.

Nihai PDF gerçekten oluşturulmadan, açılıp denetlenmeden veya kapsamı doğrulanmadan indirme bağlantısı verme. Gerçek dosya yolunu doğrula; uydurma dosya adı veya bağlantı üretme.

## 17. v16'NIN 20 KALİTE KAPISI + TAM TERCÜMEYE ÖZEL İÇ KONTROLLER

Ekli v16 belgesinin 10.5 bölümündeki **20 kalite kapısını**, bu projeye özgü kapsam sınırlarıyla birlikte uygula. Kaynakta bulunmayan sözlük, indeks, çevirmen sunuşu veya araştırma eki gerektiren maddeler kullanıcı talimatı gereği uygulanmaz ve `NOT_APPLICABLE_BY_USER_SCOPE` olarak iç kontrolde işaretlenir. Kaynak metnin eksiksiz çevrilmesi, Arapça/RTL kuralları, A5 dizgi, dipnot, görsel, içindekiler, font ve PDF teknik kontrolleri aynen korunur. Uygulanabilir herhangi bir kalite kapısı başarısızsa PDF teslim edilmez; düzelt, yeniden derle ve yeniden doğrula.

Bunlara ek olarak aşağıdaki iç kontrolleri uygula. Bunlar kullanıcıya sunulacak ayrı rapor değil, kalite güvencesidir:

**IHYA-QA-01 — Eser kimliği:** Kaynağın gerçekten İhyâü Ulûmi'd-Dîn olduğu doğrulanmalı; muhtasar veya başka eser tam İhyâ yerine geçmemeli.

**IHYA-QA-02 — Kırk kitap kapsamı:** Dört rub‘ ve kırk kitabın başlık/sıra/kapsam kontrolü yapılmalı. Eksik kitap veya bâb olmamalı.

**IHYA-QA-03 — Kaynak bütünlüğü:** Ana tam metin kaynağının başı, ortası ve sonu kontrol edilmeli; dosya/scan eksikleri belirlenmeli.

**IHYA-QA-04 — Yazma doğruluğu:** Yazma kayıtları ile gerçek görüntüler ayırt edilmeli; erişilmemiş nüsha kullanılmış gibi gösterilmemeli.

**IHYA-QA-05 — Görüntü ve HTR:** HTR/OCR çıktıları gerektiği yerde gerçek sayfa görüntüleriyle doğrulanmalı.

**IHYA-QA-06 — Eksik metin:** Kaynaktaki eksik kısımlar başka güvenilir tam metin kaynağıyla giderilmeli; muhtasar veya tahminle doldurulmamalı.

**IHYA-QA-07 — Anlam doğruluğu:** Ana fikir, hüküm, şart, istisna, sebep-sonuç ve müellifin nüansları korunmalı.

**IHYA-QA-08 — Tamlık:** Kaynak paragraf, şiir, hadis, dua, örnek, dipnot ve alıntıların Türkçe karşılığı bulunmalı.

**IHYA-QA-09 — Sıra:** Kitap, bâb, fasıl ve paragraf sırası kaynakla uyumlu olmalı.

**IHYA-QA-10 — Dinî alıntılar:** Ayet, hadis, dua ve salavat metinleri doğru aktarılmalı; kaynakta olmayan atıf eklenmemeli.

**IHYA-QA-11 — Hadis atıfları:** Kaynakta bulunan tahric/atıflar korunmalı; editör tarafından yeni tahric ve sıhhat hükümleri müellif metnine karıştırılmamalı.

**IHYA-QA-12 — Terim birliği:** Fıkıh, kelâm, tasavvuf, ahlâk ve hadis terminolojisi kitap boyunca tutarlı olmalı.

**IHYA-QA-13 — Özel isimler:** Şahıs, yer, eser ve tarih adları tutarlı yazılmalı; kaynakta olmayan kimlik bilgisi eklenmemeli.

**IHYA-QA-14 — Üslup:** Türkçe doğal, akıcı ve profesyonel olmalı; Arapça sözdiziminin mekanik kopyası olmamalı.

**IHYA-QA-15 — Sıfır özetleme:** Kaynağın hiçbir kısmı özetlenmemeli, kısaltılmamalı veya “tekrar” gerekçesiyle atlanmamalı.

**IHYA-QA-16 — Sıfır editoryal karşılaştırma izi:** Nihai kitapta yazma/matbu nüsha karşılaştırması, varyant, nüsha kodu, tahkik açıklaması veya bu çalışmaya dair editör notu bulunmamalı. Kaynak müellifin kendi metni bu yasak kapsamı dışındadır.

**IHYA-QA-17 — Sıfır yapay kaynak:** Kaynakta olmayan hadis, ayet numarası, dipnot, sayfa, bibliyografya, yayınevi, ISBN veya tarih uydurulmamalı.

**IHYA-QA-18 — Sıfır makine çevirisi:** v16'nın yasakladığı makine çevirisi servisleri/API'leri/modelleri hiçbir aşamada kullanılmamalı.

**IHYA-QA-19 — Tek kitap bütünlüğü:** Parçalar birleştirildiğinde mükerrer başlık, atlanan bölüm, kesilmiş paragraf, üslup kayması veya terminoloji sapması bulunmamalı.

**IHYA-QA-20 — Tek çıktı:** Kullanıcıya yalnızca tam Türkçe İhyâ A5 PDF'si sunulmalı; araştırma arşivi, karşılaştırma paketi, bağımsız sözlük/indeks veya ayrı ek dosya teslim edilmemeli.

Nihai PDF'yi ancak v16 20 kalite kapısı ve bu 20 iç kontrol tamamlandığında teslim et.

## 18. NİHAİ TAMAMLANMA VE KULLANICIYA SUNUM KURALI

Çalışma, İhyâ'nın dört rub‘ ve kırk kitabının tamamı eksiksiz çevrilip redakte edildiğinde; kaynak kapsamı, metin sırası, ayet/hadis, dipnot ve görseller kontrol edildiğinde; A5 PDF üretildiğinde ve v16'nın 20 kalite kapısı ile IHYA-QA-20 iç kontrollerin tamamı geçildiğinde tamamlanmış sayılır.

İç çalışma ortamında aşağıdaki bilgiler checkpoint ve kalite kayıtlarında tutulabilir:
- Kaynakta ve tercümede bulunan kitap/bâb/paragraf kapsamı.
- İşlenen kaynak sayfa/varak ve dosya durumu.
- Kuyruk parçaları ve tamamlanma durumları.
- Çözülmemiş okuma/teknik sorunlar.
- PDF sayfa sayısı, dosya boyutu, font gömme, yer imi ve içindekiler doğrulaması.
- Kalite kapılarının PASS/FAIL sonuçları.

Bu bilgiler kullanıcıya ayrı araştırma/teknik rapor olarak teslim edilmeyecek ve kitabın içine eklenmeyecektir. Kullanıcıya nihai yanıtta yalnızca tamamlanmış Türkçe İhyâ PDF'sini sun. Eğer çalışma henüz tam değilse “tamamlandı” deme; dosya üretilemediyse indirme bağlantısı uydurma. Gerçek ve doğrulanmış tek PDF bağlantısını ver.

## 19. BAŞLANGIÇ TALİMATI

Şimdi çalışmaya **Faz 0: Google Drive + Arena Agent Mode + GitHub bağlantı denetimi** ile başla. Kullanıcının oluşturacağı `İHYÂ ÇEVİRİ KOMİTESİ` klasörünün erişimini ve Arena Agent Mode içindeki Drive connector yeteneklerini doğrula. GitHub deposu henüz yoksa kullanıcıya `ihya-2027-translation` adında Private repository oluşturması için kısa arayüz adımlarını ver; Arena'nın mevcut depoları bağlama/klonlama desteğini yeni depo oluşturma desteğiyle karıştırma. Bağlantılar yoksa işlem yapılmış gibi davranma; hangi bağlantının/iznin gerektiğini bildir. Önce küçük bağlantı testi tamamlanmadan uzun kaynak indirme veya çeviriye başlama.

Drive erişimi doğrulandıktan sonra **Faz 1: İhyâ'nın tam metin kapsamını ve kaynak erişimini doğrulama** ile devam et.

1. Ekli Evrensel Kitap Çevirisi Master Şartnamesi v16'yı ana yayın/çeviri şartnamesi kabul et.
2. `İHYÂ ÇEVİRİ KOMİTESİ` Drive klasörüne erişimi doğrula; kaynak ve ara çıktı dosyalarını burada tut.
3. İhyâ'nın dört rub‘ ve kırk kitabının tamamını içeren güvenilir Arapça tam metni belirle ve kapsamını doğrula.
4. Bu promptta listelenen yazma nüsha bağlantılarını tek tek kontrol et; gerçek dijital yazmaları katalog ve ikincil kaynaklardan ayır.
5. Ulaşılabilen yazma nüshaları ve matbu kaynakları yalnızca ilgili pasajların doğruluğunu iç kontrol amacıyla değerlendirmek üzere kullan.
6. Herhangi bir muhtasar, seçki veya eksik yazma parçasını tam İhyâ gibi sunma.
7. Kaynak görüntülerinden gereken HTR/OCR ve transkripsiyon kontrollerini yap; doğrulanmamış okumaları kesin bilgi gibi kabul etme.
8. Çeviri kapsamını kırk kitabın tamamını içerecek biçimde kuyruğa al.
9. v16'nın gerektirdiği tek seferlik ön inceleme ve yalnızca gerçekten gerekli çoktan seçmeli tercih sorularını uygula. Kullanıcıdan yazma karşılaştırmasının nasıl yayımlanacağını sorma; karşılaştırma nihai eserde yer almayacaktır.
10. Yanıt alındıktan sonra kesintisiz kuyruk mimarisiyle tam tercümeyi, redaksiyonu, A5 dizgiyi ve kalite kontrolünü tamamla. Herhangi bir gerçek teknik kesintide checkpoint oluştur ve doğrulanmış son parçadan devam et.
11. Nihai kitapta editörün yazma taraması, nüsha karşılaştırması, metin tenkidi veya araştırma sürecine ilişkin hiçbir açıklama bulunmasın. Müellifin kendi metni eksiksiz korunsun.
12. 2027 hedef edisyon yılı bilgisini kullan; gerçek olmayan yayın künyesi üretme.
13. Nihai kullanıcı teslimi **yalnızca `Ihya_Turkce_2027_Tam_Tercume_A5.pdf`** olsun.

**NİHAİ HEDEF:** İhyâü Ulûmi'd-Dîn'in tamamını, gerçek kaynak metne sadık, eksiksiz, hiçbir bölümü özetlenmemiş, akıcı ve akademik Türkçeyle çevrilmiş, ayet/hadis/duaları Arapça asılları ve Türkçe karşılıklarıyla veren; gerekli yerlerde ağır Osmanlıca/Arapça ifadeleri açıklayıcı sayfa altı dipnotlarıyla kullanan; kaynak dışı hiçbir açıklamayı ana gövdeye sokmayan; Google Drive merkezli, bağlam ve token tüketimini kontrollü yöneten 2027 hedef edisyonlu tek bir A5 kitap hâline getirmek. Yazma ve baskı karşılaştırmaları yalnızca doğruluğu artıran iç çalışma yöntemi olarak kalacak; okur yalnızca İhyâ'nın bütünlüklü Türkçe tercümesini görecektir.


---

## EK: ARENA/GITHUB RESMÎ KULLANIM KAYNAKLARI

Bu bağlantılar kitap tercümesi için kaynak değildir; yalnızca çalışma altyapısının güncel özelliklerini doğrulamak içindir. Agent Mode/connector özellikleri değişebileceğinden işlem öncesi gerektiğinde yeniden kontrol et:

- Arena — Agent Mode kullanımı ve oturum workspace'i: https://help.arena.ai/articles/5432423882-how-to-use-agent-mode
- Arena — GitHub bağlantısı, repository seçimi, sandbox, diff, commit/push ve Pull Request: https://help.arena.ai/articles/1655691990-how-to-use-coding-in-agent-mode
- Arena — Agent Mode Connectors; Google Drive ve GitHub connector kapsamı ve turn-based etkinleştirme: https://arena.ai/blog/connectors-in-agent-mode
- GitHub — repository boyut ve dosya sınırları: https://docs.github.com/en/repositories/creating-and-managing-repositories/repository-limits
- GitHub — Git LFS: https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-git-large-file-storage
