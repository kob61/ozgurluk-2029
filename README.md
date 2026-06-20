# Özgürlük 2029

2029'da maaşlı çalışmadan ayrılıp Antalya'ya dönmek ve portföy gelirinden yaşamak
için kurulan kişisel finansal planın tek doğru kaynağı (single source of truth).

Bu repo planın beynidir: strateji, veri, kararlar ve araştırma burada yaşar.
Cowork bunu yönetir, Code işler, Gemini ve Elicit araştırma besler.

---

## Bu sistem nasıl çalışır

- **Cowork** — orkestratör. Aylık değerlendirmeyi yürütür, "hedefe göre neredeyim"
  sorusunu cevaplar, araştırma briflerini çıkarır, kararları işler.
- **Code** — `scripts/` altındaki Python dosyaları. Veriyi işler, ilerlemeyi ve
  2029 projeksiyonunu hesaplar.
- **Gemini** — piyasa/web araştırması (S&P 500, EUR/USD, BIST, vergi kuralları).
- **Elicit** — akademik kanıt (faktör yatırımı, DCA vs lump-sum, güvenli çekim oranı).
- **Repo (burası)** — her şeyin kanonik hâli + sürüm geçmişi = denetim izin.

---

## Aylık döngü (her ay 1 kez)

1. Broker ekstrelerini çek (IBKR, Midas, BIST aracı).
2. `data/pozisyonlar.csv` ve `data/katkilar.csv` dosyalarına o ayı ekle.
3. `python3 scripts/guncelle.py` → mevcut durum + hedefe ilerleme.
4. `python3 scripts/projeksiyon.py` → farklı getiri senaryolarıyla 2029 tahmini.
5. Açık soru varsa → `arastirma/brief-sablonu.md`'den brif çıkar, Gemini/Elicit'te çalıştır,
   çıktıyı `arastirma/` altına kaydet.
6. O ayın kararlarını `karar-defteri/YYYY-MM.md` dosyasına yaz (sen onaylarsın).
7. `git add . && git commit -m "YYYY-MM aylık güncelleme"` → anlık görüntü saklanır.

---

## Klasörler

| Klasör | İçerik |
|---|---|
| `plan/` | strateji, 2029 hedefi, risk kaydı |
| `data/` | pozisyonlar ve katkılar (CSV) |
| `karar-defteri/` | her ayın onaylanmış kararları |
| `arastirma/` | Gemini ve Elicit araştırma çıktıları |
| `scripts/` | hesaplama scriptleri (saf Python, kurulum gerektirmez) |
| `raporlar/` | aylık özetler |

`config.json` makine-okunur temel sayıları tutar (scriptler buradan okur).
