#!/usr/bin/env python3
"""
guncelle.py — Mevcut durumu ve 2029 hedefine ilerlemeyi hesaplar.
Kullanim:  python3 scripts/guncelle.py
Bagimlilik yok (sadece standart kutuphane).
"""
import csv
import json
import os

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def oku_config():
    with open(os.path.join(KOK, "config.json"), encoding="utf-8") as f:
        return json.load(f)


def oku_csv(yol):
    with open(yol, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def son_ay(satirlar):
    return max(s["ay"] for s in satirlar) if satirlar else None


def main():
    cfg = oku_config()
    pb = cfg["para_birimi"]
    poz = oku_csv(os.path.join(KOK, "data", "pozisyonlar.csv"))
    kat = oku_csv(os.path.join(KOK, "data", "katkilar.csv"))

    ay = son_ay(poz)
    ay_poz = [s for s in poz if s["ay"] == ay]
    toplam = sum(float(s["deger_eur"]) for s in ay_poz)
    hedef = float(cfg["hedef_2029_likit"])
    ilerleme = (toplam / hedef * 100) if hedef else 0

    print(f"\n=== Ozgurluk 2029 — durum ({ay}) ===\n")
    print(f"Likit portfoy toplami : {toplam:,.0f} {pb}")
    print(f"2029 hedefi           : {hedef:,.0f} {pb}")
    print(f"Ilerleme              : %{ilerleme:.1f}")
    print(f"Kalan                 : {hedef - toplam:,.0f} {pb}\n")

    print("Enstruman bazinda:")
    for s in sorted(ay_poz, key=lambda x: -float(x["deger_eur"])):
        d = float(s["deger_eur"])
        pay = (d / toplam * 100) if toplam else 0
        print(f"  {s['enstruman']:<12} {d:>12,.0f} {pb}  (%{pay:.0f})")

    kat_ay = [s for s in kat if s["ay"] == ay]
    if kat_ay:
        kt = sum(float(s["tutar_eur"]) for s in kat_ay)
        print(f"\nBu ayki katki toplami : {kt:,.0f} {pb}")
    print()


if __name__ == "__main__":
    main()
