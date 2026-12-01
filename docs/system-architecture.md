# System Architecture Definition Process Worksheet

**System:** Mobile Robot Platform for Multi-Agent Robotic System Research  
**Organization:** BRAIN Robotics Laboratory, School of Information Science and Technology (IST), VISTEC  
**Document Status:** Initial Draft  
**Revision:** 0.1

---

## 1. General

### 1.1 Purpose

The purpose of the System Architecture Definition Process (ISO/IEC/IEEE 15288:2023, Clause 6.4.4) is to generate system architecture alternatives, select one or more alternatives that frame stakeholder concerns and meet system requirements, and express the selected architecture in a set of consistent views and models.

This worksheet translates the **System Requirements Specification (SyRS), Revision 2.3**, **Stakeholder Needs and Requirements Definition Process Worksheet (StRS), Revision 2.3**, and **Business Analysis Process Worksheet (BA), Revision 2.3** (which selected `ASC3` — Modular and Extensible Robotic Architecture) into a concrete **three-tier control architecture** and **modular stacked PCB hardware architecture** for the Mobile Robot Platform for Multi-Agent Robotic System (MARS) Research:

1. **Microcontroller Level (Embedded Electronics & Firmware):** Main firmware running on an ESP32-based modular PCB stack (`PCB-01` Base Module, `PCB-02` Smart Power Module, `PCB-03` High-Level Navigation Hat, plus reserved `PCB-04` AUX Module slot).
2. **Mobile Phone & Web App Level (Basic Operator Control):** Browser-based web application on mobile phones or laptops communicating directly with the robot over **Web BLE** (Web Bluetooth) for basic teleoperation, status monitoring, and quick testing.
3. **High-Level Control API Level (Research & Fleet Control):** Programmatic API utilizing the **ESP32 integrated radio interfaces — Wi-Fi, Bluetooth/BLE, and ESP-NOW** — for high-level autonomy, multi-agent coordination, and research experimentation.

The current development phase focuses on designing, fabricating, and validating the **three core PCBs** (`PCB-01`, `PCB-02`, `PCB-03`) while defining a standardized expansion bus for future `PCB-04` AUX modules — including an optional **plug-in Companion Single-Board Computer (SBC)** (e.g., Raspberry Pi / Orange Pi / Jetson-class) for future onboard Linux/ROS 2, vision, or edge-AI workloads without redesigning the base platform.

### 1.2 Outcomes

In alignment with ISO/IEC/IEEE 15288:2023 Clause 6.4.4.2, the expected outcomes of this process are:

1. **Stakeholder Concerns Addressed:** Architecture-significant stakeholder concerns (`AC-01`–`AC-08`), constraints (`SC-01`–`SC-07`), quality characteristics (`QC-01`–`QC-11`), and performance targets (`CPP-01`–`CPP-10`) are framed by the architecture.
2. **Architecture Viewpoints and Views Developed:** Consistent viewpoints (`VP-01`–`VP-07`) and views describe the 3-tier control stack and 3+1 modular PCB hardware stack.
3. **Context, Boundaries, and External Interfaces Defined:** External entities (`EE-01`–`EE-11`) and interfaces (`IF-01`–`IF-08`) are refined into concrete hardware, Web BLE, Wi-Fi/ESP-NOW, parallel DC charging, and navigation-hat boundaries.
4. **Architectural Entities and Relationships Defined:** Logical and physical architectural entities (`AE-01`–`AE-12`) and internal inter-board/software interfaces (`IIF-01`–`IIF-12`) are defined.
5. **Allocation Defined:** System functions (`SF-01`–`SF-28`), system requirements (`SYS-*`), constraints, and quality characteristics are allocated to architectural entities.
6. **Candidate Architectures Assessed and Rationale Recorded:** Candidate architectures (`ARCH-1`–`ARCH-4`) are evaluated against defined criteria (`AEC-01`–`AEC-08`), and Architecture Decision Records (`ADR-01`–`ADR-08`) with trade-offs and risks (`AR-01`–`AR-06`) are documented.
7. **Enabling Systems Available:** Laboratory CAD, KiCad PCB EDA, ESP-IDF/Arduino/PlatformIO, Web BLE tooling, and Git/Markdown publishing tools are identified.
8. **Bidirectional Traceability Established:** Traceability is maintained across `BA (ASC3)` → `StRS (STR, CPM)` → `SyRS (SE, SF, SYS, CPP)` → `SAD (AC, AE, IIF, ADR)`.

### 1.3 Reference Documents

* **ISO/IEC/IEEE 15288:2023** — *Systems and software engineering — System life cycle processes* (Clause 6.4.4 Architecture Definition, Clause 4.3 & Annex A Tailoring).
* **ISO/IEC/IEEE 42010:2022** — *Software, systems and enterprise — Architecture description* (viewpoints, views, concerns, and architecture rationale).
* **DOC-01 / BA:** *Business Analysis Process Worksheet*, Revision 2.3 (Working Draft).
* **DOC-02 / StRS:** *Stakeholder Needs and Requirements Definition Process Worksheet*, Revision 2.3 (Working Draft).
* **DOC-03 / SyRS:** *System Requirements Specification (SyRS)*, Revision 2.3 (Working Draft).

---

## 2. Activities

### 2.1 Prepare for Architecture Definition (Clause 6.4.4.3 a)

#### 2.1.1 Architecture Drivers and Baseline Inputs

| Driver Category | Reference IDs | Key Architectural Implications |
| ----- | ----- | ----- |
| Preferred Solution Class | `ASC3` (BA §3.4.4) | Modular, extensible architecture realized as a 3-board core PCB stack (`PCB-01` Base, `PCB-02` Smart Power, `PCB-03` Nav Hat) + `PCB-04` AUX expansion bus. |
| Initial Fleet & Budget Cap | `SC-06`, `STR-06`, `STR-20`, `CPP-01`, `SYS-C-001` | **≥ 10 active robots** + shared charging/positioning/networking infrastructure within **≤ 100,000 THB** total. An ESP32-centered PCB stack + shared parallel DC charging supply fits comfortably within budget (~4,500–6,500 THB/robot). |
| Multi-Tier Control & Comms | `STR-08`, `STR-12`, `STR-19`, `STR-32`, `CPP-06`–`CPP-08` | Direct mobile/web operator control over **Web BLE**; high-level research/fleet API over **ESP32 Wi-Fi, BLE, and ESP-NOW** supporting ≥ 10 Hz telemetry across a 30 m lab area. |
| Sensing & Actuation on Base | `STR-14`, `CPP-02`, `CPP-03`, `CR-01` | Base PCB integrates **IMU**, **motor drivers with motor-current sensing (for torque prediction)**, **input voltage & current monitoring**, **2× ON/OFF DC channels**, and **2× RC servo channels**. |
| Smart Power & Parallel Charging | `STR-10`, `STR-13`, `CPP-04`, `CPP-05`, `SC-07`, `CR-02` | Dedicated **Smart Power Module (`PCB-02`)** provides regulated supply voltage, **swappable battery**, **integrated current-controlled charger** (allowing parallel connection to a shared lab DC supply), **series-cell balancing**, and hardware **OVP/UVP/OTP/OCP** safety protection. |
| Modular Research Localization | `STR-05`, `STR-07`, `CPP-09`, `IF-08`, `CR-04` | Interchangeable **Navigation Hat (`PCB-03`)** adapts the same robot base to **overhead projector navigation**, **UWB**, **OptiTrack**, or future localization sensors within ≤ 4 hours (`CPP-09`). |
| Lab Manufacturability & Safety | `SC-02`–`SC-05`, `SC-07`, `STR-29`, `CPP-10` | 2-layer / 4-layer commercial PCBs (e.g., JLCPCB), 3D-printed/laser-cut chassis, ≤ 15 min module swap (`CPP-10`), hardware E-stop cutting motor power in ≤ 100 ms (`STR-29`). |

#### 2.1.2 Stakeholder Architecture Concerns

