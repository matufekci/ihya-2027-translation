# Gemini 4 Neon — bağımsız İhyâ tercüme hattı

**Durum:** Altyapı hazırlandı; kaynak ve API erişimi doğrulanmadığı için sayfa işleme başlamadı.  
**Hat sürümü:** 0.1.0  
**Model kimliği:** `gemini-4-neon`  
**Bağ:** `main` dalından bağımsız `gemini/gemini-4-neon-parallel-20261218` çalışma dalı.

## Sınırlar

- Bu hat Arena çalışma dalından ayrıdır; Arena dosyalarını değiştirmez.
- `main` dalı doğrudan güncellenmez. Değişiklikler bu daldaki PR üzerinden incelenir.
- GitHub yalnızca teknik plan, talimat, şema ve küçük otomasyon kodlarını tutar.
- Kaynak PDF/görüntüleri, OCR/HTR metinleri, Türkçe tercümeler, canlı görev kuyruğu, checkpoint ve gerçek terminoloji sözlüğü ana proje protokolü uyarınca Google Drive'da kalır.
- Bu depodaki 10 sayfalık JSON yalnızca boş şablondur; gerçek görev kuyruğu değildir ve sayfa numarası/kaynak kimliği içermez.
- Kaynak görüntüleri ve kurumsal API erişimi doğrulanmadan OCR, çeviri veya toplu indirme başlatılmaz.
- API anahtarı, OAuth token'ı, erişim bağlantısı ve kişisel veri Git'e yazılmaz.

## Başlangıç dosyaları

- [Teknik plan](TECHNICAL_PLAN.md)
- [Çalıştırma kılavuzu](RUNBOOK.md)
- [Sayfa işleme talimatı](PAGE_PROCESSING_PROMPT.md)
- [10 sayfalık boş şablon](10_PAGE_TRIAL_TEMPLATE.json)
- [Terminoloji şablonu](TERM_GLOSSARY_TEMPLATE.csv)
- [Checkpoint şablonu](SESSION_CHECKPOINT_TEMPLATE.md)

## Etkinleştirme ön koşulları

1. Drive kaynak ve görev kayıtlarına yetkili erişim sağlanmalı.
2. 10 gerçek sayfa Drive file ID + sayfa numarası + SHA-256 ile eşleştirilmeli.
3. Google Cloud hesabında `gemini-4-neon` erişimi ve bölge/kimlik doğrulaması teyit edilmeli.
4. Önce tek sayfalık bağlantı ve yapılandırılmış çıktı testi yapılmalı; bu test sayfa tercümesi sayılmaz.
5. 10 sayfa yalnızca kaynak eşleştirmesi tamamlandıktan sonra canlı Drive kuyruğuna alınmalı.

## Model erişimi

Google'ın 17 Aralık 2026 tarihli dokümantasyonunda model kimliği `gemini-4-neon` olarak listelenir. Model, seçili bölgelerde doğrulanmış kurumsal müşteriler için sunulmaktadır. Bu nedenle bu depodaki model kimliği doğrulanmış olsa da kullanıcının hesabındaki erişim henüz doğrulanmış değildir.

Resmî kaynaklar:
- https://docs.cloud.google.com/gemini/platform/models/gemini/4-neon
- https://deepmind.google/models/model-cards/gemini-4-neon/
- https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/
