---
title: SC220-80 — Yükleme Baskı Modu 5
lang: tr
pdf: sc220-80-load-clamp-mode5-tr.pdf
---

# SC220-80 — Yükleme Baskı Modu 5

<div class="document-tools" markdown="1">
[English](load_clamp_mode5_en.md) · **[PDF indir](downloads/sc220-80-load-clamp-mode5-tr.pdf)**
</div>

Bu rehber, SC220-80 yükleme istasyonunda profil kaldırılmadan önce dikey baskının profili sabitlediği **Yükleme Baskı Modu 5** (`LoadClampModes = 5`) seçeneğini açıklar.

Geçerli sürüm: **PLC V26.1 ve sonrası.**

## Ne zaman kullanılır?

Kaldırma sırasında profilin yükleme istasyonunda dönmemesi veya kaymaması için, profil kaldırma mekanizması çalışmadan önce dikey baskı grubunun profili üstten sabitlemesi gereken profillerde **Mod 5** seçilir.

## Çalışma sırası

`LoadClampModes` değeri **5** olan bir profil yüklenirken makine aşağıdaki sırayı izler:

1. **Dikmeler ve iticiler yukarı alınır** — yukarı konum teyidi beklenir.
2. **Dikey baskı grubu ileri / dönme konumuna alınır** — mekanik güvenli konum teyidi gelene kadar dikey baskı aşağı indirilmez; teyit geldikten sonra **dikey baskılar aşağı basar** ve aşağı teyidi beklenir.
3. **Profil kaldırılır** — kaldırma mekanizması yukarı çıkar ve yukarı teyidi beklenir.
4. **Yan baskı / iticiler ileri alınır** — gerekli ileri konum teyitleriyle profil sürme ve besleme döngüsü devam eder.

> **Güvenlik kilidi:** Dikey baskı grubu ileri/dönme teyidi olmadan dikey aşağı baskı hareketi başlatılmaz. Diğer yükleme modları (1–4) önceki davranışlarını korur.

## Ayarın etkinleştirilmesi

1. **MSC_V2X** arayüzünde **Profil Tanımları** (`Profiles Definition`) ekranını açın.
2. İlgili profil satırında **`LoadClampModes`** sütununu **`5`** olarak seçin ve kaydedin.
3. Yeni kesim işi yüklenip başlatıldığında profil Mod 5 sırasıyla yüklenir.
