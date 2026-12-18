# Architecture Decision Records (ADR)

**Entity of Interest (EoI):** Mobile Robot Platform for Multi-Agent Robotic System Research  
**Organization:** BRAIN Robotics Laboratory, School of Information Science and Technology (IST), VISTEC  
**Standard Conformance:** ISO/IEC/IEEE 42010:2022 (Clause 6.10 — Recording of Architecture Decisions and Rationale)  
**Companion Architecture Description:** `DOC-04 / SAD` — *System Architecture Description*, Revision 1.0 (`docs/system-architecture.md`)  
**Document Status:** Working Draft  
**Revision:** 1.0  
**Date of Issue:** 2026-12-17  

---

## 1. Decision Recording Strategy, Governance & Selection Criteria (ISO 42010 §6.10.1)

### 1.1 Purpose & Scope

In accordance with **ISO/IEC/IEEE 42010:2022 Clause 6.10.1 and 6.10.2**, this document records all **essential architecture decisions**, **alternatives considered and rejected**, **inter-decision relationships**, and **architecture rationale** governing the Mobile Robot Platform for Multi-Agent Robotic System (MARS) Research.

This ADR catalog acts as a first-class companion AD work product linked to `DOC-04 / SAD` via Correspondence `COR-07` (`CM-06`). Separating detailed ADRs into `DOC-05 / ADR` keeps `DOC-04 / SAD` concise while giving hardware, firmware, and software engineers a dedicated, version-controlled decision log.

### 1.2 Decision Selection Criteria (§6.10.1)

A technical or programmatic choice shall be recorded as an ADR when it satisfies one or more of the following ISO/IEC/IEEE 42010:2022 Clause 6.10.1 criteria:

1. **Architecturally Significant Requirements:** Directly governs satisfaction of Critical Performance Parameters (`CPP-01`–`CPP-10`) or hard system constraints (`SC-01`–`SC-07`).
2. **Fundamental Concerns:** Addresses safety (`AC-04`), affordability (`AC-01`), modularity (`AC-02`), wireless scalability (`AC-03`), endurance (`AC-05`), or data integrity (`AC-06`).
3. **High Cost of Change:** Decisions that become costly to reverse once PCB Gerbers (`PCB-01`–`PCB-03`) are sent for fabrication or 10-robot hardware is procured.
4. **Cross-Stakeholder Impact:** Affects multiple stakeholders (`ST1`–`ST5`) or alters operational workflows (e.g., powered-off battery replacement, Web BLE pairing).
5. **System Vulnerability & Hazard Mitigation:** Mitigates lithium battery thermal runaway, unregulated-input damage, or emergency-stop failure (`AR-01`–`AR-06`).
6. **Standards, ADFs, ADLs & Tooling:** Governs the architecture description method itself (`ADR-10`).

### 1.3 Lifecycle States, Authority & Relationship Vocabulary

* **Lifecycle States:**
  * `Open` — Trade study or bench measurement in progress; must be closed prior to Revision A PCB layout freeze.
  * `Proposed` — Direction selected by Engineering (`ST3`); awaiting formal review/sign-off by Lab Advisor (`ST1`) and Project Owner (`ST2`).
  * `Accepted` — Formally approved baseline decision governing implementation.
  * `Deprecated` / `Superseded` — Replaced by a newer ADR (retained in full for historical rationale per §6.10.1 Note 3).
* **Standardized Inter-Decision Relationship Vocabulary (ISO 42010:2022 §6.10.1 Example):**
  `constrains` · `influences` · `enables` · `triggers` · `forces` · `subsumes` · `refines` · `conflicts with` · `exposes` · `is compatible with`.

---

## 2. Decision Register & Inter-Decision Relationship Matrix

### 2.1 Master Decision Register

