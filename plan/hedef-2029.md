# 2029 Hedefi

> Aşağıdaki sayılar önceki planımızdan gelen taslak değerler ve **doğrulanması
> gerekiyor**. Özellikle hedef tutar USD olarak konuşulmuştu; çalışma para birimi
> olarak EUR mı USD mi sabitleyeceğine karar ver ve `config.json`'ı ona göre güncelle.

## Hedef

| Kalem | Taslak değer | Durum |
|---|---|---|
| 2029 likit portföy hedefi | ~159.600 USD | DOĞRULA / EUR'ya çevir |
| Yıllık portföy geliri (hedef) | ~13.700 USD | DOĞRULA |
| Aylık katkı (VUAA) | 1.750–2.000 EUR | DOĞRULA |
| Hedef tarih | 2029 (NL'de ~5 yıl) | sabit |

Bu portföy geliri, eşinin beklenen maaşı ile birlikte hane giderlerini karşılamak
üzere planlandı.

## Varsayımlar (açıkça yazılır ki test edilebilsin)

- Yıllık reel getiri senaryoları: muhafazakâr / baz / iyimser.
  `scripts/projeksiyon.py` bunları üç ayrı çıktı olarak hesaplar.
- Çekim oranı: emeklilikte portföyden ne kadar çekileceği güvenli çekim oranı
  literatürüne göre gözden geçirilmeli (Elicit briflerinden biri bu).
- Eurobond kuponları VOO'ya yeniden yatırılır, anapara sabit.

## Kritik kırılganlık

Planın en zayıf noktası **eşinin gelecekteki gelirine bağımlılık**. Hedef gelir
tek başına tüm gideri karşılamadığı için bu bir varsayım değil, risktir —
`plan/riskler.md`'de takip edilir.