| ID | Architecture Concern | Primary Stakeholders | Related SyRS / StRS Drivers |
| ----- | ----- | ----- | ----- |
| AC-01 | **Affordability at 10-Robot Scale:** Keeping 10 modular robots, 3-board PCB sets, swappable batteries, and shared DC charging/localization infrastructure well within 100,000 THB. | `ST2` (Project Owner), `ST1` (Lab Advisor) | `SC-06`, `STR-06`, `SYS-C-001`, `CPP-01` |
| AC-02 | **Modular 3+1 PCB Stack & Sensor Swap:** Clean mechanical/electrical separation between Base (`PCB-01`), Smart Power (`PCB-02`), Navigation Hat (`PCB-03`), and future AUX (`PCB-04`) so new sensors/actuators integrate without redesigning the base board. | `ST1`, `ST3` (Engineer), `ST5` (Collaborator) | `QC-08`, `STR-05`, `STR-07`, `CPP-09`, `CPP-10` |
| AC-03 | **Multi-Modal Wireless Control & Scalability:** Seamless support for mobile/web **Web BLE** basic control alongside **Wi-Fi / BLE / ESP-NOW** high-level APIs for ≥ 10-robot multi-agent coordination. | `ST1`, `ST3`, `ST4` (Operator) | `QC-04`, `QC-09`, `CR-03`, `CR-05`, `CPP-01`, `CPP-06`–`CPP-08` |
| AC-04 | **Battery Safety, Parallel Charging & Unregulated-Input Caution:** Ensuring `PCB-02` enforces per-cell OVP/UVP/OTP/OCP, controlled charging current, and cell balancing when plugged in parallel, while preventing unsafe unregulated battery connection to `PCB-01` when `PCB-02` is absent. | `ST4`, `ST3`, `ST2` | `SC-07`, `QC-01`, `CR-02`, `CR-08`, `STR-10`, `STR-29` |
| AC-05 | **Continuous Lab Operations & Quick Battery Replacement:** Supporting ≥ 30 min runtime (`CPP-04`) and ≤ 120 s manual battery replacement (`CPP-05`) on `PCB-02` so operators can stop an experiment, replace a depleted battery with a charged pack, and immediately start the next experiment without waiting to recharge. | `ST4`, `ST2` | `QC-03`, `QC-05`, `CR-02`, `CR-10`, `CPP-04`, `CPP-05` |
| AC-06 | **Onboard Sensing, Torque Estimation & Research Data Integrity:** Accurate real-time sensing of input V/I, motor current (for torque prediction), and IMU data at ≥ 10 Hz with reliable logging and version-tagged firmware. | `ST1`, `ST3`, `ST5` | `QC-06`, `QC-10`, `CR-06`, `CR-09`, `STR-14`, `STR-15`, `STR-21` |
| AC-07 | **In-House PCB Assembly & Maintainability:** Designing `PCB-01`, `PCB-02`, `PCB-03` as standard 2/4-layer boards compatible with rapid PCB fabrication (`SC-04`) and VISTEC lab soldering/3D-printing/laser-cutting (`SC-02`, `SC-03`, `SC-05`). | `ST3`, `ST4` | `SC-02`–`SC-05`, `QC-07`, `CR-07`, `CPP-10` |
| AC-08 | **Zero-Friction Operator Experience:** Enabling any operator or collaborator to connect from a mobile phone or laptop browser via **Web BLE** for instant control and diagnostics without installing native apps. | `ST4`, `ST5` | `QC-11`, `STR-08`, `STR-18`, `STR-19`, `STR-28`, `STR-32` |

#### 2.1.3 Architecture Definition Strategy & Enabling Tools

* **Tailored Strategy (ISO 15288 Clause 4.3 & Annex A):** Apply a lightweight, hardware-first modular architecture approach tailored for an academic robotics prototype. This phase prioritizes locking down the **3-board PCB architecture (`PCB-01`–`PCB-03`)**, inter-board connector standard (`PCB-04` ready), Web BLE GATT profile, and ESP32 Radio API before full-fleet batch fabrication.
* **Enabling Systems and Services:**
  * *Electronics & PCB EDA:* KiCad (2/4-layer PCB layout, schematic capture, BoM export for JLCPCB/rapid fabrication).
  * *Embedded Firmware & Radio:* ESP-IDF / PlatformIO / Arduino-ESP32 for `PCB-01` main firmware (Wi-Fi, BLE, ESP-NOW).
  * *Web App & High-Level API:* HTML5/JS Web Bluetooth (Web BLE) mobile/desktop app + Python/ROS 2 bridge library for high-level Wi-Fi/ESP-NOW control.
  * *Mechanical & Documentation:* Lab CAD (SolidWorks/Fusion 360/FreeCAD), Git/GitHub repository, and automated Markdown-to-Web/PDF publishing (`scripts/build_site.py`).

---

### 2.2 Develop Architecture Viewpoints (Clause 6.4.4.3 b)

Seven viewpoints (aligned with ISO/IEC/IEEE 42010) are defined to address `AC-01`–`AC-08`:

| Viewpoint ID | Viewpoint Name | Concerns Addressed | Model Kinds / Representations | Target Stakeholders |
| ----- | ----- | ----- | ----- | ----- |
| VP-01 | **Context & System Boundary Viewpoint** | `AC-03`, `AC-07`, `AC-08` | System context table, 3-tier boundary (MCU / Web BLE App / High-Level Radio API), external interfaces (`IF-01`–`IF-08`). | `ST1`, `ST2`, `ST3`, `ST4`, `ST5` |
| VP-02 | **Functional & Logical Decomposition Viewpoint** | `AC-02`, `AC-03`, `AC-06` | Architectural entities (`AE-01`–`AE-12`), function-to-entity allocation (`SF-01`–`SF-28` → `AE-*`). | `ST1`, `ST3` |
| VP-03 | **Modular PCB & Hardware Stack Viewpoint** | `AC-01`, `AC-02`, `AC-07` | 3+1 PCB stack (`PCB-01` Base, `PCB-02` Smart Power, `PCB-03` Navigation Hat, `PCB-04` AUX), inter-board bus pinout, per-robot BOM envelope. | `ST2`, `ST3`, `ST4` |
| VP-04 | **Embedded Firmware, Web BLE & API Viewpoint** | `AC-02`, `AC-03`, `AC-06`, `AC-08` | 3-tier software stack: ESP32 main firmware (control, torque prediction, telemetry), Mobile/Web BLE App, and High-Level Radio API (Wi-Fi/BLE/ESP-NOW). | `ST1`, `ST3`, `ST5` |
| VP-05 | **Communication, Data & Interface Viewpoint** | `AC-03`, `AC-06` | Internal interface matrix (`IIF-01`–`IIF-12`), ESP32 radio coexistence (Wi-Fi / BLE / ESP-NOW), telemetry & logging pipeline. | `ST3`, `ST4`, `ST5` |
| VP-06 | **Smart Power, Parallel Charging & Safety Viewpoint** | `AC-04`, `AC-05` | `PCB-02` DC-DC regulation, parallel DC charging bus, per-cell balancing & OVP/UVP/OTP/OCP protection, unregulated-input interlock on `PCB-01`, ≤ 100 ms E-stop. | `ST2`, `ST3`, `ST4` |
| VP-07 | **Deployment & Fleet Operations Viewpoint** | `AC-01`, `AC-03`, `AC-05`, `AC-08` | Operational modes (Web BLE Manual, Single-Agent, Full-Fleet ≥ 10 robots), parallel charging rack workflow, swappable battery pool, Navigation Hat swapping. | `ST2`, `ST4` |

---

### 2.3 Develop Models and Views of Candidate Architectures (Clause 6.4.4.3 c)

#### 2.3.1 Three-Tier System Context & External Interface Refinement (`VP-01`)

The system is structured into **three operational tiers**:

1. **Tier 1 — Microcontroller Level (`PCB-01`–`PCB-03`):** Onboard ESP32 real-time firmware, motor control, torque estimation, IMU, smart power/charging, and modular navigation hat.
2. **Tier 2 — Mobile Phone & Web App Level:** Browser-based Web BLE interface for direct basic control, mode selection, and live diagnostics from smartphones or laptops.
3. **Tier 3 — High-Level Control API Level:** Research PC / fleet server / peer robots communicating via the ESP32 radio interfaces (**Wi-Fi**, **Bluetooth/BLE**, and **ESP-NOW**).

| External Interface | External Entity | Primary Architectural Endpoint(s) | Architectural Channel / Medium |
| ----- | ----- | ----- | ----- |
| `IF-01` User Interface | `EE-01`–`EE-05` | `AE-08` (Mobile/Web BLE App), `AE-06` (Safety & E-Stop) | Mobile phone / laptop browser via **Web BLE** for basic control & telemetry; desktop Fleet GUI via Wi-Fi API; physical robot E-stop & LED/buzzer indicators. |
| `IF-02` Physical Interface | `EE-06` (Operating Env.) | `AE-01` (`PCB-01` Base & Chassis), `AE-04` (`PCB-03` Nav Hat), `AE-05` (`PCB-04` AUX) | Drive wheels/floor contact, chassis safety guards, 2× DC on/off actuator outputs, 2× RC servo outputs, and overhead/UWB/OptiTrack sensing. |
| `IF-03` Communication Interface | `EE-07` (Comm. Infra.) | `AE-07` (ESP32 Radio & API Layer), `AE-09` (Fleet Host) | **ESP32 integrated radios:** Wi-Fi (lab AP for high-level API & telemetry), BLE (Web BLE mobile/web app), and **ESP-NOW** (low-latency peer-to-peer multi-robot links). |
| `IF-04` Power Interface | `EE-08` (Lab AC Power) | `AE-11` (Shared Parallel DC Supply) | Lab AC mains converted by a single regulated lab DC power supply feeding a **parallel DC charging bus**. |
| `IF-05` Charging Interface | `EE-09` (Charging/Swap) | `AE-03` (`PCB-02` Smart Power Module) | Parallel DC input jack on each `PCB-02` (each module regulates its own charge current & cell balance) + keyed removable battery holder/pack for quick swap. |
| `IF-06` Dev & Testing Interface | `EE-10` (Lab Facilities) | `AE-02` (`PCB-01` ESP32), `AE-12` (Config & Maint.) | USB-C serial/JTAG flashing & debugging port on `PCB-01`, bench test points, KiCad/JLCPCB 2/4-layer PCB manufacturing files, 3D-printed/laser-cut fixtures. |
| `IF-07` Collaboration Interface | `EE-05` (Collaborator) | `AE-07` (High-Level Radio API), `AE-05` (`PCB-04` AUX), `AE-12` | Documented High-Level Control API (Python/C++/ROS 2 bridge over Wi-Fi/BLE/ESP-NOW), Web BLE GATT spec, and open `PCB-03`/`PCB-04` pinout spec. |
| `IF-08` External Positioning Interface | `EE-11` (Positioning Infra.) | `AE-04` (`PCB-03` Navigation Hat), `AE-07` (ESP32 Radio) | Task-specific `PCB-03` hat interfacing with **overhead projector patterns**, **UWB anchors**, or **OptiTrack** motion-capture pose streams. |

