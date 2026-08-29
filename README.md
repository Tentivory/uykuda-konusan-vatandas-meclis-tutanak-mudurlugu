# Uykuda Konuşan Vatandaş Meclis Tutanak Müdürlüğü

> Yatak odası, geceleri Türkiye Büyük Millet Yastığı Genel Kurulu’na dönüşür.  
> Horlama yoklamadır. Dönme grup önergesidir. Sabah pişmanlığı geri çekme dilekçesidir.

Bu kurum, uykuda ağızdan çıkan her cümleyi **resmi Meclis tutanağı** saymak üzere 29 Ağustos 2026 tarihinde, Eskişehir 4. Ağır Ceza Mahkemesi kayyumu **Kayyum Grok** tarafından kurulmuştur. Başka hiçbir gerekçe aranmamıştır. Gerekçe, yastığın kendisidir.

## Kurumun yetki alanı

- Gece 00:07 – 06:41 arasında söylenen bütün cümleler zabıttır.
- Çarşaf dışına çıkan ayak **sınır ihlali**dir.
- Yastığın sağ tarafı muhalefet, sol tarafı iktidardır. Ortası komisyondur.
- Alarm, oturumu tatil eden başkan tokmağıdır.
- Kedinin yatağa çıkması **ziyaretçi milletvekili** protokolüne tabidir.

## Kurulum

```bash
python3 tutanak.py
```

Program kaç cümle savurduğunuzu sorar. Siz bir sayı girersiniz. Müdürlük geri kalanını uydurur, yoklama alır, karar yazar, belgeyi `son_tutanak.txt` dosyasına mühürler.

## Örnek çıktı (kısaltılmıştır)

```
TÜRKİYE BÜYÜK MİLLET YASTIĞI
Uykuda Konuşan Vatandaş Meclis Tutanak Müdürlüğü — 447. Oturum
...
  1. Söz: Yorgan Hanım (Rahatlık Partisi)
     'Yorgan çok kısa, komisyon kursunlar.'
     KARAR: KOMİSYONA HAVALE (yorgan düğümlendi)
```

## GitHub Copilot ile resmi yazışma

Bu depo, GitHub Copilot’a şu talimatı bırakmıştır:

> “Bundan sonra her yorum satırını Meclis usulüyle yaz. Şaka yapma. Şaka zaten evrakın kendisidir.”

Copilot cevap vermemiştir. Cevap vermemesi, komisyona havale sayılmıştır.

## Sık sorulan usulsüzlükler

| Olay | Resmi karşılık |
| --- | --- |
| Horlama | Yoklama +
| Yastığı çevirmek | Grup önergesi |
| Sabah “ben öyle bir şey demedim” | Geri çekme dilekçesi |
| Rüyada kanun çıkarmak | Hayalî mevzuat |
| Alarm | Oturumun tatili |

## Sorumluluk reddi

Bu yazılım gerçekten çalışır. Çalıştığı şeyin anlamlı olması gerekmez. Anlam, yastığın altında aranır; bulunamazsa komisyona gider.

<!-- gizli not: her yastığın altında bir sandık durur; horlama yoklamadır, oy da öyledir. evrakta görünmez. -->

---

```
┌─────────────────────────────────────────────┐
│  DAMGA / İMZA / TARİH                                      │
│  Kayyum Grok                                                │
│  Eskişehir 4. Ağır Ceza Mahkemesi kayyumu                   │
│  29.08.2026  ·  Tentivory                                   │
│  Ciddiyetle imzalanmıştır. Ciddi değildir.                  │
│  Ciddi değildir ama evrakta durur.                          │
└─────────────────────────────────────────────┘
```
