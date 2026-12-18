# System Design Description (SDD) — Base Module (`PCB-01`) & Smart Power Module (`PCB-02`)

**Entity of Interest (EoI):** Mobile Robot Platform for Multi-Agent Robotic System Research  
**Organization:** BRAIN Robotics Laboratory, School of Information Science and Technology (IST), VISTEC  
**Standard Alignment:** ISO/IEC/IEEE 15288:2023 (Clause 6.4.5 Design Definition) & ISO/IEC/IEEE 15289  
**Upstream Architecture Baseline:** `DOC-04 / SAD` (Rev 1.0) & `DOC-05 / ADR` (Rev 1.0)  
**Document Status:** Initial Draft  
**Revision:** 0.1  
**Date of Issue:** 2026-12-18  

---

## 1. General

### 1.1 Purpose & Scope

This System Design Description (SDD) translates the **System Architecture Description (`DOC-04 / SAD`, Rev 1.0)** and **Architecture Decision Records (`DOC-05 / ADR`, Rev 1.0)** into implementable hardware and low-level electrical designs for **Milestone `MS-1` (Base Module Electronics — `PCB-01`)** and **Milestone `MS-3` (Smart Power Module — `PCB-02`)**, along with their electrical and mechanical boundaries to `PCB-03` (Navigation Hat) and `PCB-04` (AUX / Future SBC).

Specifically, this document:
1. **Audits** the proposed `PCB-01` hardware concept against `SAD`, `ADR`, and `SyRS` requirements, identifying alignments, architectural amendments, and critical electrical/safety fixes prior to KiCad schematic capture.
2. **Defines** the power distribution tree, soft power switch, and **≤ 100 ms hardware E-stop** (decoupled from MCU reset).
3. **Resolves** the **ESP32-S3 GPIO pin budget** (preventing pin exhaustion and Wi-Fi/ADC2 conflicts) and defines the shared I2C address map.
4. **Specifies** every `PCB-01` circuit block (dual `DRV8833` 4-motor drive, quadrature encoders, 2× `INA219` input & total 4-motor bus current monitors, 6-axis IMU, 2× RC servos, 2× `V_bat` inductive-safe FET drivers, I2C OLED, NeoPixel, USB-C programming, and `PCB-03`/`PCB-04` headers).
5. **Validates** the per-unit `PCB-01` BOM against the 100,000 THB 10-robot budget cap (`SC-06`).

---

## 2. Architecture Audit: Proposed `PCB-01` Concept vs. `SAD` / `ADR` / `SyRS`

The table below audits every proposed `PCB-01` design idea against `DOC-04 / SAD`, `DOC-05 / ADR`, and `DOC-03 / SyRS`:

| Audit ID | Proposed `PCB-01` Design Idea | Audit Verdict | Findings, Risks & Required Design Action | Linked Drivers |
| :---: | ----- | :---: | ----- | :---: |
| **AUD-01** | **Base MCU: `ESP32-S3` + USB programmable + Reset** | **Aligned** | Matches `ADR-02` (`ESP32-S3`). Dual-core + native USB-C JTAG/CDC + 4 hardware PCNT units for 4 quadrature encoders. **Pin Budget Resolved:** Removing the 4 projector light sensors from `PCB-01` (relocating them to `PCB-03` Navigation Hat over I2C) brings `PCB-01` down to **35 GPIOs** — fitting directly on `ESP32-S3-WROOM-1-N16R2` (36 usable GPIOs) with the 2 remaining analog sensors placed strictly on Wi-Fi-safe `ADC1` (`GPIO1`/`GPIO2`). | `ADR-02`, `ADR-07`, `SYS-IF-006` |
| **AUD-02** | **4× 6 V 300 RPM N20 Motors w/ Quadrature Encoders + 2× `DRV8833` (2 A peak/motor, OTP/OCP)** | **Aligned** | Strong match for `AE-01`, `SYS-P-004` (≥ 0.5 m/s), `SYS-P-005` (4WD/holonomic option), and `SC-06` budget. `DRV8833` supports 2.7–10.8 V, 1.5 A RMS / 2.0 A peak per H-bridge, built-in OCP/OTP, and `AISEN`/`BISEN` current-sense pins. *Caution:* `DRV8833` absolute max is **10.8 V** — MUST be powered exclusively from the regulated **6.0 V** rail, never raw 3S `V_bat`! | `AE-01`, `CPP-02`, `SYS-P-005` |
| **AUD-03** | **6-Axis I2C IMU + `INA219` Total 4-Motor & Input Current Monitoring** | **Aligned (Updates `ADR-03` & `SyRS`)** | Per-motor torque current sensing is **removed** to simplify `PCB-01` (eliminating op-amps and external motor-current ADCs). Instead, **`INA219` (`0x40`)** monitors total system input `V_bat` V/I (`SYS-D-017`) and a second **`INA219` (`0x41`)** measures the **total current consumption of all 4 motors** (`ADR-03`, `SYS-F-026`, `SYS-P-020`, `SYS-D-013`–`015`, `SYS-S-010`). `DRV8833` `AISEN`/`BISEN` shunts are retained purely for hardware current-chop gearbox protection (~1.33 A/motor). | `ADR-03`, `AC-06`, `SYS-F-026`, `SYS-D-013`–`015` |
| **AUD-04** | **Reset button & external reset button as Emergency Stop** | **Non-Compliant (Critical Safety Fix)** | **Violates `ADR-09`, `STR-29`, `SYS-S-001`, `SYS-S-002`, `SYS-S-003`:** Resetting ESP32 (1) kills Wi-Fi/BLE telemetry & remote E-stop confirmation (`SYS-S-003`), (2) risks losing unflushed logs (`SYS-D-018`), (3) does not physically disconnect motor power if a driver latches, and (4) auto-reboots when released (`SYS-S-002`). *Fix:* Keep normal `RESET` for MCU debug, and add a **dedicated latching Hardware E-Stop** that physically cuts the **6 V motor/servo rail & 2× FET enable** in **≤ 100 ms** while keeping ESP32 3.3 V logic alive (see §3.3). | `ADR-09`, `STR-29`, `SYS-S-001`–`003` |
| **AUD-05** | **Buck-Boost Converter on `PCB-01` (2S Li-ion → 6 V, 5 A) + `V_bat` direct to 2× FET channels (up to 12 V load)** | **SAD Amendment Required** | **Voltage Range Note:** 2S Li-ion is **6.0–8.4 V** (not 6–7.4 V max), and a 3S pack for 12 V FET loads is **9.0–12.6 V**. **SAD Delta:** `SAD Rev 1.0` placed main regulation on `PCB-02` (`ADR-04`/`ADR-05`). Moving the **6 V / 5 A buck-boost (4.5–16 V input)** onto `PCB-01` is **architecturally advantageous**: it lets `PCB-01` accept raw 2S or 3S packs directly while feeding `V_bat` (up to 12.6 V) to the 2× FET channels, simplifying `PCB-02` to Smart Battery + Parallel Charger + Balancer + OVP/UVP/OTP/OCP + BMS telemetry! *Action:* Update `ADR-04` and `ADR-05` to reflect `PCB-01` onboard 6 V/5 A buck-boost. | `ADR-04`, `ADR-05`, `AC-04`, `AC-05` |
| **AUD-06** | **2× RC Servo Channels (6 V) + 2× FET Drive Channels (`V_bat` for airpump, electromagnet, heater)** | **Aligned (Add Flyback Protection)** | Directly fulfills `AE-01` (2× DC on/off + 2× RC servo). Running servos from regulated 6.0 V ensures consistent torque. **Critical Circuit Rule:** Airpumps and electromagnets are **inductive loads** — each FET channel MUST include a **Schottky flyback diode** across the load terminals and a **≥ 30 V logic-level N-MOSFET** (with gate pull-down) to survive 12 V `V_bat` inductive spikes. | `AE-01`, `SYS-F-024`, `SYS-S-012` |
| **AUD-07** | **2 Additional Analog Sensors on `PCB-01` (4 Projector Light Sensors Removed from `PCB-01` → `PCB-03`)** | **Aligned** | Keeping only **2 general-purpose analog inputs** on `PCB-01` (`GPIO1`/`GPIO2`, Wi-Fi-safe `ADC1`) eliminates GPIO overflow and removes any external ADC from `PCB-01`. The **4–6 projector light sensors** reside cleanly on the interchangeable **`PCB-03` Overhead Projector Navigation Hat (`AE-04`)** with its own I2C ADC (e.g., `ADS7828`) communicating over the shared `ICD-STACK` I2C bus (`CPP-09`). | `ADR-08`, `AE-04`, `CPP-09` |
| **AUD-08** | **Soft Power Switch + I2C OLED + NeoPixel LED** | **Aligned (Value-Add)** | **NeoPixel (WS2812B)** fulfills `SYS-UI-008` in 1 GPIO. **I2C OLED** enhances operator diagnostics (`AC-08`, `SYS-UI-003`). **Soft Power Switch** solves `AR-06` (`SYS-D-018`) by allowing ESP32 to flush flash logs cleanly before cutting power during powered-off battery swaps (`ADR-06`). *Minor addition:* Add a tiny piezo buzzer for audible alerts (`SYS-UI-013`). | `ADR-06`, `AR-06`, `SYS-UI-008`, `SYS-UI-013` |

---

## 3. Power Distribution, Soft Power & Hardware E-Stop Design (`PCB-01`)

### 3.1 Power Rail Architecture (Amended `ADR-04` / `ADR-05`)

To support both **2S Li-ion (6.0–8.4 V)** standard operation and **3S Li-ion / 12 V (9.0–12.6 V)** high-voltage auxiliary FET loads safely without endangering the 6 V motors, servos, or `DRV8833` (10.8 V max), `PCB-01` uses a **3-rail power tree**:

```text
[PCB-02 Smart Power / Keyed XT30 Input: V_bat = 6.0V - 12.6V (2S or 3S)]
       |
       v
[Reverse-Polarity P-MOSFET + 15V TVS Clamp + Fuse] -> [INA219 Input V/I Monitor]
       |
       v
[Soft Power Load Switch (Latched by Button + ESP32 PWR_HOLD)]
       |
       +---> [V_BAT_SW Rail (6.0-12.6V)] ---> [E-Stop Gate] ---> [2x FET Drivers (Pump/Mag/Heater)]
       |
       +---> [3.3V / 1A Synchronous Buck (e.g., TPS54302 / MP1584 / TLV62569)]
       |         +---> ALWAYS-ON LOGIC RAIL (Stays powered during E-Stop!)
       |               ESP32-S3, 6-Axis IMU, INA219, I2C OLED, PCB-03/04 3.3V
       |
       +---> [6.0V / 5A Buck-Boost Converter (4.5-16V in -> 6.0V out, e.g., TPS55288 / SC8815)]
                 |
                 v
             [AE-06 Hardware E-Stop Cutoff (P-MOSFET / Buck-Boost EN + DRV8833 nSLEEP)]
                 |  (Physical Latching E-Stop AND ESP32 SAFETY_EN -> Cut <= 100 ms)
                 +---> [INA219 #2 (0x41)] ---> [6.0V_MOT Rail] ---> 2x DRV8833 (4x N20 Motors)
                 +---> [6.0V_SRV Rail] ---> 2x RC Servo Channels + 5V LDO (NeoPixel / PCB-03 5V)
```