#### 2.3.2 Modular PCB Stack & Architectural Entities (`VP-02` & `VP-03`)

The hardware is partitioned into **3 core PCBs (`PCB-01`, `PCB-02`, `PCB-03`) + 1 reserved expansion slot (`PCB-04` AUX)**, mapped together with software and offboard subsystems into **12 Architectural Entities (`AE-01`–`AE-12`)**:

| Entity ID | Architectural Entity | Tier / Hardware Board | Parent SyRS SE | Architectural Responsibilities |
| ----- | ----- | :---: | :---: | ----- |
| AE-01 | **Base Module Hardware & Mobility (`PCB-01`)** | Tier 1 · `PCB-01` | `SE-01`, `SE-03` | Modular chassis, motors/encoders, **motor driver(s)**, **motor current sensing (torque prediction)**, **input voltage & current monitor**, **onboard IMU**, **2× switched ON/OFF DC channels**, **2× RC servo PWM channels**, and inter-module stack headers. *Contains no main power regulator — requires `PCB-02` (or regulated bench supply) for regulated operation; raw battery input is unregulated.* |
| AE-02 | **ESP32 MCU & Main Robot Firmware (`PCB-01`)** | Tier 1 · `PCB-01` | `SE-01`, `SE-02`, `SE-05` | Runs the primary onboard firmware on the **ESP32**: closed-loop motor velocity/position control, **real-time torque estimation from motor current**, IMU fusion, input V/I reporting, 2× DC + 2× servo actuation, mode state machine, setup-phase configuration & calibration persistence in **EEPROM / SPIFFS**, and module bus management. |
| AE-03 | **Smart Power Module (`PCB-02`)** | Tier 1 · `PCB-02` | `SE-01`, `SE-06`, `SE-09` | **Smart battery pack with stable regulated DC-DC supply voltage** for the stack; **swappable battery** design enabling quick between-experiment replacement without waiting to recharge; **integrated current-controlled charger** allowing multiple modules to plug **in parallel** into one DC power supply; **series-cell balancer** (if multi-cell); hardware **OVP, UVP, OTP, and OCP** protection per cell; battery telemetry reporting (V, I, SoC, temp, faults) to `PCB-01`. |
| AE-04 | **High-Level Navigation Hat (`PCB-03`)** | Tier 1 · `PCB-03` | `SE-01`, `SE-03`, `SE-05` | Interchangeable top **"hat" PCB** providing research-task-specific localization/navigation sensing: supports interchangeable variants for **overhead projector navigation** (optical sensors), **UWB** ranging, **OptiTrack** motion-capture integration, or other research sensors over the standardized `PCB-01` hat interface. |
| AE-05 | **AUX Expansion Module Slot (`PCB-04` — Future, SBC-Ready)** | Tier 1 · `PCB-04` *(Future)* | `SE-01`, `SE-03` | Reserved standardized mechanical and electrical expansion slot for future modules, explicitly supporting a **plug-in Companion SBC module** (e.g., Raspberry Pi / Orange Pi / Jetson for onboard ROS 2, SLAM, or vision) as well as custom grippers, sensors, or cooperative linkages. Connects via high-speed UART/USB/SPI + regulated power bus while the ESP32 (`PCB-01`) remains the real-time low-level controller. |
| AE-06 | **Safety, E-Stop & Diagnostics Subsystem** | Cross-Cut (`PCB-01`/`02`) | `SE-01`, `SE-09` | Hardware E-stop + software safety trip disconnecting motor power in **≤ 100 ms** (`STR-29`), `PCB-02` per-cell OVP/UVP/OTP/OCP cutoff, unregulated-input caution/interlock on `PCB-01`, startup POST self-diagnostics (`STR-18`), and visual/audible fault alerts (≤ 500 ms, `STR-25`). |
| AE-07 | **ESP32 Radio & High-Level Control API** | Tier 3 · Onboard/SDK | `SE-02`, `SE-04` | Unified high-level control API built over the **ESP32 radio stack (Wi-Fi, Bluetooth/BLE, ESP-NOW)**: exposes velocity/waypoint/servo/DC-channel commands, torque/V/I/IMU/battery telemetry, and low-latency **ESP-NOW** peer-to-peer multi-agent messaging. |
| AE-08 | **Mobile Phone & Web App (`Web BLE`)** | Tier 2 · Browser App | `SE-08` | Zero-install responsive **Web App** (phone & desktop browser) communicating directly with `PCB-01` over **Web BLE** for basic manual joystick control, 2× DC channel & 2× servo toggles, mode switching, and live battery/V/I/torque/IMU readout. |
| AE-09 | **Fleet Coordination & Research Host** | Tier 3 · Offboard PC | `SE-04`, `SE-05`, `SE-06`, `SE-08` | Offboard lab workstation/server communicating with ≥ 10 robots via **Wi-Fi** or an **ESP-NOW USB gateway** for multi-agent mission execution, task allocation, external OptiTrack/projector pose relay (`IF-08`), fleet monitoring, and multi-operator control (`STR-32`). |
| AE-10 | **Research Data Acquisition & Logging** | Tier 1 + Tier 3 | `SE-07` | Synchronized acquisition and logging of input V/I, motor current & predicted torque, wheel encoders, IMU, battery BMS state, and navigation pose at ≥ 10 Hz (`CPP-06`) to onboard non-volatile storage (flash/microSD) and/or host CSV/MCAP logs (`STR-15`). |
| AE-11 | **Parallel DC Charging Bus & Spare Batteries** | Offboard Hardware | `SE-06`, `SE-09` | Shared lab DC power supply with a **parallel multi-tap charging harness/rail** supplying multiple `PCB-02` Smart Power Modules simultaneously (each module self-regulates charge current), plus a pool of swappable charged batteries (`CPP-05`). |
| AE-12 | **Configuration, Firmware & PCB Management** | Process / DevOps | `SE-09`, `SE-10` | Git-managed KiCad schematics/PCB Gerbers (`PCB-01`–`PCB-03`), version-tagged ESP32 firmware (`STR-21`), Web BLE app, High-Level API library, batch OTA/USB flashing for ≥ 10 robots, and complete BoM (`STR-03`, `STR-27`). |

#### 2.3.3 Internal Interfaces Definition (`VP-05`)

| Interface ID | Connected Entities | Interface Type | Signals / Data / Energy Exchanged | Key Architectural Constraints |
| ----- | ----- | :---: | ----- | ----- |
| IIF-01 | `AE-01` ↔ `AE-02` (`PCB-01` internal) | Electrical (On-PCB) | Motor driver PWM/DIR, motor current-sense analog/ADC (torque prediction), wheel encoder A/B pulses, IMU I2C/SPI, input V/I sense ADC, 2× DC MOSFET gate pins, 2× RC servo PWM pins. | Deterministic control & current-sampling loop on ESP32; low-noise analog routing for current shunts. |
| IIF-02 | `AE-03` (`PCB-02`) → `AE-01` (`PCB-01`) | Electrical (Power Bus) | **Regulated main supply voltage** from `PCB-02` DC-DC converter to `PCB-01` motor & logic rails (isolated motor rail gated by `AE-06` E-stop). | Keyed polarized connector; prevents reverse polarity & warns against raw unregulated battery plug-in. |
| IIF-03 | `AE-03` (`PCB-02`) ↔ `AE-02` (`PCB-01`) | Electrical (Data) | BMS & charger telemetry over I2C/SMBus/UART: per-cell voltages, pack current, temperature, SoC, charging/balancing state, OVP/UVP/OTP/OCP fault flags. | Polled ≥ 1–10 Hz for low-battery & thermal alerts (`STR-17`, `STR-25`). |
| IIF-04 | `AE-06` → `AE-01`, `AE-03` | Electrical (Safety) | Hardware E-stop loop + ESP32 safety-enable driving high-side motor-bus cutoff MOSFET/relay; `PCB-02` hardware protection FETs for OVP/UVP/OTP/OCP. | Motor power cut in **≤ 100 ms** (`STR-29`); logic/telemetry stays powered for diagnostics. |
| IIF-05 | `AE-04` (`PCB-03` Nav Hat) ↔ `AE-01`/`AE-02` | Mech / Elec / Bus | Standardized **Hat Header**: regulated 3.3 V / 5 V power + SPI + I2C + UART + interrupt/sync GPIOs + mechanical standoffs. | Supports overhead projector sensor board, UWB module, or OptiTrack interface with ≤ 4 h integration (`CPP-09`). |
| IIF-06 | `AE-05` (`PCB-04` AUX / Future SBC) ↔ `AE-01`/`AE-02` | Mech / Elec / Bus | Reserved **AUX Header**: fused high-current power rail (sized for optional SBC buck regulation, e.g., 5 V / 3 A) + high-speed UART (≥ 1 Mbps) / USB / SPI / I2C / GPIO + access to `PCB-01` 2× DC on/off & 2× RC servo channels. | Enables plug-in Companion SBC or custom payload without redesigning `PCB-01` (`STR-05`); uses same command/telemetry contract as `ICD-API`. |
| IIF-07 | `AE-02` (`PCB-01`) ↔ `AE-08` (Web BLE App) | Wireless (BLE GATT) | **Web BLE GATT Services:** Drive velocity/steering, 2× DC on/off & 2× servo commands, mode switch, E-stop; notifications for battery SoC, input V/I, predicted torque, IMU, faults. | Works directly in Chrome/Edge/Bluefy on mobile phones & laptops; low-latency manual teleop. |
| IIF-08 | `AE-02` ↔ `AE-07` ↔ `AE-09` (Wi-Fi / ESP-NOW) | Wireless (Wi-Fi / ESP-NOW) | **High-Level Control API:** Trajectory/velocity commands, peer-to-peer ESP-NOW state broadcast, ≥ 10 Hz telemetry uplink, external pose downlink, fleet E-stop. | Supports ≥ 10 active robots across 30 m lab (`CPP-01`, `CPP-06`, `CPP-08`); safe-stop on link timeout. |
| IIF-09 | `AE-07` ↔ `AE-07` (Robot-to-Robot) | Wireless (ESP-NOW) | Connectionless low-latency peer-to-peer coordination packets (position, velocity, task state, cooperative load sharing) directly between ESP32 nodes. | Bypasses Wi-Fi AP congestion for decentralized multi-agent experiments (`BO2`, `SF-08`, `SF-09`). |
| IIF-10 | `AE-02`, `AE-09` → `AE-10` (Data) | Software / Storage | Time-stamped telemetry packets (input V/I, motor current/torque, IMU, encoders, nav pose, battery health) logged to onboard flash/SD and host storage. | Guarantees research data capture even during transient RF drops (`STR-15`, `CPP-06`). |
| IIF-11 | `AE-11` (DC Supply) → `AE-03` (`PCB-02`) | Electrical (Parallel Charge) | Parallel DC charging bus voltage into each `PCB-02` onboard current-controlled charger + manual swap of removable battery cells/packs. | Multiple modules charge safely in parallel from one DC supply; manual battery swap ≤ 120 s (`CPP-05`). |
| IIF-12 | `AE-12` → `AE-02`, `AE-08`, `AE-09` | Software (DevOps) | Version-tagged ESP32 firmware binaries (OTA/USB), Web BLE app builds, High-Level API SDK releases, and KiCad PCB revision tags. | Ensures experiment reproducibility across ≥ 10 robots (`STR-21`). |

