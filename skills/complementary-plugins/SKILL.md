---
name: complementary-plugins
description: List and install plugins that complement procurement-tools: freight-vol-calculator, hardware-id-annotation, hardware-spec-assembly.
---

# Complementary plugins

Plugins that split a job with `procurement-tools` or hand work to and from it.

| Plugin | Marketplace | What it adds | Repo |
|--------|-------------|--------------|------|
| `freight-vol-calculator` | `danielrosehill` | Freight volume arithmetic from a product's external dimensions — retrieves and cross-checks dimensions from a supplier listing, then pallet quantity… | https://github.com/danielrosehill/Freight-Vol-Calculator |
| `hardware-id-annotation` | `danielrosehill` | Identify and annotate hardware components from photos — circuit boards, motherboards, ICs — with overlays, datasheet cross-checks, and structured BOMs | https://github.com/danielrosehill/Claude-Hardware-ID-Annotation-Plugin |
| `hardware-spec-assembly` | `danielrosehill` | Define hardware project BOMs with ESP32-first focus — onboarding captures location/vendors/on-hand gear, then skills for spec creation, live web… | https://github.com/danielrosehill/Claude-Hardware-Spec-Assembly-Plugin |

## Procedure

1. Show the table above. Mark any plugin already installed (`claude plugins list`).
2. For each one the user wants, install it:
   ```bash
   claude plugins marketplace add danielrosehill/Claude-Code-Plugins   # once per machine
   claude plugins install freight-vol-calculator@danielrosehill
   claude plugins install hardware-id-annotation@danielrosehill
   claude plugins install hardware-spec-assembly@danielrosehill
   ```
3. If the user's setup discovers skills on demand instead of installing plugins (a skills catalogue or
   gateway), say so and don't install: search the catalogue for the plugin name instead.

## How they fit

- procurement-tools picks the part and supplier, freight-vol-calculator works out pallets, containers and freight per unit.
- hardware-id-annotation identifies parts from photos, hardware-spec-assembly designs the build BOM, procurement-tools sources it.