> **Standalone Bring-Up Note (`PCB-01` Independent of `PCB-02`):** Because `PCB-01` integrates the **4.5–16 V → 6.0 V / 5 A buck-boost**, **3.3 V logic buck**, **reverse-polarity + 15 V TVS input protection**, and **`INA219` input voltage monitor**, **`PCB-01` can operate standalone directly from a raw 2S (6.0–8.4 V) or 3S (9.0–12.6 V) lithium battery (or bench DC supply)** — development, firmware bring-up (`MS-1`/`MS-2`), and early mobility tests do **not** need to wait for `PCB-02`. When running on an unprotected raw battery before `PCB-02` is installed, firmware shall enforce a software low-voltage cutoff via `INA219` (e.g., 6.6 V for 2S / 9.9 V for 3S) and operators must charge the pack externally. Once `PCB-02` is ready (`MS-3`), it plugs into the same keyed XT30 input + I2C header to add autonomous hardware OVP/UVP/OTP/OCP, parallel DC charging, cell balancing, and per-cell BMS telemetry.

### 3.2 Power Budget & Thermal Sizing (`CPP-04` ≥ 30 min)

| Load Rail | Subsystem | Nominal Current | Peak Current | Regulated Rail | Notes |
| ----- | ----- | :---: | :---: | :---: | ----- |
| `3.3V_LOGIC` | ESP32-S3 (Wi-Fi/BLE TX), IMU, OLED, INA219, ADC | 0.25 A | 0.60 A | 3.3 V / 1.5 A Buck | Isolated from motor noise; stays alive during E-stop. |
| `6.0V_MOT` | 4× 6 V 300 RPM N20 Motors via 2× `DRV8833` | 0.80 A | 3.20 A | 6.0 V / 5.0 A Buck-Boost | 6.0 V constant rail ensures repeatable speed/torque across battery discharge. |
| `6.0V_SRV` | 2× Micro/Standard RC Servos + NeoPixel (via 5 V) | 0.30 A | 1.50 A | 6.0 V / 5.0 A Buck-Boost | Bulk decoupling (470–1000 µF) near servo headers prevents brownouts. |
| `V_BAT_SW` | 2× Aux FET Channels (Airpump / Electromagnet / Heater) | 0.50 A | 3.00 A | Direct `V_bat` (6–12.6 V) | Supports 12 V accessories with 3S pack; gated by E-stop. |
| **Total Typical Draw** | **Active Multi-Agent Mission (2S 2600–3500 mAh pack)** | **~1.5–1.8 A (~11–13 W)** | **~6–8 A burst** | **2S 3000 mAh ≈ 22.2 Wh** | **Est. Runtime ≈ 80–100 min** (exceeds `CPP-04` ≥ 30 min by > 2.5×). |

### 3.3 Soft Power Switch & Hardware E-Stop Co-Design (`ADR-06`, `ADR-09`)

1. **Soft Power Switch (Clean Shutdown):**
   * Pressing the power button pulls the high-side P-MOSFET gate low, powering the 3.3 V rail and booting ESP32-S3.
   * Within 50 ms of boot, ESP32 asserts `PWR_HOLD = HIGH` to latch power on.
   * Pressing and holding the button (≥ 1.5 s) is sensed on `PWR_BTN_SENSE` → ESP32 halts motors, **flushes all buffered telemetry logs to Flash/SPIFFS (`SYS-D-018`, `AR-06`)**, displays `"POWER OFF"` on OLED, and drives `PWR_HOLD = LOW` to disconnect battery power cleanly before battery swap (`CPP-05`).
2. **Independent Hardware E-Stop (≤ 100 ms, `ADR-09`, `STR-29`):**
   * An onboard latching E-stop switch (in series with an external 2-pin **NC — Normally Closed** E-stop header so unplugging the external switch also fails safe!) feeds a hardware-AND gate with `ESP32_SAFETY_EN`.
   * Opening the E-stop loop **immediately (≤ 1 ms hardware, well under ≤ 100 ms limit)**:
     1. Pulls the 6.0 V Buck-Boost `EN` pin LOW (and/or opens the high-side motor load switch), cutting power to all 4 motors and 2 servos;
     2. Pulls both `DRV8833 nSLEEP` pins LOW and blocks the 2× FET driver gates;
     3. Triggers `ESTOP_SENSE` interrupt on ESP32-S3 (which remains powered on 3.3 V) to flash **NeoPixel Red**, show `"E-STOP ACTIVE"` on OLED, sound buzzer, and send remote E-stop confirmation (`SYS-S-003`).
   * **Re-arming (`SYS-S-002`):** Closing the physical E-stop does **not** auto-start motors; firmware requires an explicit operator reset command before re-asserting `ESP32_SAFETY_EN`.

---

## 4. ESP32-S3 Pinout Allocation & Bus Architecture (`ADR-02`)

### 4.1 Resolved GPIO Pin Budget & Wi-Fi/ADC2 Compliance

By **removing the 4 projector light sensors from `PCB-01`** (moving them onto the `PCB-03` Projector Navigation Hat over I2C) and retaining **2 onboard analog sensors directly on Wi-Fi-safe `ADC1` (`GPIO1`, `GPIO2`)**, all `PCB-01` functions fit directly on **`ESP32-S3-WROOM-1-N16R2`** (16 MB Flash, 2 MB Quad PSRAM, 36 usable GPIOs) with **no external sensor ADC required on `PCB-01`**:

| Function Group | Signals | ESP32-S3 Pins Used | Pin Count | Design Notes |
| ----- | ----- | ----- | :---: | ----- |
| **USB-C Programming & JTAG** | `USB_D-`, `USB_D+` | `GPIO19`, `GPIO20` | 2 | Native USB CDC/JTAG (no external CH340/CP2102 needed). |
| **Shared I2C Bus** | `I2C_SDA`, `I2C_SCL` | `GPIO8`, `GPIO9` | 2 | Shared by IMU, `INA219` (#1 Input + #2 Total 4-Motor), OLED, `PCB-02` BMS, and `PCB-03` Projector Hat ADC (4.7 kΩ pull-ups to 3.3 V). |
| **Motor Driver 1 & 2 (`2× DRV8833`)** | `M1_A/B`, `M2_A/B`, `M3_A/B`, `M4_A/B`, `DRV_nSLEEP` | `GPIO4`–`GPIO7`, `GPIO15`–`GPIO18`, `GPIO3` | 9 | Hardware MCPWM/LEDC outputs; `DRV_nSLEEP` gated by Hardware E-stop. |
| **4× Quadrature Encoders** | `ENC1_A/B`, `ENC2_A/B`, `ENC3_A/B`, `ENC4_A/B` | `GPIO10`–`GPIO14`, `GPIO21`, `GPIO38`, `GPIO39` | 8 | Mapped 1-to-1 to ESP32-S3's **4 hardware PCNT units** (zero CPU overhead). |
| **2× Additional Analog Sensors** | `AIN_1`, `AIN_2` | `GPIO1`, `GPIO2` | 2 | Strictly on **`ADC1`** (works concurrently with Wi-Fi; zero ADC2 conflict). |
| **2× RC Servo PWM** | `SERVO_1`, `SERVO_2` | `GPIO40`, `GPIO41` | 2 | 50 Hz LEDC PWM outputs (3.3 V logic compatible with standard 6 V servos; optional 1 kΩ series protection). |
| **2× Aux FET Drivers (`V_bat`)** | `FET_1`, `FET_2` | `GPIO42`, `GPIO45` | 2 | Logic-level N-MOSFET gates (PWM/ON-OFF) with 100 kΩ pull-down & E-stop hardware inhibit. |
| **Local HMI (NeoPixel + Buzzer)** | `NEOPIXEL_DIN`, `BUZZER` | `GPIO48`, `GPIO47` | 2 | Single-wire WS2812B (`SYS-UI-008`) + audible fault/low-batt alert (`SYS-UI-013`). |
| **Soft Power & E-Stop** | `PWR_BTN_SENSE`, `PWR_HOLD`, `SAFETY_EN`, `ESTOP_SENSE` | `GPIO0` (btn), `GPIO35`, `GPIO36`, `GPIO37` | 4 | Hardware-latched soft power + independent E-stop status/enable. |
| **`PCB-03` Nav Hat & `PCB-04` AUX** | `UART_TX/RX` (≥ 1 Mbps for SBC/UWB) | `GPIO43`, `GPIO44` | 2 | High-speed UART for `PCB-04` Companion SBC (`ADR-08`); `PCB-03` Projector Hat uses shared I2C. |
| **Total Allocated** | **All `PCB-01` Functions** | **Fits `ESP32-S3-WROOM-1-N16R2`** | **35** | **1 spare GPIO left; zero external sensor ADC on `PCB-01`; zero ADC2+Wi-Fi conflict.** |

> **Design Note on SPI vs. 4-Encoder Mode:** If a `PCB-03` UWB Hat requires dedicated hardware SPI simultaneously with 4 quadrature encoders, offloading `FET_1/2`, `PWR_HOLD`, `ESTOP_SENSE`, and `BUZZER` to a single 8-bit I2C GPIO expander (`TCA9534`, ~25 THB) frees **5 GPIOs** immediately for a dedicated `PCB-03`/`PCB-04` SPI bus!

### 4.2 ESP32-S3-WROOM-1 Unusable, Reserved & Strapping Pins Reference

| Pin Range / GPIO | Category | Status on `ESP32-S3-WROOM-1` | Design Rule for `PCB-01` |
| ----- | :---: | ----- | ----- |
| **`GPIO22`–`GPIO25`** | Non-Existent | Do not exist on ESP32-S3 silicon | N/A |
| **`GPIO26`–`GPIO32`** | **Unusable** | Internal SPI Flash/PSRAM bus (not broken out on module) | Cannot be used. |
| **`GPIO33`–`GPIO34`** | **Unusable** | Reserved for Octal Flash/PSRAM (not broken out on `WROOM-1`) | Cannot be used. |
| **`GPIO35`–`GPIO37`** | **Conditional** | **Unusable on `R8` (Octal PSRAM, e.g., `N16R8`)**; free on Quad `N8`/`N16R2` | Use **`N16R2`** (Quad PSRAM) to keep `GPIO35`–`37` free; if switching to `N16R8`, move 3 slow signals to a `TCA9534` I2C expander. |
| **`GPIO0`** | Strapping | Boot mode (`HIGH` = Run, `LOW` = Download); internal pull-up | Dedicated to `BOOT` / Soft-Power button (never held `LOW` at reset). |
| **`GPIO3`** | Strapping | JTAG source select (floating at boot) | Safe for `DRV_nSLEEP` (10 kΩ pull-down keeps drivers asleep during boot). |
| **`GPIO45`** | **Strapping (Critical)** | `VDD_SPI` voltage (`LOW` = 3.3 V flash, `HIGH` = 1.8 V flash) | **MUST remain `LOW` at boot** — safe for `FET_2` because its 100 kΩ pull-down holds it `LOW`. Never add a pull-up! |
| **`GPIO46`** | **Strapping (Critical)** | Boot mode / ROM log (`LOW` required at boot; internal pull-down) | Left **unassigned (spare)** on `PCB-01` to avoid boot issues. |
| **`GPIO19`, `GPIO20`** | Reserved (USB) | Native USB-C `D−` / `D+` (CDC + JTAG) | Reserved exclusively for USB-C programming/debugging. |
| **`GPIO43`, `GPIO44`** | Boot Console | Default `UART0` (`TX`/`RX`); emits ROM boot messages on `GPIO43` | Assigned to `PCB-04` AUX UART (never connect actuators to `GPIO43`). |
| **`GPIO11`–`GPIO20`** | **ADC2 Restricted** | `ADC2` **cannot be read while Wi-Fi is active** | Digital use only (encoders, motor PWM, USB); all analog sensors go on **`ADC1` (`GPIO1`–`GPIO10`)**. |

### 4.3 Shared I2C Bus Address Map (400 kHz Fast Mode)

| Device | 7-Bit I2C Address | Location | Purpose |
| ----- | :---: | :---: | ----- |
| **6-Axis IMU** (e.g., ICM-42688-P / BMI270 / MPU6050) | `0x68` (or `0x69`) | `PCB-01` | 6-DOF acceleration & gyro orientation (`SYS-D-014`). |
| **Input Power Monitor (`INA219` #1)** | `0x40` | `PCB-01` | System input `V_bat`, total current, and power (`SYS-D-017`). |
| **Total 4-Motor Current Monitor (`INA219` #2)** | `0x41` | `PCB-01` | Total current consumption of all 4 DC motors on `6.0V_MOT` (`ADR-03`, `SYS-F-026`, `SYS-D-013`–`015`). |
| **I2C OLED Display (SSD1306 128×64)** | `0x3C` | `PCB-01` | Live Robot ID, Mode, SoC, V/I, Faults, E-stop status (`AC-08`). |
| **Projector Hat ADC (`ADS7828`)** | `0x48` | `PCB-03` (`IIF-05`) | 4–6 Projector light sensors on `PCB-03` Projector Hat variant (`AUD-07`). |
| **Smart Power BMS / Charger (`PCB-02`)** | `0x0B` / `0x6B` | `PCB-02` (`IIF-03`) | Per-cell voltages, pack temp, SoC, OVP/UVP/OTP/OCP flags (`AE-03`). |

---

## 5. Detailed Circuit Block Specifications (`PCB-01`)

### 5.1 Drivetrain, Dual `DRV8833` & Total 4-Motor Current Monitoring

* **Motors:** 4× **6 V 300 RPM N20 Micro Metal Gearmotors** with magnetic quadrature encoders (Hall-effect A/B outputs powered from 3.3 V so encoder outputs connect directly to ESP32-S3 GPIOs without level shifting!).
* **Drivers:** 2× **`DRV8833PWPR`** (HTSSOP-16 with thermal pad stitched to GND copper pour for heat dissipation). Each IC drives 2 motors up to 1.5 A continuous / 2.0 A peak with internal overcurrent and overtemperature shutdown. Place a **0.15 Ω / 1 W** sense resistor on each `AISEN`/`BISEN` pin to set internal hardware current chopping (`I_chop = 200 mV / 0.15 Ω ≈ 1.33 A`) to protect N20 gearboxes from stripping.
* **Total 4-Motor Current Monitoring (`ADR-03`):** Per-motor torque current sensing is **removed** to eliminate op-amps and external ADCs. Instead, a single **`INA219` (`0x41`, 0.05 Ω shunt)** on the `6.0V_MOT` bus measures the **aggregate current consumption and power of all 4 motors** at ≥ 10 Hz (`SYS-F-026`, `SYS-P-020`, `SYS-D-013`–`015`, `SYS-S-010`), while `INA219` (`0x40`) monitors total `V_bat` system input (`SYS-D-017`).

### 5.2 Auxiliary Actuation (`2× RC Servo` + `2× V_bat FET Drivers`)

* **2× RC Servo Channels:** 3-pin 2.54 mm headers (`GND`, `6.0V_SRV`, `SIG`) fed from the E-stop-gated 6.0 V rail with local 470 µF electrolytic + 100 nF ceramic decoupling.
* **2× FET Drive Channels (`V_bat` Direct):** Low-side **30 V, ≥ 5 A logic-level N-MOSFETs** (e.g., `AOD4184A` or `IRLML2502`/`SI2302` depending on load current; `AOD4184A` in TO-252 handles 40 V / 10 A+ easily with tiny Rds(on) < 10 mΩ at 3.3 V gate!). Each channel includes:
  * **100 kΩ gate-to-source pull-down** (ensures OFF during ESP32 boot/reset);
  * **Hardware E-stop gate inhibit** (N-MOSFET pull-down on gate when E-stop triggers);
  * **SS34 (40 V / 3 A) Schottky flyback diode** across the 2-pin load connector (`V_BAT_SW` to Drain) to clamp inductive kickback from **airpumps and electromagnets**;
  * 2-pin polarized JST-XH / screw terminal rated ≥ 5 A.

### 5.3 Onboard Sensing, HMI & USB-C Programming

* **USB-C Port:** 16-pin USB-C receptacle with mandatory **5.1 kΩ CC1/CC2 pull-down resistors** (for USB-C-to-C host compatibility), ESD protection diode array (`USBLC6-2SC6`), feeding ESP32-S3 native `D−/D+` (`GPIO19/20`) and a diode-OR'd 5 V→3.3 V LDO so `PCB-01` can be programmed over USB without a battery connected (while blocking back-powering of the 6 V motor rail!).
* **I2C OLED & NeoPixel:** 4-pin header (or soldered module) for 0.96" SSD1306 OLED + 1–4 onboard WS2812B-2020/5050 NeoPixel LEDs (with 330 Ω data series resistor).
* **Buttons:** Dedicated tactile `BOOT` (`GPIO0`) and `RESET` (`EN`) buttons for firmware flashing, physically separated and clearly labeled from the **Hardware E-Stop** switch and **Soft Power** button.

### 5.4 Standardized Expansion Headers (`ICD-STACK` — `PCB-03` & `PCB-04`)

* **`PCB-03` Navigation Hat Header (`IIF-05`):** Dual-row shrouded 2.54 mm header carrying `3.3V_LOGIC`, `5V`, `GND`, `I2C_SDA/SCL` (for `PCB-03` Projector Hat ADC or optical/UWB bridge), `UART`, and `AIN_1`/`AIN_2` (2 onboard `ADC1` inputs).
* **`PCB-04` AUX / Future SBC Header (`IIF-06`):** Polarized power header (`V_BAT_SW` fused at 5 A for optional SBC buck converter) + signal header (`UART_TX/RX ≥ 1 Mbps`, `I2C`, `GND`, `ESTOP_SENSE`) on standardized M3 brass standoff grid.

---

## 6. Preliminary `PCB-01` Unit BOM & Budget Verification (`SC-06`)

| Component | Qty | Est. Unit Cost (THB) | Subtotal (THB) | Source / Notes |
| ----- | :---: | :---: | :---: | ----- |
| 4-Layer `PCB-01` Fabrication (JLCPCB, 10-pc batch amortized) | 1 | 150 | 150 | Standard 4-layer FR4, 1 oz Cu (`SC-04`) |
| `ESP32-S3-WROOM-1-N16R2` Module | 1 | 180 | 180 | Dual-core, 16 MB Flash, 2 MB PSRAM (`ADR-02`) |
| 6.0 V / 5 A Buck-Boost Stage (`TPS55288` / `SC8815` + inductor/FETs) | 1 | 220 | 220 | 4.5–16 V input → regulated 6.0 V / 5 A |
| 3.3 V Buck (`TPS54302`) + Soft-Power & E-Stop MOSFETs + TVS/USB-C | 1 | 140 | 140 | Always-on logic rail + ≤ 100 ms motor cutoff |
| 2× `DRV8833` Motor Drivers + 4× Current-Chop Shunts | 1 set | 80 | 80 | Drives 4× N20 motors w/ ~1.33 A hardware gearbox protection |
| 6-Axis IMU (`ICM-42688-P` / `BMI270`) + 2× `INA219` (Input + 4-Motor Bus) | 1 set | 150 | 150 | IMU + total input V/I + total 4-motor current (no op-amps/ADC needed) |
| 2× 30 V N-MOSFET (`AOD4184A`) + Schottky Flyback Diodes + Headers | 1 set | 90 | 90 | 2× `V_bat` inductive-safe FET channels + 2× Servo |
| 0.96" I2C OLED + NeoPixel LEDs + Buzzer + Buttons + Passives | 1 set | 150 | 150 | Local HMI & passives |
| **Subtotal — `PCB-01` Electronics Only** | **1** | — | **~1,160 THB** | **Under `SAD VCMP-06` target (1,400–1,900 THB)** |
| 4× 6 V 300 RPM N20 Motors w/ Quadrature Encoders + Wheels + Chassis | 1 set | 1,250 | 1,250 | ~220–260 THB/motor × 4 + 3D-printed chassis |
| **Total `PCB-01` + Drivetrain per Robot** | **1** | — | **~2,410 THB** | Leaves ample headroom for `PCB-02`, `PCB-03` & `AE-11` within **≤ 100,000 THB** (`SC-06`) |

---

## 7. Traceability & Open Design Actions Prior to Schematic Freeze

### 7.1 Traceability to `SAD` & `ADR`

| `SDD` Section | Realizes `SAD` Entities & Interfaces | Implements / Amends `ADR`s |
| ----- | ----- | ----- |
| §3 Power, Soft Power & E-Stop | `AE-01`, `AE-06`, `IIF-02`, `IIF-04`, `VW-06` | Implements `ADR-06`, `ADR-09`; **Amends `ADR-04`/`ADR-05`** (6 V/5 A buck-boost on `PCB-01`) |
| §4 ESP32-S3 Pinout & I2C Bus | `AE-02`, `IIF-01`, `IIF-03`, `VW-04`, `VW-05` | Closes `ADR-02` pin-budget action; aligns with `ADR-07` (ADC1/I2C Wi-Fi safety) |
| §5.1 Dual `DRV8833` + Total 4-Motor Current | `AE-01`, `IIF-01`, `VW-03` | Closes `ADR-03` (replaces per-motor torque sensing with total 4-motor `INA219`) |
| §5.2–5.4 Aux Actuators, HMI & Headers | `AE-01`, `AE-04`, `AE-05`, `IIF-05`, `IIF-06` | Refines `ADR-08` (`ICD-STACK` with 8 analog inputs + UART/I2C) |

### 7.2 Action Items to Close Before `PCB-01` Schematic Freeze

1. **Confirm `ADR-04` / `ADR-05` Amendment:** Approve placing the 6.0 V / 5 A buck-boost (4.5–16 V input) on `PCB-01` so **`PCB-01` can operate standalone from a raw 2S (6.0–8.4 V) or 3S (9.0–12.6 V) battery without waiting for `PCB-02`**, while `PCB-02` adds Smart Battery, Parallel CC-CV Charging, Cell Balancing, and autonomous hardware OVP/UVP/OTP/OCP.
2. **Confirm E-Stop Implementation (`AUD-04`):** Approve separating the **Hardware E-Stop** (cutting 6.0 V motor/servo & FET enable in ≤ 100 ms while keeping 3.3 V ESP32 alive) from the normal MCU `RESET` button.
3. **Select Exact 6 V / 5 A Buck-Boost IC & 6-Axis IMU Part Number:** Verify JLCPCB LCSC stock for `TPS55288` vs. `SC8815` (or discrete module) and `ICM-42688-P` vs. `BMI270` before schematic capture.
4. **Confirm `ESP32-S3-WROOM-1-N16R2` Pinout (35 Pins):** Locks down the 35-pin allocation with 2 direct Wi-Fi-safe `ADC1` analog inputs (`GPIO1`/`GPIO2`), 4 hardware PCNT encoders, and `PCB-03` projector light sensors offloaded to `PCB-03` over I2C.

---

## 8. Smart Power Module (`PCB-02`) Audit & Detailed Design (`MS-3`)

### 8.1 Architecture Audit: Proposed `PCB-02` Concept vs. `SAD` / `ADR` / `SyRS`

| Audit ID | Proposed `PCB-02` Design Idea | Audit Verdict | Findings, Risks & Required Design Action | Linked Drivers |
| :---: | ----- | :---: | ----- | ----- |
| **AUD-09** | **Support 2S–3S Lithium Battery** | **Aligned (Add Cell-Count Keying)** | Perfectly complements `PCB-01`'s 4.5–16 V → 6.0 V / 5 A buck-boost (`AUD-05`): 2S (6.0–8.4 V) for standard fleet operation, 3S (9.0–12.6 V) when 12 V FET loads are needed. **Critical Safety Rule:** Hardware `CELL` strap + physically keyed balance connectors (`JST-XH 3-pin` for 2S vs. `4-pin` for 3S) MUST prevent a 2S pack from ever being charged to 12.6 V! | `ADR-05`, `SC-07`, `CPP-04` |
| **AUD-10** | **BMS & Per-Cell Voltage Monitoring** | **Aligned (IC Selection Note)** | Directly satisfies `AE-03`, `IIF-03`, `SYS-F-022`, `SYS-F-030`, and `SYS-D-009`–`011`. **Datasheet Catch:** Common protector ICs like `BQ76920` are **3S minimum** (no native 2S). Use either a true **2S–4S Smart BMS (`BQ40Z50-R2`)** or a **zero-programmer lab-friendly stack** (`BQ25792` + 2S/3S hardware protector + `INA3221` I2C per-cell monitor; see §8.2). | `AE-03`, `IIF-03`, `SYS-F-022`, `SYS-F-030` |
| **AUD-11** | **Onboard Charge Controller & Cell Balancer (Charge from Raw Power Supply)** | **Aligned** | Directly satisfies `AE-03`, `AE-11`, `IIF-11`, and `AR-02` (parallel charging of ≥ 2 modules from one raw lab DC supply). Using a wide-input buck-boost CC-CV charger (`BQ25792`, 3.6–24 V input) with **input current limiting (IINDPM)** and **blocking FET (`ACDRV`)** prevents back-feeding between parallel modules and prevents overloading the shared DC supply. | `ADR-05`, `AR-02`, `IIF-11` |
| **AUD-12** | **Over-Charge (OVP), Over-Discharge (UVP), Over-Temp (OTP) & Over-Current (OCP) Protection** | **Aligned (Autonomous Hardware Rule)** | Directly satisfies `AC-04`, `SC-07`, `SYS-S-009`, and `SYS-S-018`. **Mandatory Rule:** All four protections (OVP, UVP, OTP, OCP/SCD) MUST operate **autonomously in hardware** (back-to-back CHG/DSG MOSFETs + 10 kΩ NTC thermistor on cells) with zero reliance on ESP32 firmware. | `AC-04`, `SC-07`, `SYS-S-009`, `SYS-S-018` |

### 8.2 `PCB-02` Power, Charging & Protection Block Diagram (`VW-06`)

```text
[AE-11 Raw Lab DC Supply (12V-19V Parallel Bus)]
       | [IIF-11 Keyed DC Barrel / XT30 Charge Input]
       v
[3A Input Fuse + Reverse-Polarity / Blocking FET (ACDRV)]
       |
       v
+-------------------------------------------------------------------------+
| ONBOARD CC-CV BUCK-BOOST CHARGER: TI BQ25792 (3.6V-24V in -> 2S or 3S) |
|  * Hardware CELL strap (2S=8.4V / 3S=12.6V) | IINDPM Parallel Limit     |
|  * Programmable CC Charge Current (1.0-1.5A) | JEITA NTC (0-45 deg C)   |
|  * I2C Telemetry (Addr 0x6B): Vbus, Ibus, Vbat, Ibat, Charge State      |
+------------------------------------+------------------------------------+
                                     |
                                     v
+-------------------------------------------------------------------------+
| SWAPPABLE 2S / 3S LITHIUM PACK (XT30 + Keyed Balance/NTC Connector)     |
|   [Cell 1]---[Cell 2]---([Cell 3]) + [10k NTC Thermistor on Cells]      |
|      |          |           |                                           |
|      +----------+-----------+---> [Per-Cell Passive Balancer: HY2213]   |
|      |          |           |       (4.20V +/- 25mV bleed per cell)     |
|      +----------+-----------+---> [Per-Cell Voltage Monitor: INA3221]   |
|                                     (I2C Addr 0x41 -> PCB-01 [IIF-03])  |
+------------------------------------+------------------------------------+
                                     |
                                     v
+-------------------------------------------------------------------------+
| AUTONOMOUS HARDWARE PROTECTION STAGE (Zero MCU Dependency)              |
|  * 2S Build: ABLIC S-8252 / HY2120 | 3S Build: ABLIC S-8254A / BQ77915  |
|  * Back-to-Back Low-Rds(on) N-MOSFETs (CHG + DSG) + Current Sense Shunt |
|  * Hardware OVP (4.25V), UVP (2.9-3.0V), OCP (~8-10A), SCD, OTP (60 C)  |
+------------------------------------+------------------------------------+
                                     | [IIF-02 Keyed XT30 Output: V_bat]
                                     v
                    [To PCB-01 Base Module Input (6.0-12.6V)]
```

### 8.3 `PCB-02` Protection Thresholds & Telemetry Specification

| Parameter | Target Threshold (Li-Ion 18650/21700) | Enforcement Mechanism | Telemetry to `PCB-01` (`IIF-03`) |
| ----- | :---: | ----- | ----- |
| **Over-Charge Protection (OVP)** | **4.25 V ± 25 mV** per cell (charge cutoff) | Autonomous hardware CHG FET cutoff + `BQ25792` CV cap (4.20 V/cell) | Per-cell voltages (`INA3221` @ `0x41`) + Fault flag |
| **Over-Discharge Protection (UVP)** | **2.90–3.00 V** per cell (discharge cutoff) | Autonomous hardware DSG FET cutoff; firmware warns at **3.30 V/cell** (`SYS-F-030`) | Low-battery alert → OLED / NeoPixel / Web BLE |
| **Cell Balancing Threshold** | **4.20 V ± 25 mV** per cell (~60–100 mA bleed) | Dedicated `HY2213` per-cell passive balancer (works identically for 2S & 3S) | Balance active inferred from per-cell delta |
| **Over-Temperature (OTP)** | **Charge:** 0–45 °C (JEITA) · **Discharge:** ≤ 60 °C | 10 kΩ NTC thermistor wired to `BQ25792` TS pin & hardware protector OTP | Pack temperature (`BQ25792` ADC @ `0x6B`) |
| **Over-Current / Short-Circuit (OCP/SCD)** | **Discharge OCP:** ~8–10 A · **Charge CC:** 1.0–1.5 A | Hardware DSG shunt trip (< 10 ms) + `BQ25792` CC-CV regulation | Pack current (`BQ25792` / `PCB-01 INA219`) |
| **Parallel Charging Input (`IIF-11`)** | **12–19 V DC** raw lab supply (`IINDPM` ≤ 1.5 A/board) | `BQ25792` `ACDRV` blocking FET prevents inter-module back-feed | `Vbus`, `Ibus`, Charging/Done/Fault status |

> **Alternative Integrated Option (`BQ40Z50-R2`):** If the lab acquires a TI EV2400 SMBus programmer, `BQ40Z50-R2` (SMBus `0x0B`) can replace the discrete protector + `HY2213` balancer + `INA3221` with a single 2S–4S chip providing impedance-track SoC/SoH. The discrete baseline above is recommended for Revision A because it requires **zero proprietary programming tools** and functions autonomously immediately after reflow.

### 8.4 Preliminary `PCB-02` Unit BOM & Budget Verification (`SC-06`)

| Component | Qty | Est. Unit Cost (THB) | Subtotal (THB) | Notes |
| ----- | :---: | :---: | :---: | ----- |
| 2-Layer / 4-Layer `PCB-02` Fabrication (JLCPCB, 10-pc amortized) | 1 | 100 | 100 | Heavy 2 oz Cu recommended for power/charge paths |
| `TI BQ25792` Buck-Boost 1S–4S Charger IC + Inductor + Caps | 1 set | 240 | 240 | 3.6–24 V raw DC input, I2C `0x6B`, JEITA NTC |
| Hardware Protector IC (`S-8252`/`S-8254A`) + Back-to-Back N-MOSFETs | 1 set | 90 | 90 | Autonomous OVP/UVP/OCP/SCD/OTP |
| Per-Cell Passive Balancers (2–3× `HY2213` + 47 Ω bleed resistors) | 1 set | 45 | 45 | Works for both 2S and 3S builds |
| `INA3221` 3-Ch I2C Cell Voltage Monitor + NTC Thermistor | 1 set | 75 | 75 | Per-cell voltage telemetry (`0x41`) to `PCB-01` |
| Keyed XT30 + JST-XH Balance Connectors + Battery Holder/Sled + Fuse | 1 set | 110 | 110 | Tool-free ≤ 120 s swap (`CPP-05`) |
| 2S or 3S Li-Ion Cells (e.g., 2× Samsung 35E / Molicel 18650 3000–3500 mAh) | 2–3 | 150 | 300–450 | ≥ 22 Wh (2S) / ≥ 33 Wh (3S); ≥ 80 min runtime (`CPP-04`) |
| **Total `PCB-02` Smart Power Module (incl. Battery Pack)** | **1** | — | **~960–1,110 THB** | **Under `SAD VCMP-06` target (1,100–1,500 THB)** |

---

**End of System Design Description (SDD) — Revision 0.1 (Initial Draft)**