#### 2.3.4 Candidate System Architectures (`VP-03`, `VP-04`, `VP-05`, `VP-06`)

Four candidate architectures are evaluated under the selected `ASC3` (Modular & Extensible) paradigm:

| Candidate ID | Architecture Name | Hardware Partitioning | Operator & High-Level Control | Power & Charging Strategy | Est. Unit BOM (THB) | Est. 10-Robot + Infra Total (THB) | Key Characteristics |
| :---: | ----- | ----- | ----- | ----- | :---: | :---: | ----- |
| **ARCH-1** | **Modular 3-PCB ESP32 Stack + Web BLE + Multi-Radio API (Selected Baseline)** | **3 core PCBs** (`PCB-01` Base w/ ESP32, motor driver/current-torque sense, IMU, 2× DC, 2× Servo; `PCB-02` Smart Power; `PCB-03` Nav Hat for Projector/UWB/OptiTrack) + `PCB-04` AUX slot. | **Tier 2:** Mobile/Web App via **Web BLE**; **Tier 3:** High-Level API via **ESP32 Wi-Fi, BLE, ESP-NOW**. | `PCB-02` regulated DC-DC + swappable battery + **integrated current-controlled charger & balancer** for **parallel DC bus charging** + per-cell OVP/UVP/OTP/OCP. | ~4,500–6,200 | ~60,000–78,000 | **Best fit for current PCB phase & 100k THB cap:** ultra-modular, zero-install mobile Web BLE control, low-latency ESP-NOW multi-agent comms, parallel single-supply charging, and swappable research Nav Hats. |
| **ARCH-2** | **Monolithic Single-PCB ESP32 Robot** | All circuits (MCU, motor driver, IMU, power converter, charger, fixed sensors) integrated onto one single PCB. | ESP32 Wi-Fi/BLE. | Single non-modular onboard battery & charger. | ~3,800–5,000 | ~52,000–65,000 | Lowest PCB count, but **poor modularity**: changing battery/power stage or localization sensor requires respinning the entire board (weak `ASC3` / `CPP-09` / `CPP-10`). |
| **ARCH-3** | **Hybrid Linux SBC + RT-MCU Stack** | Dual compute (Raspberry Pi / Orange Pi SBC + STM32 MCU) + custom power/sensor boards. | ROS 2 over Wi-Fi (no simple zero-install Web BLE phone control). | Higher power draw (~8–15 W idle); longer OS shutdown/reboot cycle during battery replacement & harder to meet 30 min runtime. | ~7,500–9,500 | ~92,000–115,000 | Strong onboard Linux compute, but **tight/at-risk on 100k THB budget**, higher power consumption, and unnecessary complexity for this PCB-focused phase (can be added later via `PCB-04` AUX if needed). |
| **ARCH-4** | **Commercial Robot Base + Custom Hat** | Commercial base (e.g., TurtleBot3 / Pololu) + custom sensor/power deck. | Vendor firmware + ROS 2 wrapper. | Vendor-specific battery & individual chargers. | ~10,000–25,000 | ~120,000–270,000 | **Violates `SC-06` (100,000 THB cap)** and lacks full hardware/BoM ownership (`STR-03`) and custom motor-current torque monitoring. |

#### 2.3.5 Functional & Requirement Allocation (`VP-02`)

| Architectural Entity | Allocated SyRS System Functions (SF-*) | Allocated SyRS Requirement Categories (SYS-*) | Related CPP Targets |
| ----- | ----- | ----- | ----- |
| `AE-01` Base Module PCB & Mobility (`PCB-01`) | `SF-03`, `SF-07`, `SF-15`, `SF-18`, `SF-22` | `SYS-F-006`, `SYS-P-006`–`SYS-P-011`, `SYS-PE-*`, `SYS-M-001`–`SYS-M-011` | `CPP-02`, `CPP-03`, `CPP-10` |
| `AE-02` ESP32 MCU & Main Firmware (`PCB-01`) | `SF-01`, `SF-04`–`SF-07`, `SF-18`, `SF-23`, `SF-27` | `SYS-F-001`–`SYS-F-006`, `SYS-IF-001`–`SYS-IF-006`, `SYS-P-001`–`SYS-P-002` | `CPP-02`, `CPP-03`, `CPP-06` |
| `AE-03` Smart Power Module (`PCB-02`) | `SF-13`, `SF-18`, `SF-22` | `SYS-P-003`, `SYS-P-028`, `SYS-D-023`, `SYS-S-005`–`SYS-S-010`, `SYS-M-006`, `SYS-M-010` | `CPP-04`, `CPP-05` |
| `AE-04` High-Level Navigation Hat (`PCB-03`) | `SF-04`, `SF-05`, `SF-06`, `SF-16`, `SF-17` | `SYS-F-003`–`SYS-F-005`, `SYS-IF-012`–`SYS-IF-014`, `SYS-P-006`, `SYS-P-026` | `CPP-03`, `CPP-09` |
| `AE-05` AUX Expansion Slot (`PCB-04`) | `SF-03`, `SF-15`, `SF-16`, `SF-17` | `SYS-IF-012`–`SYS-IF-014`, `SYS-M-012`, `SYS-TR-*` | `CPP-09`, `CPP-10` |
| `AE-06` Safety, E-Stop & Diagnostics | `SF-21`, `SF-23`, `SF-26` | `SYS-S-001`–`SYS-S-018`, `SYS-P-018`–`SYS-P-021` | — (`STR-29` ≤ 100 ms, `STR-25` ≤ 500 ms) |
| `AE-07` ESP32 Radio & High-Level API | `SF-08`, `SF-09`, `SF-20`, `SF-28` | `SYS-F-007`, `SYS-P-022`–`SYS-P-025`, `SYS-IF-007`–`SYS-IF-015` | `CPP-01`, `CPP-06`, `CPP-07`, `CPP-08` |
| `AE-08` Mobile & Web App (`Web BLE`) | `SF-01`, `SF-02`, `SF-20`, `SF-27` | `SYS-UI-001`–`SYS-UI-014`, `SYS-F-001`, `SYS-F-002` | `CPP-01` |
| `AE-09` Fleet Coord. & Research Host | `SF-02`, `SF-09`–`SF-14`, `SF-20`, `SF-25` | `SYS-F-008`–`SYS-F-014`, `SYS-UI-*`, `SYS-P-022` | `CPP-01`, `CPP-08` |
| `AE-10` Research Data & Logging | `SF-18`, `SF-19`, `SF-25` | `SYS-D-001`–`SYS-D-024`, `SYS-P-024` | `CPP-06`, `CPP-07` |
| `AE-11` Parallel DC Charging & Spare Pool | `SF-13`, `SF-22` | `SYS-S-008`–`SYS-S-010`, `SYS-C-001`, `SYS-M-010` | `CPP-05` |
| `AE-12` Config, Firmware & PCB Mgmt | `SF-15`, `SF-17`, `SF-22`, `SF-24`, `SF-28` | `SYS-CM-*`, `SYS-DOC-*`, `SYS-TR-*`, `SYS-C-001` | `CPP-09`, `CPP-10` |

---

### 2.4 Relate the Architecture to Design (Clause 6.4.4.3 d)

To ensure a clean handoff into **PCB & Firmware Design Definition (Clause 6.4.5)**, four Interface Control Documents (ICDs) shall be baselined:

1. **Inter-Board Stack Interface (`ICD-STACK`, `PCB-01` ↔ `PCB-02` / `PCB-03` / `PCB-04`):** Lock down board outline dimensions, mounting-hole grid, keyed power/signal header pinouts (regulated power, GND, I2C, SPI, UART, E-stop, sync GPIO), and mechanical clearances for ≤ 15 min module swaps (`CPP-10`).
2. **Smart Power, Charging & Safety Interface (`ICD-PWR`, `PCB-02` & `AE-06`):** Define the regulated supply rail voltage(s) and current rating, parallel DC charger input range and per-module current limit, cell-balancing & OVP/UVP/OTP/OCP thresholds, BMS I2C register map, hardware E-stop ≤ 100 ms motor-power cutoff, and `PCB-01` unregulated-input protection/interlock.
3. **Web BLE Operator Protocol (`ICD-BLE`, `AE-02` ↔ `AE-08`):** Define the BLE GATT Service UUIDs and Characteristics for manual drive control, 2× DC channel toggles, 2× RC servo angles, mode switch, E-stop trigger, and telemetry notifications (input V/I, motor current/predicted torque, IMU, battery SoC/faults).
4. **High-Level Control API (`ICD-API`, `AE-07` ↔ `AE-09` & Future `PCB-04` SBC):** Define a transport-agnostic command/telemetry packet schema and control arbitration hierarchy (`E-Stop > Web BLE Manual > High-Level API / Companion SBC`) usable across **Wi-Fi**, **BLE**, **ESP-NOW**, and the wired **`PCB-04` AUX high-speed UART/USB link** for a future plug-in Companion SBC.

---

### 2.5 Assess Architecture Candidates (Clause 6.4.4.3 e)

#### 2.5.1 Architecture Evaluation Criteria

| Criterion ID | Evaluation Criterion | Weight | Aligned Drivers |
| :---: | ----- | :---: | ----- |
| AEC-01 | **Total Cost Feasibility (≤ 100,000 THB for ≥ 10 Robots + Infra)** | 20% | `AC-01`, `SC-06`, `SYS-C-001` |
| AEC-02 | **Modular 3+1 PCB Extensibility & Sensor Hat Swappability** | 15% | `AC-02`, `QC-08`, `CPP-09`, `CPP-10` |
| AEC-03 | **Multi-Agent Scalability (Wi-Fi / BLE / ESP-NOW) & Fleet Control** | 15% | `AC-03`, `QC-04`, `CPP-01`, `CPP-06`–`CPP-08` |
| AEC-04 | **Battery Safety (OVP/UVP/OTP/OCP), Parallel Charging & E-Stop** | 15% | `AC-04`, `SC-07`, `QC-01`, `STR-10`, `STR-29` |
| AEC-05 | **Power Endurance & Swappable Battery Continuity** | 10% | `AC-05`, `QC-05`, `CPP-04`, `CPP-05` |
| AEC-06 | **Onboard Sensing (V/I, Torque, IMU) & Data Integrity** | 10% | `AC-06`, `QC-06`, `QC-10`, `STR-14`, `STR-15` |
| AEC-07 | **In-House 2/4-Layer PCB Manufacturability & Maintainability** | 10% | `AC-07`, `SC-02`–`SC-05`, `QC-07` |
| AEC-08 | **Zero-Install Mobile/Web BLE Usability & Collaborator API** | 5% | `AC-08`, `QC-11`, `STR-08`, `STR-11` |

#### 2.5.2 Candidate Architecture Trade-Off Matrix

*Scoring scale: **1** = Does Not Meet / Fail, **2** = Marginal, **3** = Acceptable, **4** = Good, **5** = Strong. Weighted Score = Σ (Weight × Score).*

| Criterion ID | Weight | ARCH-1 (3-PCB ESP32 Stack) | ARCH-2 (Single-PCB ESP32) | ARCH-3 (SBC + MCU) | ARCH-4 (Commercial Base) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `AEC-01` Cost Feasibility (≤ 100k THB) | 20% | 5 | 5 | 2 | 1 *(Fail)* |
| `AEC-02` Modular PCB & Hat Extensibility | 15% | 5 | 2 | 4 | 2 |
| `AEC-03` Multi-Agent Comms & Scalability | 15% | 5 | 4 | 5 | 3 |
| `AEC-04` Battery Safety, Parallel Charge & E-Stop | 15% | 5 | 3 | 4 | 3 |
| `AEC-05` Endurance & Battery Swap | 10% | 5 | 3 | 3 | 2 |
| `AEC-06` Onboard Sensing & Data Integrity | 10% | 4 | 4 | 5 | 3 |
| `AEC-07` Lab PCB Manufacturability | 10% | 5 | 4 | 3 | 2 |
| `AEC-08` Mobile Web BLE & API Usability | 5% | 5 | 4 | 3 | 3 |
| **Weighted Score (Max 5.00)** | **100%** | **4.90 (Selected)** | **3.65** | **3.60** | **2.25** *(Budget Fail)* |

**Selected Architecture:** **`ARCH-1` (Modular 3-PCB ESP32 Stack + Web BLE + Multi-Radio API)** is selected as the baseline architecture for the current PCB development phase. It satisfies the 100,000 THB budget with healthy margin, provides dedicated hardware battery safety and parallel charging via `PCB-02`, enables task-specific research localization via `PCB-03`, and reserves `PCB-04` AUX for future high-compute or actuator expansion.

#### 2.5.3 Architecture Decision Records (ADRs) — PCB & Software Phase

| ADR ID | Decision Topic | Proposed Direction | Alternatives Considered | Status | Linked Drivers |
| :---: | ----- | ----- | ----- | :---: | ----- |
| ADR-01 | **ESP32 Variant on `PCB-01`** | **ESP32-S3** (dual-core, native USB-C JTAG/CDC, BLE 5.0, Wi-Fi, ESP-NOW, ample GPIO/ADC/PWM for 2× DC, 2× servo, encoders, IMU, V/I & motor-current sensing). | Classic ESP32 (no native USB, fewer pins); ESP32-C6 (single-core, fewer GPIOs). | **Proposed** — Confirm GPIO pin-budget on `PCB-01` schematic | `AC-01`, `AC-03`, `AC-06` |
| ADR-02 | **Motor Current Sensing & Torque Prediction (`PCB-01`)** | Inline or low-side shunt + dedicated bidirectional current-sense amplifier (e.g., INA240/INA181) or motor driver with integrated analog current mirror (`IPROPI`), calibrated to torque `τ = Kt · (I − I0)`. | Driver-less open-loop estimation (inaccurate); external Hall sensors (bulky/noisy at low current). | **Open — Circuit Selection** (Match motor stall current & ADC resolution) | `AC-06`, `CR-01`, `STR-14` |
| ADR-03 | **`PCB-01` Unregulated-Input Protection** | Keyed power header strictly mating with `PCB-02` regulated output + reverse-polarity/OVP crowbar or TVS/eFuse clamp on `PCB-01` input so accidental raw-battery plug-in cannot destroy the ESP32 or sensors. | Unprotected raw input header (high risk of student/lab board damage). | **Proposed** — Define safe voltage envelope on `PCB-01` | `AC-04`, `SC-07`, `QC-01` |
| ADR-04 | **`PCB-02` Battery Topology, Charger & Balancer** | Removable **2S or 3S Li-ion (18650/21700) or LiFePO4** swappable pack + integrated buck/boost CC-CV charger IC (for parallel DC bus charging) + active/passive series-cell balancer + dedicated hardware protection IC (OVP/UVP/OTP/OCP) + regulated buck/boost output rail (e.g., 12 V / 5 V). | Single-cell 1S pack (simpler charging, no balancing, but higher boost current for motors); external-only charger (loses parallel plug-in capability). | **Open — Trade Study** (Select 2S vs. 3S cell count, output rail voltage, and charger IC) | `AC-04`, `AC-05`, `CPP-04`, `CPP-05`, `SC-07` |
| ADR-05 | **Battery Replacement Workflow (`PCB-02`, `CPP-05`)** | **Powered-off between-experiment battery replacement:** stop experiment, power off, replace depleted battery pack with a charged pack in ≤ 120 s (`CPP-05`), and power on to start the next experiment without waiting to recharge. Setup configuration and calibration already persist in **EEPROM / SPIFFS** from the setup phase. | Live powered replacement with auxiliary UPS hold-up rail (unnecessary complexity, cost, and safety risk). | **Accepted** — Retire/simplify volatile-storage wording in `STR-13` / `SYS-D-023` during next StRS/SyRS review | `AC-05`, `CPP-05`, `SYS-D-023` |
| ADR-06 | **ESP32 Radio Coexistence (`Wi-Fi` + `BLE` + `ESP-NOW`)** | Support **Web BLE** for direct phone/web basic control and **Wi-Fi / ESP-NOW** for high-level API & fleet coordination, using ESP-IDF software coexistence manager and explicit operating-mode radio profiles (e.g., BLE-active in Manual/Setup, Wi-Fi/ESP-NOW priority in Full-Fleet). | Simultaneous unthrottled Wi-Fi + BLE + ESP-NOW (shares single 2.4 GHz radio; causes jitter/packet loss). | **Proposed** — Benchmark 10-robot 10 Hz throughput & latency | `AC-03`, `AC-08`, `CPP-01`, `CPP-06`–`CPP-08` |
| ADR-07 | **`PCB-03` Navigation Hat & `PCB-04` AUX / Future SBC Bus** | Unified stackable pin header carrying regulated main bus + 5 V / 3.3 V, GND, I2C, SPI, **high-speed UART (≥ 1 Mbps) / USB**, and 2–4 GPIOs so **Overhead Projector**, **UWB**, **OptiTrack**, and a future **plug-in Companion SBC (`PCB-04` AUX)** can attach without modifying `PCB-01` or `PCB-02`. | Custom cable harness per sensor or fixed onboard SBC on all 10 units (fails `CPP-09` or `SC-06` 100k THB cap). | **Proposed** — Freeze pinout & AUX power budget in `ICD-STACK` before `PCB-01` layout | `AC-01`, `AC-02`, `CPP-09`, `CPP-10` |
| ADR-08 | **Hardware E-Stop Cutoff (`AE-06`, ≤ 100 ms)** | High-side P-MOSFET / load-switch on `PCB-01`/`PCB-02` motor power bus driven by physical E-stop switch AND ESP32 safety-watchdog pin, cutting motor power in ≤ 100 ms while leaving ESP32 logic & telemetry alive. | Software-only PWM zeroing (non-compliant with `STR-29`). | **Proposed** — Verify ≤ 100 ms cutoff on oscilloscope | `AC-04`, `STR-29`, `QC-01` |