| ADR ID | Decision Title | Status | Decision Authority / Owner | Linked Concerns (`AC-*`) | Linked Aspects (`ASP-*`) | Affected AD Elements | Last Modified |
| :---: | ----- | :---: | :---: | :---: | :---: | ----- | :---: |
| **ADR-01** | Selection of Baseline System Architecture (`ARCH-1`: 3+1 PCB ESP32 Stack) | **Accepted** | `ST1`, `ST2`, `ST3` | `AC-01`–`AC-08` | `ASP-01`–`ASP-07` | `VW-01`–`VW-07`, `AE-01`–`AE-12` | 2026-12-17 |
| **ADR-02** | Primary MCU Selection on `PCB-01` (`ESP32-S3`) | **Proposed** | `ST3` | `AC-01`, `AC-03`, `AC-06` | `ASP-02`, `ASP-03`, `ASP-05` | `AE-01`, `AE-02`, `AE-07`, `IIF-01` | 2026-12-17 |
| **ADR-03** | Total 4-Motor Bus Current Monitoring via `INA219` (`PCB-01`) | **Accepted** | `ST3` | `AC-06` | `ASP-02`, `ASP-04` | `AE-01`, `AE-02`, `IIF-01`, `VW-03` | 2026-12-18 |
| **ADR-04** | `PCB-01` Unregulated-Input Protection & Keyed Power Interlock | **Proposed** | `ST3` | `AC-04`, `AC-07` | `ASP-02`, `ASP-06` | `AE-01`, `AE-06`, `IIF-02`, `VW-06` | 2026-12-17 |
| **ADR-05** | `PCB-02` Smart Power Battery Topology, Parallel CC-CV Charger & Protection IC | **Open** | `ST3`, `ST2` | `AC-01`, `AC-04`, `AC-05` | `ASP-02`, `ASP-06`, `ASP-07` | `AE-03`, `AE-11`, `IIF-02`, `IIF-03`, `IIF-11` | 2026-12-17 |
| **ADR-06** | Powered-Off Between-Experiment Battery Replacement Workflow (`CPP-05`) | **Accepted** | `ST2`, `ST3`, `ST4` | `AC-05` | `ASP-03`, `ASP-06`, `ASP-07` | `AE-02`, `AE-03`, `AE-11`, `VW-06`, `VW-07` | 2026-12-17 |
| **ADR-07** | ESP32 2.4 GHz Radio Coexistence Strategy (`Wi-Fi` + `BLE` + `ESP-NOW`) | **Proposed** | `ST3` | `AC-03`, `AC-08` | `ASP-03`, `ASP-05` | `AE-02`, `AE-07`, `AE-08`, `IIF-07`–`IIF-09` | 2026-12-17 |
| **ADR-08** | Standardized `PCB-03` Nav Hat & `PCB-04` AUX / Future SBC Expansion Bus | **Proposed** | `ST3`, `ST1` | `AC-01`, `AC-02`, `AC-07` | `ASP-02`, `ASP-05`, `ASP-07` | `AE-01`, `AE-04`, `AE-05`, `IIF-05`, `IIF-06` | 2026-12-17 |
| **ADR-09** | Independent Hardware E-Stop Motor-Power Cutoff (`AE-06`, ≤ 100 ms) | **Proposed** | `ST3`, `ST4` | `AC-04` | `ASP-03`, `ASP-06` | `AE-01`, `AE-06`, `IIF-04`, `VW-06` | 2026-12-17 |
| **ADR-10** | Purpose-Built ISO/IEC/IEEE 42010:2022 Viewpoint Set & Git/Markdown ADL | **Accepted** | `ST1`, `ST3` | `AC-01`, `AC-07`, `AC-08` | `ASP-07` | `SAD`, `ADR`, `VP-01`–`VP-07`, `MK-01`–`MK-08` | 2026-12-17 |

### 2.2 Inter-Decision Relationship Map (§6.10.1)

```text
  [ADR-01: ARCH-1 3+1 PCB ESP32 Stack]
     |-- enables -----> [ADR-02: ESP32-S3 MCU]
     |                     |-- constrains --> [ADR-03: Total 4-Motor INA219]
     |                     |-- triggers ----> [ADR-07: 2.4 GHz Radio Coexistence]
     |                     +-- constrains --> [ADR-08: PCB-03/04 Stack Bus Pinout]
     |-- forces ------> [ADR-04: PCB-01 Unregulated-Input Protection]
     |-- refines -----> [ADR-05: PCB-02 Battery, Parallel Charger & BMS]
     |                     |-- enables -----> [ADR-06: Powered-Off Battery Swap]
     |                     +-- constrains --> [ADR-04: Voltage Envelope]
     |                     +-- influences --> [ADR-09: High-Side E-Stop Cutoff]
     +-- enables -----> [ADR-08: PCB-03 Nav Hat & PCB-04 AUX / Future SBC]

  [ADR-10: ISO 42010 Viewpoints & Markdown ADL] -- governs --> (All ADRs & SAD Views)
```

---

## 3. Detailed Architecture Decision Records (`ADR-01`–`ADR-10`)

### ADR-01: Selection of Baseline System Architecture (`ARCH-1`: Modular 3+1 PCB ESP32 Stack)

| Attribute | Value |
| ----- | ----- |
| **Unique ID / Status** | `ADR-01` · **Accepted** |
| **Decision Authority / Owner** | Lab Advisor (`ST1`), Project Owner (`ST2`), Lead Engineer (`ST3`) |
| **Timestamps** | Created: `2026-12-02` · Approved: `2026-12-17` · Modified: `2026-12-17` |
| **Linked Concerns & Aspects** | `AC-01`–`AC-08` · `ASP-01`–`ASP-07` |
| **Affected AD Elements** | `VW-01`–`VW-07`, `AE-01`–`AE-12`, `IIF-01`–`IIF-12` |
| **Relationships** | `enables` `ADR-02`, `ADR-08`; `forces` `ADR-04`; `refines` `ADR-05`; `is compatible with` `ADR-10` |

