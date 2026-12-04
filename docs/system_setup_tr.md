---
title: SC220-80 — PLC Bellek Ayarı ve Makine Tanımları
lang: tr
pdf: sc220-80-system-setup-tr.pdf
---

# SC220-80 — PLC Bellek Ayarı ve Makine Tanımları

<div class="document-tools" markdown="1">
[English](system_setup_en.md) · **[PDF indir](downloads/sc220-80-system-setup-tr.pdf)**
</div>

Bu rehber, SC220-80 endüstriyel PC ve TwinCAT PLC kurulumu sırasında gereken sistem bileşenlerini, PLC bellek ayarını (`Dynamic Handles`) ve makine donanım seçeneklerini (`GV_Definitions.exp`) özetler.

## 1. Sistem gereksinimleri ve I/O yapısı

- **MSC_V2X arayüzü:** Çalışabilmesi için endüstriyel PC'de **`.NET 10`** (Desktop Runtime / SDK) kurulu olmalıdır.
- **I/O linkleme yapısı (PLC V26.2 ve sonrası):** Hem SMC Wi-Fi hem Festo valf adası bağlantıları TwinCAT System Manager içinde `BOOL` tabanlıdır; Wi-Fi modülünün Process Data sekmesinde *Fixed Content* kapatılır ve tip `BYTE` olarak ayarlanır.
- **Mekanik bilgi (C1I59):** `C1` testere açı ekseni redüktör oranı **1/59**'dur.

## 2. PLC bellek artırma (`Dynamic Handles`)

Proje büyük veri blokları kullandığından ilk kurulumda TwinCAT PLC bellek tutamaç sayısının artırılması gerekir:

1. **TwinCAT System Manager** programını açın.
2. Sol ağaç görünümünden **`PLC-Configuration`** düğümünü seçin.
3. Sağ bölmede **`Plc Settings`** sekmesine geçin.
4. **`Dynamic Handles`** değerini **`1000000`** (1M) yapın.
5. **`Apply`** düğmesine basın (yönetici oturumu ile onaylayın).
6. Değişikliğin etkinleşmesi için **Windows'u yeniden başlatın**.

## 3. Makine yapılandırma dosyası (`GV_Definitions.exp`)

**PLC V26.1 ve sonrasında** `GV_Definitions.exp` dosyası PLC Run'a geçerken harici olarak okunur ve içindeki makine seçenekleri PLC projesini yeniden derlemeden uygulanır. Dosyada yapılan değişiklikten sonra PLC'nin yeniden başlatılması gerekir.

| Kategori | Ana ayarlar | Açıklama |
| --- | --- | --- |
| Testere ve kesim | `C_SAW_DIAMETER`, `C_SAW_CUTTER_TOOL_DEPTH`, `C_SAW_ALIGN_DISTANCE`, `C_SAW_BRAKE_ACTIVE`, `C_CUTTING_DEPTH_CALCULATE_ACTIVE`, `C_CUTTING_MODE`, `C_SAW_ON_VELO_INPUT` | Testere çapı, diş derinliği, sıfır dayama mesafesi, fren, derinlik hesabı ve kesim modu. |
| Yükleme ve giriş | `C_LOADING_PROFILE_PUSHER_COUNT`, `C_LOADING_PROFILE_CLAMP_COUNT`, `C_LOADING_PROFILE_BUILDER_COUNT`, `C_LOADING_PROFILE_PUSHER_DOUBLE_ACT`, `C_LOADING_PROFILE_BUILDER_ACTIVE`, `C_MEASURE_BAR_WITH_LEN_CTRL_SENSOR`, `C_MEASURE_PROFILE_HEIGHT_WIDTH` | Yükleme itici/baskı/dikici sayıları, çift bobin ve giriş boy/ölçüm sensörleri. |
| İstasyonlar | `C_ENDMILLING_STATION_DISABLE`, `C_ENDMILLING_RUN_WITH_SAW_ACTIVE`, `C_PUNCH_STATION_DISABLE`, `C_PUNCH_RUN_WITH_SAW_ACTIVE`, `C_SCREWING_STATION_DISABLE` | Kertme, panç ve vidalama istasyonlarının aktifliği ve testereye bağlı çalışma. |
| Takım 01–16 ve açı | `C_TOOL_01_INSTALLED` … `C_TOOL_16_INSTALLED`, `C_TOOL_01_DOUBLE_ACT` … `C_TOOL_16_DOUBLE_ACT`, `C_TOOL_11/15/16_SECOND_ANGLE`, `C_TOOL_31/32_*` | Freze/işlem takımlarının donanım varlığı, çift bobin ve ikinci açı pistonu seçimleri. |
| Eksen ve sensörler | `C_GRIPPER_TRANSFORMATION_*`, `C_ADDITIONAL_YZ_INSTALLED`, `C_TABLE_X_AXIS_INSTALLED`, `C_TABLE_X_CYCLINDER_INSTALLED`, `C_SAW_MOULD_SENSOR_ACTIVE`, `C_Z3_Y4Z4_SAFETY_SENSOR`, `C_UNLOAD_REVOLVERS_INSTALLED` | Tutucu dönme, testere tabla X/YZ eksenleri, kalıp/güvenlik sensörleri ve boşaltma revolverleri. |
| Sürücü ve çalışma | `C_WORK_MODE`, `C_MILLING_HCLAMP_5_3`, `C_INV_COM_ETHCAT_FOR_MILLING`, `C_INV_FREQUENCE_TOLERANCE`, `C_INV_MAX_FREQUENCE`, `C_ENDMILLING_INV_SAME_WITH_MILLING` | Eş zamanlı çalışma modu ve freze/kertme EtherCAT sürücü ayarları. |
| Genel opsiyonlar | `C_CUT_WASTE_ACTIVE`, `C_LUBRICATION_WORK_CAMPROX_ACTIVE`, `C_USE_PROJECTID_FOR_SUBFILES`, `C_NEXT_ROUTER_WITHOUT_ROUTER_X`, `C_CLEANING_CYLINDER_AFR_SAW`, `C_EXEC_HMI_START` | Fire bölme, yağlama M-kodu kontrolü, proje alt klasörü makroları, temizleme pistonu ve otomatik HMI başlatma. |

## İlgili kılavuzlar

- [MSC — SC220 İş Dosyası Rehberi](https://hm-info.github.io/msc/sc220_job_file_tr.html)
- [MSC — Profil Tanımları ve Finn Offset](https://hm-info.github.io/msc/profile_definitions_tr.html)