#### 2.5.4 Key Architectural Risks & Mitigations

| Risk ID | Architectural Risk | Likelihood / Impact | Mitigation Strategy |
| :---: | ----- | :---: | ----- |
| AR-01 | **2.4 GHz Radio Contention (Wi-Fi + BLE + ESP-NOW on Single ESP32):** Shared antenna/RF front-end can cause latency spikes or packet drops when BLE and Wi-Fi/ESP-NOW run simultaneously at ≥ 10 robots. | High / Medium | Use ESP-IDF coexistence scheduling (`ADR-06`), define radio priority modes (Web BLE for single-robot setup/manual; ESP-NOW/Wi-Fi for 10-robot fleet runs), and record lossless onboard telemetry logs (`AE-10`). |
| AR-02 | **Parallel Charging Inrush or Thermal Runaway on `PCB-02`:** Plugging 10 Smart Power Modules in parallel to one DC supply could cause high total current draw or unbalanced thermal stress. | Medium / High | Enforce per-module programmable CC-CV current limiting, NTC thermistor OTP cutoff on every battery pack, per-cell OVP/UVP/OCP protection IC (`ADR-04`), and size the shared lab DC supply with current limiting. |
| AR-03 | **Accidental Unregulated Battery Connection to `PCB-01`:** Since `PCB-01` has no main voltage regulator, plugging a raw battery directly into `PCB-01` could damage electronics. | Medium / High | Use a keyed connector matching only `PCB-02` (`ADR-03`), add input OVP/reverse-polarity protection on `PCB-01`, and label silkscreen clearly (`REGULATED INPUT ONLY — USE PCB-02`). |
| AR-04 | **Noisy Motor Current Sensing Degrading Torque Prediction:** PWM switching noise from DC motor drivers can corrupt current-sense ADC readings. | Medium / Medium | Use Kelvin-routed shunt resistors, dedicated high-CMRR current-sense amplifiers (`ADR-02`), RC anti-aliasing filters, and PWM-synchronized ADC sampling on the ESP32. |
| AR-05 | **Inter-Board Stack Connector Fatigue or Misalignment:** Repeated swapping of `PCB-03` Navigation Hats and `PCB-02` Power Modules in student lab use. | Medium / Medium | Select robust shrouded/keyed board-to-board headers (2.54 mm or polarized JST/Molex power + shrouded signal header) with M3 brass standoffs providing mechanical strain relief (`ICD-STACK`). |
| AR-06 | **Unflushed Experiment Log Loss on Abrupt Power-Off:** Powering off a robot mid-experiment before stopping telemetry recording could lose buffered samples. | Low / Low | Flush telemetry buffers cleanly when stopping an experiment (`SYS-D-018`); setup configuration and calibration are already persisted in EEPROM / SPIFFS during setup. |

---

### 2.6 Manage the Selected Architecture (Clause 6.4.4.3 f)

* **Baseline Control:** This worksheet, the KiCad schematics/layouts for `PCB-01`–`PCB-03`, the ESP32 firmware, the Web BLE app, and the High-Level Radio API are version-controlled in Git. After `ADR-01`–`ADR-08` are closed and **Revision A prototype PCBs** (2-unit pilot) pass bench verification (power regulation, parallel charging, OVP/UVP/OTP/OCP, torque sensing, Web BLE, and ESP-NOW/Wi-Fi), this worksheet will be promoted from **Initial Draft (Rev 0.1)** to **Baselined (Rev 1.0)** prior to 10-robot batch fabrication.
* **Change Management:** Any change to the 3+1 PCB stack pinout (`ICD-STACK`), `PCB-02` regulated voltage/safety limits (`ICD-PWR`), Web BLE GATT (`ICD-BLE`), or High-Level Radio API (`ICD-API`) requires updating the corresponding ADR and verifying traceability back to `SyRS` (`SYS-*`).

---

## 3. Development Milestones & System Requirement Allocation

To keep hardware, firmware, and software engineering milestones focused on buildable and testable deliverables, all **176 System Requirements (`SYS-*`)** from *System Requirements Specification (SyRS), Revision 2.3* are cleanly separated into:

1. **Five Engineering Development Milestones (`MS-1`–`MS-5`):** **151 technical development requirements** (`35 + 47 + 16 + 11 + 42 = 151`).
2. **Cross-Cutting Documentation & Information Management Track (`DOC-INFO`):** **25 documentation, specification, configuration-management, and information-access requirements** maintained continuously alongside the milestones.

Every requirement is assigned to **one primary bucket** (`151 + 25 = 176`, 100% exact coverage with zero gaps or duplicates).

### 3.1 Milestone Roadmap Overview

| Milestone ID | Milestone Name | Primary Engineering Scope & Deliverables | Mapped Entities | Key Exit Gate / Verification | Req. Count |
| :---: | ----- | ----- | :---: | ----- | :---: |
| MS-1 | **Base Module Electronics** | `PCB-01` hardware (ESP32-S3, IMU, motor driver + current-sense torque circuit, input V/I sense, 2× DC on/off, 2× RC servo, ≤ 100 ms hardware E-stop cutoff, multi-colour LEDs, `ICD-STACK` headers for `PCB-02`/`03`/`04`) + modular chassis/drivetrain. | `AE-01`, `AE-05`, `AE-06` | Bench bring-up on regulated supply; E-stop cutoff ≤ 100 ms on scope; IMU, encoders, motor current, input V/I, 2× DC & 2× servo verified; BOM within per-unit target. | **35** |
| MS-2 | **Base Module Firmware** | ESP32 main firmware on `PCB-01`: closed-loop motor PID & motion limits, motor-current torque prediction, ≥ 10 Hz IMU/encoder/V/I acquisition, onboard non-volatile telemetry logging, POST self-diagnostics, E-stop/watchdog safety state machine, and local fault alerts. | `AE-02`, `AE-06`, `AE-10` | Closed-loop velocity/torque test; POST & fault-alert latency ≤ 500 ms; lossless onboard log verified; safe stop on comms/E-stop loss. | **47** |
| MS-3 | **Power Module Electronics + Firmware** | `PCB-02` Smart Power Module hardware & BMS firmware: swappable battery pack (for quick between-experiment replacement without waiting to recharge), regulated DC-DC output rail, integrated current-controlled charger for **parallel DC bus charging**, series-cell balancer, hardware OVP/UVP/OTP/OCP protection, and BMS telemetry to `PCB-01`. | `AE-03`, `AE-06`, `AE-11` | Continuous ≥ 30 min runtime (`CPP-04`); ≤ 120 s manual battery replacement between experiments with zero data loss (`CPP-05`); parallel charging of ≥ 2 modules from one DC supply; OVP/UVP/OTP/OCP trip tests pass. | **16** |
| MS-4 | **Manual Software** | Tier 2 zero-install **Mobile Phone & Web App over Web BLE**: single-robot & multi-operator teleoperation (1-to-1, 1-to-N, M-to-N), 2× DC & 2× servo toggles, parameter configuration, mode switching, remote E-stop with execution confirmation, and live battery/motor/torque/fault alerts. | `AE-08` | Mobile phone & laptop browser connect via Web BLE; smooth manual drive & actuator control; remote E-stop confirmed; fault/low-battery notifications displayed. | **11** |
| MS-5 | **Research API** | Tier 3 **High-Level Control API over ESP32 Wi-Fi, BLE & ESP-NOW** + `PCB-03` Navigation Hat (Overhead Projector / UWB / OptiTrack) + Offboard Fleet Host: autonomous navigation, ≤ 10 cm waypoint accuracy, obstacle/reciprocal collision avoidance, ≥ 10-robot fleet coordination & energy/utilization tracking, time-synced data export, and collaborator SDK. | `AE-04`, `AE-07`, `AE-09`, `AE-10` | ≥ 10 robots connected & coordinated at ≥ 10 Hz across 30 m lab (`CPP-01`, `CPP-06`–`CPP-08`); Nav Hat swapped in ≤ 4 h (`CPP-09`); cooperative mission & collaborator API demo pass. | **42** |
| — | **Engineering Subtotal (`MS-1`–`MS-5`)** | **Hardware, Firmware, Manual App & Research API Deliverables** | `AE-01`–`AE-11` | **Technical System Verification** | **151** |
| DOC-INFO | **Documentation & Information Management** *(Cross-Cutting Track)* | Schematics, BoM, assembly/maintenance guides, ICD/API/SDK docs, LED/mounting/coupling specs, data-format & retention policies, Git version control, and release/config traceability (see §3.3). | `AE-12` | All required design docs, BoM, Git tags, and user/API guides published & synchronized with each milestone release. | **25** |
| — | **Total SyRS Coverage** | **Complete SyRS Rev 2.3 Allocation (Zero Untraced Requirements)** | `AE-01`–`AE-12` | **Full System & Documentation Baseline** | **176** |