* **Statement of Decision:** Adopt **`ARCH-1` — Modular 3-PCB ESP32 Stack (`PCB-01` Base, `PCB-02` Smart Power, `PCB-03` Navigation Hat, plus reserved `PCB-04` AUX slot) + Tier 2 Web BLE Mobile/Web App + Tier 3 High-Level Multi-Radio API (Wi-Fi / BLE / ESP-NOW)** as the baseline system architecture for the MARS Mobile Robot Platform.
* **Constraints & Assumptions:** Must field ≥ 10 active robots plus shared charging/localization/networking infrastructure within **≤ 100,000 THB** (`SC-06`, `SYS-C-001`), using in-house 3D printing/laser cutting and 2/4-layer commercial PCBs (`SC-02`–`SC-05`). Assumes initial multi-agent navigation workloads can run on ESP32 + offboard host/projector/UWB/OptiTrack without requiring an onboard Linux SBC on all 10 units.
* **Alternatives Considered & Rejection Rationale:**
  1. *`ARCH-2` — Monolithic Single-PCB ESP32 Robot (Score 3.65/5.00):* **Rejected.** Although slightly cheaper (~52k–65k THB total), combining power regulation, battery charging, MCU, motor drivers, and localization sensors onto one board violates `ASC3` modularity: any change to battery chemistry or localization sensor requires respinning the entire PCB, failing `CPP-09` (≤ 4 h sensor integration) and `CPP-10` (≤ 15 min module swap).
  2. *`ARCH-3` — Hybrid Linux SBC + RT-MCU Stack (Score 3.60/5.00):* **Rejected for baseline.** Dual compute (e.g., Raspberry Pi + STM32) pushes 10-robot cost to ~92k–115k THB (at risk of breaching `SC-06`), increases idle power draw (~8–15 W), complicates battery swaps with OS shutdown/boot delays, and removes zero-install Web BLE simplicity. Onboard SBC capability is instead preserved as an optional plug-in via `PCB-04` AUX (`ADR-08`).
  3. *`ARCH-4` — Commercial Robot Base + Custom Hat (Score 2.25/5.00):* **Rejected.** Costs ~120k–270k THB (violates `SC-06`), introduces vendor lock-in, and denies full hardware/BoM ownership (`STR-03`) and custom power/motor-bus current monitoring (`STR-14`).
* **Rationale:** `ARCH-1` scored **4.90/5.00** in the weighted trade study (`SAD §6.1`), delivering 22%–40% budget contingency (~60k–78k THB estimated total), strict hardware isolation of safety-critical battery circuits onto `PCB-02`, and modular localization hats via `PCB-03`.
* **Consequences:** Requires upfront interface discipline (`ICD-STACK`, `ICD-PWR`, `ICD-BLE`, `ICD-API`) and introduces inter-board connectors (`AR-05`) and single-radio 2.4 GHz coexistence management (`AR-01`).
* **Source Citations:** `BA Rev 2.3 §3.4.4 (ASC3)`; `SyRS Rev 2.3 (SC-06, CPP-01–10)`; `SAD Rev 1.0 §6.1`.

---

### ADR-02: Primary MCU Selection on `PCB-01` (`ESP32-S3`)

| Attribute | Value |
| ----- | ----- |
| **Unique ID / Status** | `ADR-02` · **Proposed** *(Confirm GPIO pin budget on `PCB-01` schematic)* |
| **Decision Authority / Owner** | Lead Hardware/Firmware Engineer (`ST3`) |
| **Timestamps** | Created: `2026-12-02` · Approved: *Pending* · Modified: `2026-12-17` |
| **Linked Concerns & Aspects** | `AC-01`, `AC-03`, `AC-06` · `ASP-02`, `ASP-03`, `ASP-05` |
| **Affected AD Elements** | `AE-01`, `AE-02`, `AE-07`, `IIF-01`, `VW-03`, `VW-04` |
| **Relationships** | `enabled by` `ADR-01`; `constrains` `ADR-03`, `ADR-08`; `triggers` `ADR-07` |

* **Statement of Decision:** Select the **ESP32-S3** (dual-core Xtensa LX7 @ 240 MHz, native USB-C OTG/JTAG/CDC, integrated Wi-Fi 802.11 b/g/n, BLE 5.0, ESP-NOW, up to 45 GPIOs, dual ADCs, MCPWM/PCNT hardware peripherals) as the primary onboard microcontroller on `PCB-01`.
* **Constraints & Assumptions:** Must fit within ~150–250 THB module unit cost, support simultaneous quadrature encoder counting, motor PWM, 2× RC servo PWM, 2× DC channel switching, shared I2C (IMU, `INA219` input & 4-motor bus monitors, OLED, BMS), 2× `ADC1` analog inputs, and `PCB-03`/`PCB-04` expansion buses.
* **Alternatives Considered & Rejection Rationale:**
  1. *Classic ESP32 (WROOM-32):* **Rejected.** Lacks native USB-C JTAG/CDC (requires external USB-UART bridge IC), has fewer usable GPIOs after strapping/flash pins, and only supports BLE 4.2.
  2. *ESP32-C6 (RISC-V):* **Rejected.** Single-core architecture increases real-time jitter risk when running closed-loop PID + telemetry polling concurrently with Wi-Fi/BLE/ESP-NOW stacks; fewer GPIOs for `PCB-03`/`PCB-04` buses.
  3. *STM32 + Separate Wi-Fi/BLE Module:* **Rejected.** Increases BOM cost, PCB area, and dual-firmware maintenance complexity without clear benefit for this phase.
