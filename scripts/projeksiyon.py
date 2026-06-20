#!/usr/bin/env python3
"""
projeksiyon.py — Mevcut likit portfoyu, aylik katkiyla 2029'a kadar
uc getiri senaryosunda projekte eder.
Kullanim:  python3 scripts/projeksiyon.py
Bagimlilik yok.
"""
import csv
import json
import os
from datetime import date

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SENARYOLAR = {"muhafazakar": 0.04, "baz": 0.07, "iyimser": 0.10}


def oku_config():
    with open(os.path.join(KOK, "config.json"), encoding="utf-8") as f:
        return json.load(f)


def guncel_toplam():
    yol = os.path.join(KOK, "data", "pozisyonlar.csv")
    with open(yol, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        return 0.0
    ay = max(r["ay"] for r in rows)
    return sum(float(r["deger_eur"]) for r in rows if r["ay"] == ay)


def kalan_ay(hedef_tarih):
    y, m = map(int, hedef_tarih.split("-"))
    bugun = date.today()
    return max(0, (y - bugun.year) * 12 + (m - bugun.month))


def projekte_et(baslangic, aylik_katki, yillik_getiri, ay_sayisi):
    aylik = (1 + yillik_getiri) ** (1 / 12) - 1
    deger = baslangic
    for _ in range(ay_sayisi):
        deger = deger * (1 + aylik) + aylik_katki
    return deger


def main():
    cfg = oku_config()
    pb = cfg["para_birimi"]
    baslangic = guncel_toplam()
    katki = float(cfg["aylik_katki"])
    hedef = float(cfg["hedef_2029_likit"])
    ay_sayisi = kalan_ay(cfg["hedef_tarih"])

    print(f"\n=== 2029 projeksiyonu ===\n")
    print(f"Baslangic likit  : {baslangic:,.0f} {pb}")
    print(f"Aylik katki      : {katki:,.0f} {pb}")
    print(f"Kalan ay         : {ay_sayisi}")
    print(f"2029 hedefi      : {hedef:,.0f} {pb}\n")

    for ad, g in SENARYOLAR.items():
        son = projekte_et(baslangic, katki, g, ay_sayisi)
        fark = son - hedef
        durum = "hedefin USTUNDE" if fark >= 0 else "hedefin ALTINDA"
        print(f"  {ad:<13} (%{g*100:.0f}/yil): {son:>12,.0f} {pb}  ({durum}, {fark:+,.0f})")
    print()


if __name__ == "__main__":
    main()