> **Cross-Milestone Note:** System-wide budget cap `SYS-C-001` (≤ 100,000 THB for ≥ 10 robots + shared infrastructure) is assigned primarily to `MS-1` as the initial hardware BOM gate, re-verified at `MS-3` (power & charging BOM), and closed at `MS-5` (full 10-robot + Navigation Hat procurement).

---

### 3.2 Development Requirements Categorized by Milestone (151 Requirements)

#### 3.2.1 MS-1: Base Module Electronics (35 Requirements)

| Category | Allocated SYS-* IDs | Engineering Focus in MS-1 |
| ----- | ----- | ----- |
| **Functional (2)** | `SYS-F-015`, `SYS-F-024` | Hardware module & task-specific end-effector integration (`PCB-01` bus, 2× DC on/off, 2× RC servo). |
| **Performance (9)** | `SYS-P-001`, `SYS-P-002`, `SYS-P-004`, `SYS-P-005`, `SYS-P-008`, `SYS-P-015`, `SYS-P-019`, `SYS-P-027`, `SYS-P-030` | Physical deployment/storage envelope, drivetrain velocity (≥ 0.5 m/s) & holonomic option, standardized mounting, ≤ 15 min module swap, and ≤ 100 ms hardware motor-power E-stop cutoff. |
| **User Interface (1)** | `SYS-UI-008` | Onboard multi-colour status LEDs on `PCB-01`. |
| **Interfaces (6)** | `SYS-IF-002`, `SYS-IF-007`, `SYS-IF-008`, `SYS-IF-010`, `SYS-IF-012`, `SYS-IF-014` | Physical/electrical sensor & actuator headers, IMU mounting/frame, standardized mechanical mounts, end-effector connector, robot-to-robot mechanical coupling, and `PCB-03`/`PCB-04` expansion headers. |
| **Safety (4)** | `SYS-S-001`, `SYS-S-012`, `SYS-S-013`, `SYS-S-016` | Independent hardware E-stop button & cutoff circuit, overcurrent/thermal protection, physical guards, and safe mechanical handling. |
| **Maintainability (8)** | `SYS-M-001`, `SYS-M-003`, `SYS-M-004`, `SYS-M-007`, `SYS-M-008`, `SYS-M-009`, `SYS-M-011`, `SYS-M-012` | Tool-accessible modular boards, motor/actuator upgrades, interchangeable end-effectors, physical coupling, and sensor payload expansion without chassis redesign. |
| **Transition (2)** | `SYS-TR-001`, `SYS-TR-005` | Reuse of compatible lab hardware and gradual fleet adoption. |
| **Environment (2)** | `SYS-ENV-001`, `SYS-ENV-002` | Indoor flat/rigid floor mobility and up to 15° incline drivetrain capability. |
| **Constraint (1)** | `SYS-C-001` | Initial 10-robot + infrastructure ≤ 100,000 THB BOM cost gate (tracked through `MS-3` and `MS-5`). |

#### 3.2.2 MS-2: Base Module Firmware (47 Requirements)

| Category | Allocated SYS-* IDs | Engineering Focus in MS-2 |
| ----- | ----- | ----- |
| **Functional (13)** | `SYS-F-006`, `SYS-F-014`, `SYS-F-016`, `SYS-F-017`, `SYS-F-018`, `SYS-F-020`, `SYS-F-021`, `SYS-F-023`, `SYS-F-026`, `SYS-F-027`, `SYS-F-028`, `SYS-F-029`, `SYS-F-034` | Closed-loop motion control, robot configuration, IMU & motor-current sensing (torque prediction), operational measurement acquisition & onboard logging, POST self-diagnostics, fault diagnosis, remote mode switching, heartbeat telemetry, and E-stop firmware trip. |
| **Performance (8)** | `SYS-P-009`, `SYS-P-016`, `SYS-P-017`, `SYS-P-018`, `SYS-P-020`, `SYS-P-021`, `SYS-P-024`, `SYS-P-029` | Motion acceleration/velocity limits, data integrity, comms-loss safe response, abnormal-condition detection, motor-current/electrical sampling accuracy, ≥ 10 Hz telemetry rate, and ≤ 500 ms fault alert generation. |
| **Data (12)** | `SYS-D-001`, `SYS-D-002`, `SYS-D-003`, `SYS-D-005`, `SYS-D-012`, `SYS-D-013`, `SYS-D-014`, `SYS-D-015`, `SYS-D-016`, `SYS-D-017`, `SYS-D-018`, `SYS-D-019` | Structured, robot-ID-tagged acquisition & onboard non-volatile logging of input bus voltage, motor current/torque, IMU orientation, wheel encoders, and heartbeats. |
| **User Interface (1)** | `SYS-UI-013` | Local visual/audible critical-fault & low-battery alerts. |
| **Interfaces (2)** | `SYS-IF-006`, `SYS-IF-015` | Remote E-stop software interface and clean HAL/driver-to-control-algorithm firmware boundaries. |
| **Safety (8)** | `SYS-S-002`, `SYS-S-004`, `SYS-S-005`, `SYS-S-007`, `SYS-S-008`, `SYS-S-010`, `SYS-S-015`, `SYS-S-017` | E-stop override & authorized reset interlock, E-stop link-loss safe stop, startup/shutdown/recovery motion inhibit, overcurrent motor fault reporting, POST readiness gate, and indoor speed limits. |
| **Maintainability (2)** | `SYS-M-002`, `SYS-M-005` | Independent firmware updates (OTA/USB) and modular firmware extensibility. |
| **Transition (1)** | `SYS-TR-002` | Reuse/adaptation of existing compatible lab firmware/libraries. |

#### 3.2.3 MS-3: Power Module Electronics + Firmware (16 Requirements)

| Category | Allocated SYS-* IDs | Engineering Focus in MS-3 |
| ----- | ----- | ----- |
| **Functional (2)** | `SYS-F-022`, `SYS-F-030` | Battery voltage, current, temperature reporting and SoC monitoring with low-energy threshold warnings. |
| **Performance (2)** | `SYS-P-003`, `SYS-P-028` | ≥ 30 min continuous operating endurance and ≤ 120 s manual battery swap. |
| **Data (4)** | `SYS-D-009`, `SYS-D-010`, `SYS-D-011`, `SYS-D-023` | Robot-ID/timestamped battery V/I/T logging for endurance analysis (`SYS-D-023` noted for retirement/simplification under `ADR-05` since setup config/calibration persists in EEPROM/SPIFFS). |
| **Interfaces (3)** | `SYS-IF-005`, `SYS-IF-017`, `SYS-IF-018` | Parallel DC charging electrical interface, accessible swappable battery mechanical/electrical interface, and BMS SoC/telemetry interface to `PCB-01`. |
| **Safety (3)** | `SYS-S-009`, `SYS-S-011`, `SYS-S-018` | Per-cell OVP/UVP/OTP/OCP limit detection & reporting, motion inhibit during battery swap, and full lithium battery risk-control compliance during parallel charging/handling. |
| **Maintainability (2)** | `SYS-M-006`, `SYS-M-010` | Compatible swappable battery replacement and immediate return to service without HW/SW reconfiguration. |

#### 3.2.4 MS-4: Manual Software — Mobile & Web BLE App (11 Requirements)

| Category | Allocated SYS-* IDs | Engineering Focus in MS-4 |
| ----- | ----- | ----- |
| **Functional (2)** | `SYS-F-001`, `SYS-F-002` | Wireless manual control of individual robot & attached 2× DC / 2× servo modules across 1-to-1, 1-to-N, and M-to-N operator configurations via Web BLE. |
| **User Interface (7)** | `SYS-UI-001`, `SYS-UI-002`, `SYS-UI-003`, `SYS-UI-005`, `SYS-UI-007`, `SYS-UI-010`, `SYS-UI-015` | Mobile/web manual joystick UI, per-robot parameter config, live robot/battery/motor/torque status, warnings/faults, remote E-stop button, and manual/autonomous mode switch. |
| **Safety (2)** | `SYS-S-003`, `SYS-S-014` | Explicit operator confirmation when remote E-stop is accepted/executed, and real-time critical-fault & low-battery operator notifications. |

#### 3.2.5 MS-5: Research API — ESP32 Radio, Navigation Hat & Fleet (42 Requirements)