* **Rationale:** Dual-core FreeRTOS partitioning allows Core 0 to service Wi-Fi/BLE/ESP-NOW while Core 1 runs deterministic motor PID, encoder PCNT, and ADC sampling. Native USB-C JTAG accelerates student debugging (`DSN-18`, `STR-24`).
* **Consequences:** All 2.4 GHz protocols share a single RF front-end (`ADR-07`). Pin-multiplexing map must be verified before `PCB-01` schematic freeze so strapping pins do not conflict with `ICD-STACK`.
* **Source Citations:** Espressif ESP32-S3 Technical Reference Manual; `SyRS Rev 2.3 (SYS-F-006, SYS-P-024, SYS-IF-002)`.

---

### ADR-03: Total 4-Motor Bus Current Monitoring via `INA219` (`PCB-01`)

| Attribute | Value |
| ----- | ----- |
| **Unique ID / Status** | `ADR-03` · **Accepted** *(Replaces per-motor torque current sensing)* |
| **Decision Authority / Owner** | Hardware Engineer (`ST3`) |
| **Timestamps** | Created: `2026-12-02` · Approved: `2026-12-18` · Modified: `2026-12-18` |
| **Linked Concerns & Aspects** | `AC-06` · `ASP-02`, `ASP-04` |
| **Affected AD Elements** | `AE-01`, `AE-02`, `IIF-01`, `VW-03`, `VW-05` |
| **Relationships** | `constrained by` `ADR-02`; `is compatible with` `ADR-09` |

* **Statement of Decision:** Remove per-motor torque current sensing from `PCB-01` and instead monitor the **aggregate current consumption of all 4 DC motors** on the `6.0V_MOT` rail using a single **`INA219` I2C power monitor (`0x41`)**, alongside `INA219` (`0x40`) for total `V_bat` input monitoring. Retain `DRV8833` `AISEN`/`BISEN` shunts purely for internal hardware current chopping (~1.33 A/motor gearbox protection).
* **Constraints & Assumptions:** Minimizes `PCB-01` BOM cost, PCB routing area, and ESP32-S3 GPIO/ADC load while still providing ≥ 10 Hz total motor-bus current telemetry (`SYS-F-026`, `SYS-P-020`, `SYS-D-013`–`015`) and overcurrent fault detection (`SYS-S-010`).
* **Alternatives Considered & Rejection Rationale:**
  1. *Per-motor shunt + quad op-amp + 4-channel ADC (for per-wheel torque estimation):* **Rejected.** Adds analog conditioning components, Kelvin-routing noise sensitivity (`AR-04`), and PCB area not justified for the current research phase.
  2. *External Hall-effect current sensors (e.g., ACS712):* **Rejected.** Bulky PCB footprint and poor low-current resolution.
* **Rationale:** A single `INA219` on the shared `6.0V_MOT` bus delivers clean digital 12-bit I2C current/voltage/power readings with zero analog noise conditioning or extra ESP32 GPIOs.
* **Consequences:** Individual wheel torque cannot be inferred independently during simultaneous 4-motor motion; aggregate drivetrain load and stall events remain fully observable. Saves ~55 THB/unit and eliminates `AR-04` analog noise risk.
* **Source Citations:** `SDD Rev 0.1 (§5.1, AUD-03)`; `SyRS Rev 2.3 (CR-01, SYS-F-026, SYS-P-020, SYS-D-013–015, SYS-S-010)`.

---

### ADR-04: `PCB-01` Unregulated-Input Protection & Keyed Power Interlock

| Attribute | Value |
| ----- | ----- |
| **Unique ID / Status** | `ADR-04` · **Proposed** *(Define safe voltage envelope on `PCB-01`)* |
| **Decision Authority / Owner** | Hardware Engineer (`ST3`) |
| **Timestamps** | Created: `2026-12-02` · Approved: *Pending* · Modified: `2026-12-17` |
| **Linked Concerns & Aspects** | `AC-04`, `AC-07` · `ASP-02`, `ASP-06` |
| **Affected AD Elements** | `AE-01`, `AE-06`, `IIF-02`, `VW-03`, `VW-06` |
| **Relationships** | `forced by` `ADR-01`; `constrained by` `ADR-05` |

* **Statement of Decision:** Because `PCB-01` omits a main battery buck/boost regulator (delegating regulation to `PCB-02`), `PCB-01` shall enforce a **keyed polarized power header** strictly mating with `PCB-02` (or a regulated bench adapter) AND incorporate **on-board reverse-polarity + overvoltage protection (OVP eFuse/TVS/crowbar clamp)** plus explicit silkscreen warning (`REGULATED INPUT ONLY — USE PCB-02`).
* **Constraints & Assumptions:** Must protect the ESP32-S3, IMU, and motor drivers against accidental direct connection of a raw 2S/3S/4S battery or reversed bench leads in a multi-student laboratory (`SC-07`).
* **Alternatives Considered & Rejection Rationale:**
  1. *Unprotected standard 2-pin header on `PCB-01`:* **Rejected.** High likelihood of catastrophic board damage during student lab bring-up (`AR-03`).
  2. *Duplicate full DC-DC main regulator on `PCB-01`:* **Rejected.** Adds redundant BOM cost, heat, and PCB area already provided by `PCB-02`.
