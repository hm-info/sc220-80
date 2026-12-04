---
title: SC220-80 — End Milling Setup & Calibration
lang: en
pdf: sc220-80-endmilling-calibration-en.pdf
---

# SC220-80 — End Milling Setup & Calibration

<div class="document-tools" markdown="1">
[Türkçe](endmilling_calibration_tr.md) · **[Download PDF](downloads/sc220-80-endmilling-calibration-en.pdf)**
</div>

This guide explains tool offset (`OffsetX`) calibration for part-start and part-end notching (end milling) on the SC220-80, the post-cut retraction parameter, and the final waste ejection sequence.

Applies to: **PLC V26.2 and later.**

## 1. Tool offset (`OffsetX`) calibration

Part-start and part-end end-milling tools on the SC220-80 are calibrated independently:

| Part end | Tool no. | Description |
| --- | --- | --- |
| Part start | **Tool 41** | Controls only the part-start end-milling position. |
| Part end | **Tool 42** | Controls only the part-end end-milling depth. |

- **To adjust part-end depth, modify only Tool 42 `OffsetX`; do not change Tool 41 `OffsetX`.**
- **Increasing** `OffsetX` increases the part-end notch depth; **decreasing** `OffsetX` reduces it by the same amount in millimetres.
- **Single and multi-step consistency:** From PLC V26.2 onward, the part-end target (in both database mode and external G-code mode) is calculated physically from the actual cutting table position recorded at the end cut. Single and multi-step notches of different depths stay accurate with a single `OffsetX` calibration.
- **Depth and limit protection:** If a notch step has an invalid depth (zero/negative or above the maximum notch depth limit) or its target falls outside the active axis software limits, the step is skipped without cutting to protect the axis limits. In this case the machine continues to the next step without raising an alarm, so notch depths and axis limits should be checked on the first run of a new profile or program.

> **Upgrade notice:** When upgrading an existing machine from an earlier version to **PLC V26.2 or later**, and before running initial production in database mode, verify the `OffsetX` calibration of the end-milling tools (**Tool 41 / Tool 42**) by measuring both single and multi-step notches.

## 2. Post-cut retraction setting

When a notch follows a cut (back-to-front notches in external G-code mode, and all notches in database mode), the profile is retracted in a single move to provide safe clearance for the end-milling head.

| Parameter | Location | Recommended value |
| --- | --- | --- |
| **Opening position after cutting(mm)** | Parameters → `04 Cutting Station` | **`0`** (automatic 100 mm) or **`50–200 mm`** for straight 90° cuts |

- **Do not use values in the `1–49 mm` range** (in this range the saw opens by the entered amount first, and the end-milling step retracts the profile a second time to reach 100 mm safe clearance). When set to `0` on a straight 90° cut, the machine automatically ensures 100 mm clearance in a single move before end milling.
- For angled cuts (45°/135°, etc.), the machine automatically provides 200 mm clearance for the end-milling unit.
- When multiple notches exist on the same part start, the required clearance is taken in a single move without retracting twice.

## 3. Final cut and waste ejection

When the gripper releases the bar during the final part cut:

1. The machine waits until the finished part is fully unloaded by the unloading unit.
2. Only after unloading finishes do the saw-zone clamps open and the saw head and table move to their safe positions.
3. The remaining waste piece is then pushed out and the gripper returns to its ground position.

## Earlier versions

Before PLC V26.2, part-end end-milling used a saw-table limit difference term that could cause depth errors across multi-step notches of varying depths. From PLC V26.2 onward, the actual final cut table position is used directly.
