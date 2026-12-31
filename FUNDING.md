# Furb-o-Mek parts and tool funding

## Head-only remote control update, 2026-10-28

Preferred architecture: **existing PC Hermes/MCP -> existing USB/RF bridge -> existing robot Mega -> onboard H-bridge -> existing two motor wires**. Relocate the existing four-AA holder onto the chassis. The cathedral is optional and excluded from this budget. The old full bench-tool baskets below are historical, not prerequisites to buy again.

### Amazon-only prototype parts

Prices and stock were read from the exact product pages on 2026-10-28, using one-time/new offers without subscription discounts. Each row is one retail pack; only a few wires/resistors/fuses/ties are installed. Tax/shipping are excluded. These are conditional prototype components, not a physically qualified final BOM.

| Qty | Exact Amazon item | Function | Price |
|---:|---|---|---:|
| 1 | [Adafruit TB6612 #2448, B00VY32VU4](https://www.amazon.com/dp/B00VY32VU4) | Documented H-bridge for direction/PWM/standby; not the current-limited DRV8833 | $11.58 |
| 1 | [ELEGOO jumper kit, B01EV70C78](https://www.amazon.com/dp/B01EV70C78) | Logic/reference connections; not motor-current wiring | $6.98 |
| 1 | [ELEGOO resistor kit, B072BL2VX1](https://www.amazon.com/dp/B072BL2VX1) | 1 kOhm standby pulldown; additional values for a separately qualified head-pack sense divider | $9.99 |
| 1 | [BOJACK inline holder/fuse kit, B0813Q4S6P](https://www.amazon.com/dp/B0813Q4S6P) | AA supply-wire protection; choose fuse rating after current/gauge check | $11.99 |
| 1 | [Eventronic heat-shrink kit, B072PCQ2LW](https://www.amazon.com/dp/B072PCQ2LW) | Insulate soldered connections | $6.99 |
| 1 | [LOCKLOCK mixed 4/6/8/12-inch nylon ties, B0CSXGZXM8](https://www.amazon.com/dp/B0CSXGZXM8) | Nonconductive retention and strain relief; secure on existing fixed insulating structure, not across hot parts | $4.49 |
| | **Amazon-only prototype subtotal** | **11.58 + 6.98 + 9.99 + 11.99 + 6.99 + 4.49** | **$52.02** |

Reuse the existing AA holder/cells, motor leads, suitable power wiring, robot Mega/radio and PC-side USB/RF bridge. No new AA box, MCU, radio, head USB controller, button emulator or digital potentiometer is inherently needed. Skip packs already owned. Inspect the reusable power wires; thin breadboard jumpers are not their substitute. A custom printed mount or any additional damaged/insufficient power wire is not priced here.

### Important distinction from the preferred carrier

The preferred low-voltage/current-limited trial remains [Adafruit DRV8833 #3297](https://www.amazon.com/dp/B01MFE1CZU), but its exact Amazon listing was **currently unavailable**. Its manufacturer price was $5.95; that is not an Amazon quote. Generic marketplace DRV8833 boards were not established equivalent carriers.

The available TB6612 #2448 needs **4.5-13.5 V motor power per the carrier manufacturer**, compatible 5 V logic/reference, current/duty qualification, and default-off standby bias. Its on-board 10 kOhm standby pull-up is why the 1 kOhm pulldown is included. It has no adjustable motor-current regulation. Do not call it a drop-in current-limited equivalent or buy it as a final approved driver before checking the actual head motor/supply. See [sheet 08](.schematics/08-head-direct-drive.md) and the [manufacturer carrier documentation](https://learn.adafruit.com/adafruit-tb6612-h-bridge-dc-stepper-motor-driver-breakout/pinouts).

For the original DRV8833 prototype, the same wire/fuse/insulation/tie packs plus $5.95 manufacturer driver total **$36.40**, with the resistor kit optional, before supplier shipping/tax. This is a mixed-supplier alternative, not an all-Amazon basket. Do not buy both drivers for one installation by default.

### What makes this a Hermes capability

The driver alone does not add a tool. Extend the existing MCP action schema, USB/RF frames and Mega firmware with bounded named head actions and acknowledgements. Reserve PWM resources and make STOP/DISARM/reset/expiry disable the separately AA-powered head. Head-only actions must not arm the legs. No head commands have been implemented/flashed by this documentation update. [Design and acceptance](.schematics/08-head-direct-drive.md).

Assembly needs access to soldering equipment/solder, a meter, wire preparation and a heat source for insulation. Reuse or borrow the existing bench tools; they are not installed components or automatic new purchases. The $52.02 subtotal excludes these tools, software labor, optional decorative printing and fitted-mount fabrication. It is not a promise that an unmeasured motor is qualified.

## Buy or borrow for bench measurements, 2026-11-21

Add **one Klein MM325 digital multimeter** to the active bench list if a
meter is unavailable. It measures DC voltage at the servo rail and DC
current in series with an individual servo on its fused current input.
Its rated 10 A range does not establish the robot's total current draw.
Use the meter for steady readings. Characterizing brief voltage sag and
current peaks during gait needs a suitable logger or oscilloscope and
current probe. This is shared bench equipment and is separate from the
head-only prototype subtotal.

[Klein MM325 product and manual](https://www.kleintools.com/catalog/multimeters/digital-multimeter-manual-ranging-600v-0) · [Amazon search for the exact model](https://www.amazon.com/s?k=Klein+Tools+MM325)

## Historical bench-tool snapshots

Public-safe procurement snapshot. Prices are pre-tax and pre-shipping, can change without notice, and are not endorsements. Recheck the product, seller, stock, coupon/member terms, delivery date, and final checkout total before purchase. No account, delivery, location, device, or other personal identifiers are included.

- Harbor Freight and Amazon basket prices accessed: **2026-09-19**.
- Technical-source and arithmetic validation notes checked: **2026-09-21**.
- Historical basket scope: general tools before characterization; the current head-only prototype components and remaining rating checks are now listed above.

## Harbor Freight core bench basket

| Item | Model / SKU | Purpose | Price |
|---|---|---|---:|
| [7 Function Digital Multimeter](https://www.harborfreight.com/7-function-digital-multimeter-59434.html) | Harbor Freight 59434 | Basic voltage, resistance, continuity | $7.99 |
| [5-to-50 Watt Soldering Station](https://www.harborfreight.com/5-to-50-watt-soldering-station-57364.html) | Schneider 57364 | Harness and interface assembly | $49.99 |
| [1500 Watt 11 Amp Dual-Temperature Heat Gun](https://www.harborfreight.com/1500-Watt-11-Amp-Dual-Temperature-Heat-Gun-56434.html) | Warrior 56434 | Heat-shrink and rework | $19.99 |
| [Wire Stripper and Cutter](https://www.harborfreight.com/electrical/electrician-s-tools/wire-strippers-crimpers/10-20-awg-wire-stripper-cutter-57781.html) | Doyle 57781 | Harness preparation | $12.99 |
| [6 Inch Digital Caliper](https://www.harborfreight.com/building-construction/measuring-marking/calipers-micrometer/6-inch-digital-caliper-47257.html) | Pittsburgh 63711 (previously recommended item; linked current product page) | Mechanical clearances and parts | $24.99 |
| [Helping Hands](https://www.harborfreight.com/welding/soldering/helping-hands-60501.html) | Pittsburgh 60501 | Bench holding | $5.99 |
| [32 Piece Screwdriver Set with Tweezers](https://www.harborfreight.com/home/hobby-tools/precision-tools/32-piece-screwdriver-set-with-tweezers-97517.html) | Pittsburgh 97517 | Electronics disassembly | $9.99 |
| [Heat-Shrink Tubing Assortment with Case, 140 Piece](https://www.harborfreight.com/heat-shrink-tubing-assortment-with-case-140-piece-70172.html) | Pittsburgh 70172 | Harness insulation and strain relief | $6.99 |
|  | **Harbor Freight subtotal** |  | **$138.92** |

The 2026-09-19 browsing session also displayed a member-only heat-gun promotion. It is not used in the preserved subtotal because membership and promotion availability are volatile.

## Amazon equivalent core bench basket

Amazon model-specific search links below are used where the 2026-09-19 evidence did not preserve a verified ASIN; each is explicitly labeled **ASIN unverified**. Direct `/dp/` links are used only for supplied ASINs.

| Item | Model / link status | Purpose | Price |
|---|---|---|---:|
| [Digital Multimeter](https://www.amazon.com/s?k=Klein+Tools+MM325) | Klein MM325 — ASIN unverified | Basic voltage, resistance, continuity | $29.98 |
| [Soldering Station](https://www.amazon.com/s?k=YIHUA+939D%2B+soldering+station) | YIHUA 939D+ — ASIN unverified | Harness and interface assembly | $59.99 |
| [Heat Gun](https://www.amazon.com/s?k=SEEKONE+heat+gun) | SEEKONE — ASIN unverified | Heat-shrink and rework | $25.99 |
| [Wire Stripper/Cutter](https://www.amazon.com/s?k=Klein+Tools+11055EP) | Klein 11055EP — ASIN unverified | Harness preparation | $20.99 |
| [6 in. Digital Caliper](https://www.amazon.com/s?k=NEIKO+01407A) | NEIKO 01407A — ASIN unverified | Mechanical clearances and parts | $24.99 |
| [Helping Hands](https://www.amazon.com/s?k=NEIKO+01902+helping+hands) | NEIKO 01902 — ASIN unverified | Bench holding | $9.99 |
| [Mako Precision Bit Set](https://www.amazon.com/dp/B0189YWOIO) | iFixit Mako, ASIN B0189YWOIO | Electronics disassembly | $39.95 |
| [Heat-Shrink Tubing](https://www.amazon.com/dp/B072PCQ2LW) | Eventronic, ASIN B072PCQ2LW | Harness insulation and strain relief | $6.99 |
|  | **Amazon tools subtotal** |  | **$218.87** |

## Historical Amazon instrumentation, not mandatory head purchases

| Item | Model / ASIN | Purpose | Price |
|---|---|---|---:|
| [30 V / 10 A Bench Power Supply](https://www.amazon.com/dp/B09YSJQWRG) | Jesverty SPS-3010, ASIN B09YSJQWRG | Current-limited characterization and bring-up | $42.74 |
| [8-Channel USB Logic Analyzer](https://www.amazon.com/dp/B077LSG5P2) | HiLetgo, ASIN B077LSG5P2 | Capture digital protocols and timing | $12.69 |
|  | **Instrumentation subtotal** |  | **$55.43** |

## Preserved route totals

| Route | Arithmetic | Total |
|---|---:|---:|
| Harbor Freight core + Amazon instrumentation | $138.92 + $55.43 | **$194.35** |
| Amazon core + Amazon instrumentation | $218.87 + $55.43 | **$274.30** |

These totals deliberately exclude tax, shipping, optional memberships, coupons, consumables, and all components whose safe selection depends on measurements.

## What this funding unlocks

The historical baskets supported general bring-up and do not by themselves make the robot autonomous. Established controller identity/USB/RF work must not be repeated as a procurement barrier. For the preferred replacement-head path, legacy button/potentiometer measurements are unnecessary; actual motor/supply/current/duty and STOP qualification remain necessary. Factory audio, embedded cameras and long-range radio are separate projects and excluded from the head-only budget.