* **Rationale:** Low-cost keyed connectors + input protection clamp eliminate single-mistake board destruction while preserving the clean separation of power regulation onto `PCB-02`.
* **Consequences:** Input OVP threshold must be finalized immediately after `ADR-05` locks the `PCB-02` regulated bus voltage. Adds ~30–60 THB per `PCB-01`.
* **Source Citations:** `SAD Rev 1.0 (AC-04, AR-03, VW-06)`; `SyRS Rev 2.3 (SC-07, QC-01)`.

---

### ADR-05: `PCB-02` Smart Power Battery Topology, Parallel CC-CV Charger & Protection IC

| Attribute | Value |
| ----- | ----- |
| **Unique ID / Status** | `ADR-05` · **Open — Trade Study** *(Select 2S vs. 3S, output rail voltage, charger & BMS ICs)* |
| **Decision Authority / Owner** | Hardware Engineer (`ST3`) & Project Owner (`ST2`) |
| **Timestamps** | Created: `2026-12-02` · Approved: *Pending* · Modified: `2026-12-17` |
| **Linked Concerns & Aspects** | `AC-01`, `AC-04`, `AC-05` · `ASP-02`, `ASP-06`, `ASP-07` |
| **Affected AD Elements** | `AE-03`, `AE-11`, `IIF-02`, `IIF-03`, `IIF-11`, `VW-03`, `VW-06` |
| **Relationships** | `refines` `ADR-01`; `enables` `ADR-06`; `constrains` `ADR-04`; `influences` `ADR-09` |

* **Statement of Decision:** Realize `PCB-02` as a self-contained **Smart Power Module** combining: (1) a **removable 2S or 3S Li-ion (18650/21700) or LiFePO4 swappable battery pack**, (2) an **integrated CC-CV current-controlled charger IC** permitting multiple `PCB-02` modules to plug **in parallel** into a single shared lab DC power supply (`AE-11`), (3) **series-cell balancing**, (4) **autonomous hardware OVP/UVP/OTP/OCP protection FETs** (with NTC thermistor), (5) a **regulated DC-DC output stage** (e.g., 12 V or 8.4 V nominal), and (6) **I2C/SMBus BMS telemetry** to `PCB-01`.
* **Constraints & Assumptions:** Must deliver **≥ 30 min continuous runtime** (`CPP-04`), enable **≤ 120 s manual battery swap** (`CPP-05`), fit within ~1,100–1,500 THB per unit (`SC-06`), and comply with indoor lithium battery safety controls (`SC-07`).
* **Alternatives Considered & Rejection Rationale:**
  1. *Single-cell 1S Li-ion pack:* **Rejected.** Simplifies balancing, but boosting 3.7 V to motor voltage (9–12 V) incurs high boost currents, lower efficiency, and excessive thermal loss under load.
  2. *External standalone hobby balance chargers (no onboard charger on `PCB-02`):* **Rejected.** Requires 10 separate chargers or complex manual balance-lead juggling, failing the requirement for simple parallel plug-in charging from one shared lab DC supply (`BA §3.3.2`).
* **Rationale:** Integrating current-controlled CC-CV charging and hardware protection on every `PCB-02` allows safe, scalable parallel charging of a 10-robot fleet from one bench DC supply without risk of cross-pack current surges (`AR-02`).
* **Consequences:** Requires formal component trade study (2S vs. 3S cell count, buck vs. buck-boost charger IC, e.g., BQ25792 / IP2368 / MP2672 class + dedicated S-8254 / BQ76920 protection) and thermal verification of ≥ 2 modules charging in parallel (`MS-3` exit gate).
* **Source Citations:** `BA Rev 2.3 §3.3.2`; `SyRS Rev 2.3 (SC-07, CPP-04, CPP-05, SYS-S-009, SYS-S-018)`; `SAD Rev 1.0 (AR-02)`.

---

### ADR-06: Powered-Off Between-Experiment Battery Replacement Workflow (`CPP-05`)

| Attribute | Value |
| ----- | ----- |
| **Unique ID / Status** | `ADR-06` · **Accepted** |
| **Decision Authority / Owner** | Project Owner (`ST2`), Engineer (`ST3`), Lead Operator (`ST4`) |
| **Timestamps** | Created: `2026-12-02` · Approved: `2026-12-17` · Modified: `2026-12-17` |
| **Linked Concerns & Aspects** | `AC-05` · `ASP-03`, `ASP-06`, `ASP-07` |
| **Affected AD Elements** | `AE-02`, `AE-03`, `AE-11`, `VW-06`, `VW-07` |
| **Relationships** | `enabled by` `ADR-05`; `conflicts with` legacy wording in `StRS:STR-13` / `SyRS:SYS-D-023` (tracked as `INC-01`) |

