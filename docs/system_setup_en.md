---
title: SC220-80 — PLC Memory & Machine Definitions
lang: en
pdf: sc220-80-system-setup-en.pdf
---

# SC220-80 — PLC Memory & Machine Definitions

<div class="document-tools" markdown="1">
[Türkçe](system_setup_tr.md) · **[Download PDF](downloads/sc220-80-system-setup-en.pdf)**
</div>

This guide summarizes the runtime requirements, TwinCAT PLC memory expansion (`Dynamic Handles`), and external machine configuration options (`GV_Definitions.exp`) for the SC220-80.

## 1. System requirements and I/O structure

- **MSC_V2X HMI:** **`.NET 10`** must be installed on the machine PC to run the HMI application.
- **I/O linking (PLC V26.2 and later):** Both SMC Wi-Fi and Festo valve-island configurations use `BOOL`-based linking in TwinCAT System Manager. On the Wi-Fi module's *Process Data* tab, *Fixed Content* is disabled and the data type is set to `BYTE`.
- **Mechanical note (C1I59):** The `C1` saw angle axis gearbox ratio is **1/59**.

## 2. Expanding PLC memory (`Dynamic Handles`)

During initial setup on the TwinCAT runtime PC, increase the PLC dynamic handle limit:

1. Open **TwinCAT System Manager**.
2. In the left tree, select **`PLC-Configuration`**.
3. Open the **`Plc Settings`** tab on the right.
4. Set **`Dynamic Handles`** to **`1000000`** (1M).
5. Click **`Apply`** (authenticate with administrator privileges if prompted).
6. **Restart Windows** for the change to take effect.

## 3. Machine configuration file (`GV_Definitions.exp`)

From **PLC V26.1 onward**, `GV_Definitions.exp` is read as an external configuration file when the PLC enters Run mode, allowing hardware options to be updated without recompiling the PLC project. Restart the PLC after editing the file.

| Group | Key options | Purpose |
| --- | --- | --- |
| Saw & cutting | `C_SAW_DIAMETER`, `C_SAW_CUTTER_TOOL_DEPTH`, `C_SAW_ALIGN_DISTANCE`, `C_SAW_BRAKE_ACTIVE`, `C_CUTTING_DEPTH_CALCULATE_ACTIVE`, `C_CUTTING_MODE`, `C_SAW_ON_VELO_INPUT` | Saw blade diameter, kerf depth, zero-point alignment distance, brake, depth calculation, and cutting mode. |
| Loading & bar sensing | `C_LOADING_PROFILE_PUSHER_COUNT`, `C_LOADING_PROFILE_CLAMP_COUNT`, `C_LOADING_PROFILE_BUILDER_COUNT`, `C_LOADING_PROFILE_PUSHER_DOUBLE_ACT`, `C_LOADING_PROFILE_BUILDER_ACTIVE`, `C_MEASURE_BAR_WITH_LEN_CTRL_SENSOR`, `C_MEASURE_PROFILE_HEIGHT_WIDTH` | Number of loading pushers/clamps/builders, double-acting coils, and entry length/profile sensors. |
| Stations | `C_ENDMILLING_STATION_DISABLE`, `C_ENDMILLING_RUN_WITH_SAW_ACTIVE`, `C_PUNCH_STATION_DISABLE`, `C_PUNCH_RUN_WITH_SAW_ACTIVE`, `C_SCREWING_STATION_DISABLE` | Enable flags and saw-synchronized operation for end milling, punching, and screwing stations. |
| Tools 01–16 & angles | `C_TOOL_01_INSTALLED` … `C_TOOL_16_INSTALLED`, `C_TOOL_01_DOUBLE_ACT` … `C_TOOL_16_DOUBLE_ACT`, `C_TOOL_11/15/16_SECOND_ANGLE`, `C_TOOL_31/32_*` | Installed milling tools, double-acting valves, and secondary angle cylinders. |
| Axes & safety sensors | `C_GRIPPER_TRANSFORMATION_*`, `C_ADDITIONAL_YZ_INSTALLED`, `C_TABLE_X_AXIS_INSTALLED`, `C_TABLE_X_CYCLINDER_INSTALLED`, `C_SAW_MOULD_SENSOR_ACTIVE`, `C_Z3_Y4Z4_SAFETY_SENSOR`, `C_UNLOAD_REVOLVERS_INSTALLED` | Gripper rotation, saw table X/YZ axes, mould and safety sensors, and unloading revolvers. |
| Drives & work mode | `C_WORK_MODE`, `C_MILLING_HCLAMP_5_3`, `C_INV_COM_ETHCAT_FOR_MILLING`, `C_INV_FREQUENCE_TOLERANCE`, `C_INV_MAX_FREQUENCE`, `C_ENDMILLING_INV_SAME_WITH_MILLING` | Concurrent NC channel work mode and EtherCAT spindle drive settings. |
| General options | `C_CUT_WASTE_ACTIVE`, `C_LUBRICATION_WORK_CAMPROX_ACTIVE`, `C_USE_PROJECTID_FOR_SUBFILES`, `C_NEXT_ROUTER_WITHOUT_ROUTER_X`, `C_CLEANING_CYLINDER_AFR_SAW`, `C_EXEC_HMI_START` | Waste splitting, camProx M-code lubrication, project subfolder macros, cleaning cylinder, and HMI autostart. |

## Related guides

- [MSC — SC220 Job File Guide](https://hm-info.github.io/msc/sc220_job_file_en.html)
- [MSC — Profile Definitions & Finn Offset](https://hm-info.github.io/msc/profile_definitions_en.html)
