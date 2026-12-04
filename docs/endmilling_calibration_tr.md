---
title: SC220-80 — Kertme Ayarı ve Kalibrasyonu
lang: tr
pdf: sc220-80-endmilling-calibration-tr.pdf
---

# SC220-80 — Kertme Ayarı ve Kalibrasyonu

<div class="document-tools" markdown="1">
[English](endmilling_calibration_en.md) · **[PDF indir](downloads/sc220-80-endmilling-calibration-tr.pdf)**
</div>

Bu rehber, SC220-80 makinesinde parça başı ve parça sonu kertme işlemlerinin takım ofseti (`OffsetX`) kalibrasyonunu, kesim sonrası geri çekme ayarını ve son kesim fire akışını açıklar.

Geçerli sürüm: **PLC V26.2 ve sonrası.**

## 1. Takım ofseti (`OffsetX`) kalibrasyonu

SC220-80 üzerinde parça başı ve parça sonu kertme takımları birbirinden bağımsız kalibre edilir:

| Kertme ucu | Takım no | Açıklama |
| --- | --- | --- |
| Parça başı | **Takım 41** | Yalnız parça başı kertme konumunu belirler. |
| Parça sonu | **Takım 42** | Yalnız parça sonu kertme derinliğini belirler. |

- **Parça sonu derinlik ayarı için yalnız Takım 42 `OffsetX` değeri değiştirilir; Takım 41 `OffsetX` değerine dokunulmaz.**
- `OffsetX` değerini **artırmak** parça sonu kertmeyi derinleştirir; **azaltmak** kertmeyi sığlaştırır (aynı milimetrik farkla).
- **Tek ve çoklu kertme uyumu:** PLC V26.2 ve sonrasında parça sonu kertme hedefi (hem veritabanı hem harici G-kod modunda) son testere kesimindeki gerçek tabla konumuna göre fiziksel mesafeden hesaplanır. Bu sayede farklı derinlikteki tekli ve çoklu (kademeli) kertmeler aynı `OffsetX` kalibrasyonu ile doğru ölçüde çıkar.
- **Limit ve derinlik koruması:** İşlem derinliği sıfır/negatifse, maksimum kertme derinliğini aşıyorsa veya hedef eksen yazılım limitlerinin dışına çıkıyorsa, makine eksen limitini korumak için o kertme adımını kesmeden atlar. Bu durumda makine alarm üretmeden bir sonraki adıma geçer; yeni profil veya program ilk kez çalıştırılırken kertme derinlikleri ve eksen limitleri kontrol edilmelidir.

> **Sürüm güncelleme uyarısı:** PLC V26.2 öncesi bir sürümden PLC V26.2 ve sonrasına güncellenen makinelerde ve özellikle veritabanı modundaki ilk üretimden önce, tekli ve çoklu kertmeler ölçülerek kertme takımlarının (**Takım 41 / Takım 42**) `OffsetX` kalibrasyonu bir kez kontrol edilmelidir.

## 2. Kesim sonrası geri çekme ayarı

Kesimin ardından kertme yapılacaksa (harici G-kod modunda arkadan öne kertmede, veritabanı modunda tüm kertmelerde), profil kertme bölgesini açmak için tek seferde güvenli mesafeye geri çekilir.

| Parametre | Yer | Önerilen değer |
| --- | --- | --- |
| **Testere kesim sonrası açılma değeri (mm)** (`Opening position after cutting(mm)`) | Parametreler → 4 Testere (`04 Cutting Station`) | Düz 90° kesimde **`0`** (otomatik 100 mm) veya **`50–200 mm`** |

- **`1–49 mm` aralığı kullanılmamalıdır** (bu aralıkta önce testere girilen değer kadar açılır, ardından kertme 100 mm güvenli açıklık için profili ikinci kez geri çeker). Düz 90° kesimde `0` girildiğinde makine kertme öncesi profili tek seferde otomatik olarak 100 mm güvenli açıklığa çeker.
- Açılı kesimlerde (45°/135° vb.) kertme ünitesinin serbest geçmesi için makine otomatik olarak 200 mm boşluk bırakır.
- Aynı parça başında birden fazla kertme varsa, bir sonraki adım için gerekli olan en büyük güvenli mesafe tek seferde alınır; profil ikinci kez geri çekilmez.

## 3. Son kesim ve fire tahliyesi

Çubuğun son parça kesiminde tutucu profili serbest bıraktığında:

1. Makine önce kesilen son parçanın boşaltma ünitesiyle güvenli şekilde tahliye edilmesini bekler.
2. Parça boşaltıldıktan sonra testere bölgesi baskıları açılır, testere başlığı ve tabla güvenli konuma gelir.
3. Ardından kalan kısa fire itilerek düşürülür ve tutucu başlangıç konumuna döner.

## Önceki sürümler

PLC V26.2 öncesinde parça sonu kertme konumu farklı derinlikteki çoklu kertmelerde tabla telafi farkı üzerinden hesaplandığı için yalnızca ilk kertme için yapılan ofset ayarı sonraki kademelerde ölçü sapmasına yol açabiliyordu. PLC V26.2 ile doğrudan son kesim konumu esas alınır.