* **Statement of Decision:** Execute battery replacement as a **powered-off between-experiment workflow**: when a low-battery alert fires, the operator stops the experiment (flushing onboard logs cleanly), powers off the robot, swaps the depleted battery pack on `PCB-02` for a charged pack from `AE-11` in **≤ 120 s** (`CPP-05`), and powers on to resume experimentation. All setup parameters and calibration data persist in **EEPROM / SPIFFS** from the setup phase.
* **Constraints & Assumptions:** Robots operate in bounded laboratory experimental runs (≥ 30 min endurance, `CPP-04`); mid-run hot-swap without stopping the robot is not required for lab research.
* **Alternatives Considered & Rejection Rationale:**
  1. *Live hot-swap with auxiliary UPS/supercapacitor hold-up rail:* **Rejected.** Adds significant BOM cost, PCB complexity, inrush-current switching hazards, and zero practical research value since robots must be stationary during physical battery handling (`SYS-S-011`).
* **Rationale:** Eliminates hot-swap electrical/safety hazards while easily meeting the ≤ 120 s turnaround target (`CPP-05`) and preserving all calibration/configuration state in non-volatile flash.
* **Consequences:** Creates tracked documentation inconsistency `INC-01` (`CM-07`): legacy volatile-state preservation wording in `StRS:STR-13` and `SyRS:SYS-D-023` must be simplified in Rev 2.4. Requires clean log-flush routine on experiment stop (`AR-06`, `SYS-D-018`).
* **Source Citations:** `SyRS Rev 2.3 (CPP-05, SYS-S-011, SYS-D-018, SYS-D-023)`; `SAD Rev 1.0 §5.1 (INC-01)`.

---

### ADR-07: ESP32 2.4 GHz Radio Coexistence Strategy (`Wi-Fi` + `BLE` + `ESP-NOW`)

| Attribute | Value |
| ----- | ----- |
| **Unique ID / Status** | `ADR-07` · **Proposed** *(Benchmark 10-robot 10 Hz throughput & latency)* |
| **Decision Authority / Owner** | Firmware & Comms Engineer (`ST3`) |
| **Timestamps** | Created: `2026-12-02` · Approved: *Pending* · Modified: `2026-12-17` |
| **Linked Concerns & Aspects** | `AC-03`, `AC-08` · `ASP-03`, `ASP-05` |
| **Affected AD Elements** | `AE-02`, `AE-07`, `AE-08`, `IIF-07`, `IIF-08`, `IIF-09`, `VW-04`, `VW-05` |
| **Relationships** | `triggered by` `ADR-02`; `is compatible with` `ADR-08` |

* **Statement of Decision:** Support **Web BLE** (Tier 2 mobile/web control) alongside **Wi-Fi and ESP-NOW** (Tier 3 high-level API & peer-to-peer multi-agent links) on the single ESP32-S3 radio by enabling the **ESP-IDF Software Coexistence Manager** AND enforcing **explicit operating-mode radio profiles**:
  * *Manual / Setup Mode:* **BLE Priority** (low-latency Web BLE GATT teleoperation).
  * *Single-Agent Mode:* **Balanced Wi-Fi + BLE Coexistence**.
  * *Full-Fleet Mode (≥ 10 robots):* **Wi-Fi / ESP-NOW Priority** (BLE advertising/polling throttled or paused unless operator triggers local override), backed by lossless onboard flash/SD telemetry logging (`AE-10`).
* **Constraints & Assumptions:** ESP32-S3 has one shared 2.4 GHz RF transceiver/antenna. Full-fleet runs require ≥ 10 active robots communicating at ≥ 10 Hz across a 30 m lab arena (`CPP-01`, `CPP-06`, `CPP-08`).
* **Alternatives Considered & Rejection Rationale:**
  1. *Unthrottled simultaneous Wi-Fi + BLE + ESP-NOW in all modes:* **Rejected.** Causes severe time-division contention, telemetry jitter, and packet loss at ≥ 10 robots (`AR-01`).
  2. *Add a second dedicated RF transceiver IC (e.g., separate nRF52 or Sub-GHz radio):* **Rejected.** Increases BOM cost, antenna tuning complexity, and firmware maintenance.
* **Rationale:** Mode-aware radio profiling delivers zero-install Web BLE convenience during manual testing while dedicating maximum airtime to ESP-NOW/Wi-Fi during 10-robot fleet experiments.
* **Consequences:** Operators cannot expect high-rate Web BLE streaming simultaneously during peak 10-robot ESP-NOW bursts; fleet monitoring in Full-Fleet Mode is routed through the Fleet Host (`AE-09`). Requires empirical 10-robot packet-delivery test (`MS-5` exit gate).
* **Source Citations:** Espressif ESP-IDF RF Coexistence Guide; `SyRS Rev 2.3 (CPP-01, CPP-06–08)`; `SAD Rev 1.0 (AR-01)`.

---

### ADR-08: Standardized `PCB-03` Navigation Hat & `PCB-04` AUX / Future SBC Expansion Bus (`ICD-STACK`)