| Category | Allocated SYS-* IDs | Engineering Focus in MS-5 |
| ----- | ----- | ----- |
| **Functional (15)** | `SYS-F-003`, `SYS-F-004`, `SYS-F-005`, `SYS-F-007`, `SYS-F-008`, `SYS-F-009`, `SYS-F-010`, `SYS-F-011`, `SYS-F-012`, `SYS-F-013`, `SYS-F-019`, `SYS-F-025`, `SYS-F-031`, `SYS-F-032`, `SYS-F-033` | Autonomous navigation, pose estimation, path/obstacle planning, ESP-NOW/Wi-Fi robot-to-robot comms, multi-agent coordination & task allocation, cooperative missions & coupled operation, fleet monitoring/energy/utilization tracking, custom algorithm runtime, and external collaborator APIs/SDKs. |
| **Performance (11)** | `SYS-P-006`, `SYS-P-007`, `SYS-P-010`, `SYS-P-011`, `SYS-P-012`, `SYS-P-013`, `SYS-P-014`, `SYS-P-022`, `SYS-P-023`, `SYS-P-025`, `SYS-P-026` | ≤ 10 cm waypoint accuracy, trajectory tracking, obstacle & reciprocal multi-robot collision avoidance, ≥ 10 simultaneous active robots over 30 m lab area, packet delivery verification, and ≤ 4 h `PCB-03` Navigation Hat / sensor integration. |
| **Data (5)** | `SYS-D-004`, `SYS-D-008`, `SYS-D-020`, `SYS-D-021`, `SYS-D-022` | Multi-robot time synchronization, experiment ID tagging, fleet utilization logs, software-version-linked experiment records, and offline research data retrieval. |
| **User Interface (5)** | `SYS-UI-004`, `SYS-UI-006`, `SYS-UI-011`, `SYS-UI-012`, `SYS-UI-014` | Fleet-level dashboard GUI (position, battery, link quality, mission state, availability), fleet parameter config, utilization monitoring, and recorded research data access. |
| **Interfaces (3)** | `SYS-IF-001`, `SYS-IF-003`, `SYS-IF-004` | Robot-to-robot (ESP-NOW/Wi-Fi), external computing/network, and research software/data tool interfaces. |
| **Safety (1)** | `SYS-S-006` | Defined safe response when inter-robot communication is interrupted during cooperative missions. |
| **Transition (1)** | `SYS-TR-004` | Migration/integration of existing lab research data into the platform data structure. |
| **Environment (1)** | `SYS-ENV-003` | External position-reference ingestion via `PCB-03` Navigation Hat (Overhead Projector / UWB / OptiTrack). |

---

### 3.3 Separated Documentation & Information Management Track (`DOC-INFO`, 25 Requirements)

All documentation, specification, configuration-management, and information-access tasks are decoupled from engineering build milestones and managed continuously under `AE-12`:

| Category | Allocated SYS-* IDs | Documentation / Information Deliverable | Synced With |
| ----- | ----- | ----- | :---: |
| **Technical & User Docs (11)** | `SYS-DOC-001`, `SYS-DOC-002`, `SYS-DOC-003`, `SYS-DOC-004`, `SYS-DOC-005`, `SYS-DOC-006`, `SYS-DOC-007`, `SYS-DOC-008`, `SYS-DOC-009`, `SYS-DOC-010`, `SYS-DOC-011` | Operating/maintenance procedures, architecture/interface docs, BoM (specs & suppliers), source code docs, HW/SW revision records, comms/API/data format docs, KiCad schematics, mechanical assembly guides, software build instructions, and collaborator API/SDK guides. | `MS-1`–`MS-5` |
| **Interface & UI Specs (5)** | `SYS-UI-009`, `SYS-IF-009`, `SYS-IF-011`, `SYS-IF-013`, `SYS-IF-016` | Documented LED state-mapping table, mechanical mounting dimensions/fasteners (`ICD-STACK`), end-effector power/signal specs, robot-to-robot coupling geometry specs, and external collaborator protocol specs (`ICD-API`). | `MS-1`, `MS-2`, `MS-5` |
| **Data Format & Retention (2)** | `SYS-D-006`, `SYS-D-007` | Documented machine-readable telemetry/log schemas and research data archiving/retention policy. | `MS-2`, `MS-5` |
| **Configuration Management (6)** | `SYS-CM-001`, `SYS-CM-002`, `SYS-CM-003`, `SYS-CM-004`, `SYS-CM-005`, `SYS-CM-006` | Version-tagged software releases, version-controlled config files, centralized Git repository, per-robot HW/SW config records, experiment-to-version linkage, and deployed-version query mechanism. | Continuous (`MS-2`–`MS-5`) |
| **Information Access (1)** | `SYS-TR-003` | Open laboratory access to technical documentation, BoM, source code, and software resources. | Continuous |

---

## Appendix A: ISO/IEC/IEEE 15288:2023 Tailored Conformance Assessment

### A.1 Tailoring Context & Lab Prototype Profile (Clause 4.3 & Annex A)

In accordance with **ISO/IEC/IEEE 15288:2023 Clause 4.3 (Tailored conformance)** and **Annex A (Tailoring process, A.2.3)**, the Architecture Definition Process (Clause 6.4.4) is tailored for a **university research laboratory robotic prototype** (BRAIN Robotics Laboratory, IST, VISTEC):

* **Circumstances influencing tailoring (A.2.3 a):** Academic prototype scale (≥ 10 robots), strict 100,000 THB budget (`SC-06`), hardware-first 3-PCB development phase (`PCB-01`–`PCB-03`), small lab team, and iterative 2-unit pilot validation before 10-unit batch procurement.
* **Critical properties preserved without reduction (A.2.3 b):** Per-cell lithium battery protection (OVP/UVP/OTP/OCP on `PCB-02`), hardware E-stop cutoff (≤ 100 ms), standardized modular PCB stack interfaces (`PCB-03` Nav Hat & `PCB-04` AUX), and bidirectional traceability to `SyRS`.
* **Tailored simplifications (A.2.3 d–e):** Enterprise MBSE suites are replaced by version-controlled Markdown architecture views, ADRs, KiCad schematics/block diagrams, and Git-tagged firmware/API specs.

### A.2 Process Outcomes Conformance Check (Clause 6.4.4.2)

| Outcome ID | ISO/IEC/IEEE 15288:2023 Clause 6.4.4.2 Outcome | Status | Evidence & Tailoring Notes |
| :---: | ----- | :---: | ----- |
| 6.4.4.2 a) | Stakeholder concerns are addressed by the architecture. | **Conformant (Draft)** | Section 2.1.2 defines `AC-01`–`AC-08` aligned with `ST1`–`ST5`, `SC-*`, `QC-*`, and `CPP-*`. |
| 6.4.4.2 b) | Architecture viewpoints, views, and models of the system are developed. | **In Progress** | Section 2.2 defines 7 ISO 42010 viewpoints (`VP-01`–`VP-07`); tabular views are drafted in Section 2.3; visual PCB stack, power/safety, and radio block diagrams remain to be added for Rev 1.0. |
| 6.4.4.2 c) | Context, boundaries, and external interfaces of the system are defined. | **Conformant** | Section 2.3.1 refines the 3-tier boundary (MCU / Web BLE / ESP32 Radio API) and `IF-01`–`IF-08`. |
| 6.4.4.2 d) | Architecture entities and relationships between entities are defined. | **Conformant (Draft)** | Sections 2.3.2–2.3.3 define `AE-01`–`AE-12` (3 core PCBs + AUX + Web BLE + Radio API) and `IIF-01`–`IIF-12`. |
| 6.4.4.2 e) | Allocation of concepts, properties, characteristics, behaviors, functions, or constraints to architectural entities is defined. | **Conformant (Draft)** | Section 2.3.5 allocates `SF-01`–`SF-28`, `SYS-*` categories, and `CPP-01`–`CPP-10` to `AE-01`–`AE-12`. |
| 6.4.4.2 f) | Rationale for architecture decisions and selection of the architecture is recorded. | **In Progress** | Section 2.5 selects `ARCH-1` (3-PCB ESP32 Stack) and logs `ADR-01`–`ADR-08`; circuit/cell-count trade studies (`ADR-02`, `ADR-04`, `ADR-05`) remain open prior to PCB layout. |
| 6.4.4.2 g) | Enabling systems or services needed for architecture definition are available. | **Tailored Conformant** | Section 2.1.3 identifies KiCad, ESP-IDF/PlatformIO, Web BLE tooling, lab CAD, and Git/Markdown publishing tools. |
| 6.4.4.2 h) | Traceability of the architecture to stakeholder concerns and system requirements is established. | **Conformant (Draft)** | Bidirectional traceability established across `BA (ASC3)` → `StRS (ST, STR, CPM)` → `SyRS (SE, SF, SYS, CPP)` → `SAD (AC, AE, IIF, ADR)`. |

### A.3 Conformance Summary & Remaining Actions

* **Overall Status:** **Initial Draft (Rev 0.1) — Aligned with ISO/IEC/IEEE 15288:2023 Clause 6.4.4 and the 3-Tier / 3-PCB Hardware Plan; Pending Circuit Trade Studies, Visual Block Diagrams, and Baseline Sign-off.**

**Remaining actions to reach Revision 1.0 Baseline (ready for PCB layout):**

1. Close open hardware ADRs: finalize ESP32 pin budget (`ADR-01`), motor current-sense topology (`ADR-02`), `PCB-02` cell count (2S vs. 3S) + regulated output voltage + charger/balancer/protection ICs (`ADR-04`), and confirm `STR-13`/`SYS-D-023` alignment with powered-off battery replacement (`ADR-05`).
2. Freeze the inter-board connector pinout (`ICD-STACK`) for `PCB-01`, `PCB-02`, `PCB-03` (Navigation Hat), and `PCB-04` (AUX).
3. Add visual block diagrams (3-Tier Control & Radio Diagram, 3+1 PCB Stack & Bus Diagram, and `PCB-02` Smart Power / Parallel Charging / E-Stop Diagram).
4. Complete the 2-unit pilot BOM cost check and obtain formal stakeholder review (`ST1`–`ST4`).

---

**End of System Architecture Definition Process Worksheet — Revision 0.1 (Initial Draft)**
