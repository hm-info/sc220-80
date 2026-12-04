---
title: SC220-80 — Loading Clamp Mode 5
lang: en
pdf: sc220-80-load-clamp-mode5-en.pdf
---

# SC220-80 — Loading Clamp Mode 5

<div class="document-tools" markdown="1">
[Türkçe](load_clamp_mode5_tr.md) · **[Download PDF](downloads/sc220-80-load-clamp-mode5-en.pdf)**
</div>

This guide explains **Loading Clamp Mode 5** (`LoadClampModes = 5`) on the SC220-80, where vertical clamps secure the profile on the loading station before it is lifted.

Applies to: **PLC V26.1 and later.**

## When to use

Select **Mode 5** for profiles that must be held down by the vertical clamp group before the lifting mechanism raises the profile on the loading station, preventing twisting or shifting during lift.

## Sequence

When loading a profile configured with `LoadClampModes = 5`, the machine follows this sequence:

1. **Supports and pushers move up** — the machine waits for the up-position confirmation.
2. **Vertical clamp group rotates/moves forward** — downward vertical clamping stays interlocked until the forward position is confirmed; once confirmed, **the vertical clamps move down** and wait for down confirmation.
3. **Profile is lifted** — the lifting mechanism moves up and waits for up confirmation.
4. **Side clamps / pushers move forward** — once forward confirmations are met, loading continues normally.

> **Safety interlock:** Vertical downward clamping is never triggered before the clamp group forward/rotation confirmation is present. Existing loading modes (1–4) remain unchanged.

## Configuration

1. Open **Profiles Definition** in **MSC_V2X**.
2. Set the **`LoadClampModes`** column for the target profile to **`5`** and save.
3. Reload or start the job; the selected profile will be loaded with Mode 5.