| Attribute | Value |
| ----- | ----- |
| **Unique ID / Status** | `ADR-08` · **Proposed** *(Freeze pinout & AUX power budget in `ICD-STACK` before `PCB-01` layout)* |
| **Decision Authority / Owner** | Hardware Engineer (`ST3`) & Lab Advisor (`ST1`) |
| **Timestamps** | Created: `2026-12-02` · Approved: *Pending* · Modified: `2026-12-17` |
| **Linked Concerns & Aspects** | `AC-01`, `AC-02`, `AC-07` · `ASP-02`, `ASP-05`, `ASP-07` |
| **Affected AD Elements** | `AE-01`, `AE-04`, `AE-05`, `IIF-05`, `IIF-06`, `VW-03`, `VW-05` |
| **Relationships** | `enabled by` `ADR-01`; `constrained by` `ADR-02`; `is compatible with` `ADR-07` |

* **Statement of Decision:** Define a **unified, keyed mechanical & electrical stack interface (`ICD-STACK`)** on `PCB-01` comprising:
  1. **`PCB-03` Navigation Hat Header (`IIF-05`):** Regulated 3.3 V / 5 V, GND, SPI, I2C, UART, and interrupt/sync GPIOs for interchangeable **Overhead Projector**, **UWB**, or **OptiTrack** hats.
  2. **`PCB-04` AUX Expansion Header (`IIF-06`):** Fused high-current power rail (sized to feed an optional 5 V / 3 A SBC buck regulator), **high-speed UART (≥ 1 Mbps) / USB**, SPI, I2C, GPIOs, and passthrough access to `PCB-01`'s 2× DC on/off & 2× RC servo channels, enabling a future **plug-in Companion SBC** (Raspberry Pi / Orange Pi / Jetson) using the same `ICD-API` protocol.
  3. **Mechanical Retention:** Standardized M3 brass standoff grid and shrouded/keyed headers to prevent pin misalignment (`AR-05`).
* **Constraints & Assumptions:** Must support ≤ 4 h new localization/sensor integration (`CPP-09`) and ≤ 15 min module replacement (`CPP-10`) using lab-solderable standard headers (`SC-05`).
* **Alternatives Considered & Rejection Rationale:**
  1. *Ad-hoc point-to-point jumper harnesses per sensor:* **Rejected.** Prone to wiring errors, intermittent contacts, and slow reconfiguration across student cohorts.
  2. *Hard-wire a Companion SBC onto all 10 base boards:* **Rejected.** Fails `SC-06` (100,000 THB cap; see `ADR-01`).
* **Rationale:** Locking `ICD-STACK` before `PCB-01` layout future-proofs the entire 10-robot fleet for both localization research (`PCB-03`) and future edge-AI/ROS 2 upgrades (`PCB-04`) at near-zero marginal cost.
* **Consequences:** `ICD-STACK` pinout becomes an immutable contract across future board revisions; any subsequent change requires a formal ADR revision and adapter board.
* **Source Citations:** `SyRS Rev 2.3 (STR-05, STR-07, CPP-09, CPP-10, SYS-IF-012–014)`; `SAD Rev 1.0 (AR-05)`.

---

### ADR-09: Independent Hardware E-Stop Motor-Power Cutoff (`AE-06`, ≤ 100 ms)

| Attribute | Value |
| ----- | ----- |
| **Unique ID / Status** | `ADR-09` · **Proposed** *(Verify ≤ 100 ms cutoff on oscilloscope)* |
| **Decision Authority / Owner** | Hardware Engineer (`ST3`) & Lead Operator (`ST4`) |
| **Timestamps** | Created: `2026-12-02` · Approved: *Pending* · Modified: `2026-12-17` |
| **Linked Concerns & Aspects** | `AC-04` · `ASP-03`, `ASP-06` |
| **Affected AD Elements** | `AE-01`, `AE-06`, `IIF-04`, `VW-06` |
| **Relationships** | `influenced by` `ADR-05`; `is compatible with` `ADR-03` |

* **Statement of Decision:** Implement a **dedicated high-side P-MOSFET / load-switch cutoff** on the `PCB-01` motor power rail (`IIF-04`) driven by a hardware-AND gate combining the **physical E-stop switch** and the **ESP32-S3 safety-watchdog enable pin**, physically disconnecting motor and DC-channel power in **≤ 100 ms** while keeping the ESP32-S3 logic rail, LEDs, and diagnostic telemetry powered.
* **Constraints & Assumptions:** Must satisfy `STR-29` / `SYS-P-019` (≤ 100 ms motor power cut), prevent unauthorized auto-restart upon E-stop release (`SYS-S-002`), and operate even if ESP32 firmware hangs.
* **Alternatives Considered & Rejection Rationale:**
  1. *Software-only PWM zeroing via ESP32 firmware:* **Rejected.** Non-compliant with `STR-29` / `SYS-S-001`; fails if firmware deadlocks or a motor driver logic pin latches high.
  2. *Cut total robot power (including ESP32 logic):* **Rejected.** Immediately kills fault telemetry, remote E-stop execution confirmation (`SYS-S-003`), and onboard log flushing (`SYS-D-018`).
