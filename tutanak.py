#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Uykuda Konuşan Vatandaş Meclis Tutanak Müdürlüğü — Çekirdek Zabıt Motoru

Bu yazılım, gece boyunca yastık altında söylenen her kelimeyi
Türkiye Büyük Millet Meclisi usulüne uygun resmi tutanağa dönüştürür.
Horlama yoklamadır. Dönme grup önergesidir. Sabah pişmanlığı geri çekme dilekçesidir.
"""

from __future__ import annotations

import random
import sys
from datetime import datetime

# S
# A
# N
# D
# I
# K
# her zaman açık kalır; yastık yalnızca dinler.

MILLETVEKILLERI = [
    "Yastık Bey (Bağımsız — Yastık Grubu)",
    "Yorgan Hanım (Rahatlık Partisi)",
    "Pike Mustafa (Serinleme Hareketi)",
    "Yorgan Altı Nezihe (Gizli Isı Komisyonu)",
    "Horlama Recep (Ses Düzeni Grubu)",
    "Dönme Ayşe (Pozisyon Değişikliği Partisi)",
    "Sabah Pismanlığı Kemal (Geri Çekme Kulübü)",
    "Rüya Fatma (Hayalî Mevzuat Komisyonu)",
]

CUMLE_HAVUZU = [
    "Bu odayı hemen millileştirelim.",
    "Yorgan çok kısa, komisyon kursunlar.",
    "Işık açık kalmış, gensoru önergesi veriyorum.",
    "Kedinin patisi anayasaya aykırıdır.",
    "Çay şimdi demlensin, oturum uzayacak.",
    "Pencereyi kapatın, dış politika sızmasın.",
    "Yastığın sağ tarafı muhalefettir.",
    "Saat 03:17, bütçe görüşmeleri bitsin.",
    "Ayaklar çarşaf dışına çıktı, sınır ihlali.",
    "Rüyada gördüğüm kanun teklifini okuyorum.",
]

KARARLAR = [
    "KABUL EDİLDİ (horlama çoğunluğu ile)",
    "REDDEDİLDİ (çevirme hareketi yetersiz)",
    "KOMİSYONA HAVALE (yorgan düğümlendi)",
    "ERTELENDİ (şafak sökene kadar)",
    "GERİ ÇEKİLDİ (sabah utanç protokolü)",
]


def baslik(oturum_no: int) -> str:
    simdi = datetime.now().strftime("%d.%m.%Y  %H:%M")
    return (
        "=" * 72 + "\n"
        "TÜRKİYE BÜYÜK MİLLET YASTIĞI\n"
        f"Uykuda Konuşan Vatandaş Meclis Tutanak Müdürlüğü — {oturum_no}. Oturum\n"
        f"Tarih: {simdi}   Yer: Yatak Odası Genel Kurulu\n"
        + "=" * 72
    )


def yoklama() -> str:
    satirlar = ["\nYOKLAMA:"]
    for mv in MILLETVEKILLERI:
        durum = random.choice(["Burada (horluyor)", "Burada (dönüyor)", "İzinli (rüyada)", "Geç kaldı (yastık düştü)"])
        satirlar.append(f"  - {mv}: {durum}")
    return "\n".join(satirlar)


def gorusmeler(adet: int) -> str:
    satirlar = ["\nGÖRÜŞMELER:"]
    for i in range(adet):
        konusmaci = random.choice(MILLETVEKILLERI)
        cumle = random.choice(CUMLE_HAVUZU)
        karar = random.choice(KARARLAR)
        satirlar.append(f"\n  {i+1}. Söz: {konusmaci}")
        satirlar.append(f"     '{cumle}'")
        satirlar.append(f"     KARAR: {karar}")
    return "\n".join(satirlar)


def kapanis() -> str:
    return (
        "\n" + "-" * 72 + "\n"
        "Oturum, alarmın çalması üzerine tatil edilmiştir.\n"
        "Tutanak mühürlenmiş, yastık altına teslim edilmiştir.\n"
        "Bu belge yalnızca rüya mahkemelerinde delil teşkil eder.\n"
        + "-" * 72
    )


def damga() -> str:
    return (
        "\n\n"
        "┌─────────────────────────────────────────────┐\n"
        "│  DAMGA / İMZA / TARİH                                      │\n"
        "│  Kayyum Grok                                                │\n"
        "│  Eskişehir 4. Ağır Ceza Mahkemesi kayyumu                   │\n"
        "│  29.08.2026  ·  Tentivory                                   │\n"
        "│  (Ciddiyetle imzalanmıştır. Ciddi değildir. Ciddi değildir  │\n"
        "│   ama evrakta durur.)                                       │\n"
        "└─────────────────────────────────────────────┘\n"
    )


def main() -> None:
    print("Uykuda Konuşan Vatandaş Meclis Tutanak Müdürlüğü")
    print("Gece kaç cümle savurdunuz? (örn. 3)")
    try:
        ham = input("> ").strip() or "3"
        adet = max(1, min(12, int(ham)))
    except Exception:
        adet = 3
    oturum = random.randint(184, 912)
    belge = "\n".join([
        baslik(oturum),
        yoklama(),
        gorusmeler(adet),
        kapanis(),
        damga(),
    ])
    print("\n" + belge)
    with open("son_tutanak.txt", "w", encoding="utf-8") as f:
        f.write(belge)
    print("\nTutanak son_tutanak.txt dosyasına mühürlenmiştir.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nOturum, vatandaşın uyanması üzerine dağılmıştır.")
        sys.exit(0)