* **Rationale:** Splitting the regulated input into an always-on logic rail and a hardware-gated motor rail achieves deterministic ≤ 100 ms physical motion cutoff while preserving full diagnostic visibility.
* **Consequences:** Requires explicit hardware-latched or firmware-verified reset sequence (`SYS-S-002`) before re-energizing motors. Oscilloscope cutoff timing test is a mandatory `MS-1` exit gate.
* **Source Citations:** `SyRS Rev 2.3 (STR-29, SYS-S-001–005, SYS-P-019)`; `SAD Rev 1.0 (VW-06)`.

---

### ADR-10: Purpose-Built ISO/IEC/IEEE 42010:2022 Viewpoint Set & Git/Markdown ADL

| Attribute | Value |
| ----- | ----- |
| **Unique ID / Status** | `ADR-10` · **Accepted** |
| **Decision Authority / Owner** | Lab Advisor (`ST1`) & Lead Systems Engineer (`ST3`) |
| **Timestamps** | Created: `2026-12-17` · Approved: `2026-12-17` · Modified: `2026-12-17` |
| **Linked Concerns & Aspects** | `AC-01`, `AC-07`, `AC-08` · `ASP-07` |
| **Affected AD Elements** | `SAD`, `ADR`, `VP-01`–`VP-07`, `MK-01`–`MK-08`, `LEG-01`–`LEG-03` |
| **Relationships** | `is compatible with` `ADR-01`; governs documentation structure of all AD elements |

* **Statement of Decision:** Express the MARS Architecture Description (`DOC-04 / SAD`) and Architecture Decision Records (`DOC-05 / ADR`) using a **purpose-built 7-viewpoint set (`VP-01`–`VP-07`)** conforming directly to **ISO/IEC/IEEE 42010:2022 Clauses 6 and 8** (with no heavy enterprise ADF), authored in **Git-versioned GitHub-Flavored Markdown** with tabular metamodels (`MK-01`–`MK-08`) and ASCII block diagrams, automatically compiled to interactive HTML and A4 PDFs via `scripts/build_site.py`.
* **Constraints & Assumptions:** Academic robotics laboratory with zero budget for commercial MBSE licenses (`SC-02`, `SC-06`) and recurring student cohort turnover (`DSN-16`).
* **Alternatives Considered & Rejection Rationale:**
  1. *Enterprise ADF (DoDAF / UAF / TOGAF) in Cameo/Enterprise Architect:* **Rejected.** Prohibitive licensing cost, steep learning curve for incoming graduate students, and binary/XML model files that impede lightweight Git diffing and web publishing.
  2. *Informal ad-hoc wiki pages without ISO 42010 viewpoints or correspondences:* **Rejected.** Leads to undocumented trade-offs, broken traceability to `SyRS`, and knowledge loss across student cohorts (`DSN-16`).
* **Rationale:** ISO/IEC/IEEE 42010:2022 explicitly permits custom viewpoint sets without an ADF (§7.1) and informal/text-based model kinds (§6.1 Note 2 & 4). Git/Markdown + automated web/PDF publishing provides rigorous traceability, zero tool cost, and effortless onboarding for `ST1`–`ST5`.
* **Consequences:** Complex electrical schematics and mechanical CAD remain in KiCad and lab CAD tools, linked into the AD via `AE-12` and `DOC-INFO` rather than embedded in a unified MBSE repository.
* **Source Citations:** `ISO/IEC/IEEE 42010:2022 (§6.1, §6.10.2, §7.1, §8.1–8.2)`; `StRS Rev 2.3 (DSN-16, SC-02)`.

---

## 4. Rationale for AD Limitations, Viewpoints & ADF/ADL Selection (ISO 42010 §6.10.2)

To satisfy **ISO/IEC/IEEE 42010:2022 Clause 6.10.2**, rationale is consolidated across all four required categories:

1. **Rationale for Each Architecture Viewpoint Selected (`VP-01`–`VP-07`):** Documented per-viewpoint in `DOC-04 / SAD §3.1` (each viewpoint maps to a cohesive subset of perspectives `SP-*`, concerns `AC-*`, and aspects `ASP-*` with explicit out-of-scope boundaries to prevent misuse).
2. **Rationale for ADF & ADL Selection:** Documented in `DOC-04 / SAD §1.6` and formalized in **`ADR-10`** above.
3. **Rationale & Evidence of Alternatives for Essential Architecture Decisions:** Documented in `DOC-04 / SAD §6.1` (weighted trade study `ARCH-1`–`ARCH-4`) and in **`ADR-01`–`ADR-10`** above (including rejected alternatives and rejection rationale per §6.10.1).
4. **Rationale for AD Limitations:**
   * *Deferred Detailed Circuit & Part-Number Values (`ADR-03`, `ADR-05`):* Intentionally left open at Rev 1.0 Working Draft so hardware engineers can complete Revision A bench trade studies (shunt amplifier SNR, 2S vs. 3S thermal/endurance test) before committing 10-robot procurement funds (`SC-06`).
   * *Non-MBSE Tooling (`SC-02`):* Documented in `ADR-10` — avoids commercial license costs and preserves universal Git/Web/PDF accessibility across laboratory cohorts.

---

**End of Architecture Decision Records (ADR) — Revision 1.0 (Working Draft)**
