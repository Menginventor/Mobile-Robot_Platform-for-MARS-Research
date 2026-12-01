# System Architecture Definition Process Worksheet

**System:** Mobile Robot Platform for Multi-Agent Robotic System Research  
**Organization:** BRAIN Robotics Laboratory, School of Information Science and Technology (IST), VISTEC  
**Document Status:** Initial Draft  
**Revision:** 0.1

---

## 1. General

### 1.1 Purpose

The purpose of the System Architecture Definition Process (ISO/IEC/IEEE 15288:2023, Clause 6.4.4) is to generate system architecture alternatives, select one or more alternatives that frame stakeholder concerns and meet system requirements, and express the selected architecture in a set of consistent views and models.

This worksheet translates the **System Requirements Specification (SyRS), Revision 2.3**, **Stakeholder Needs and Requirements Definition Process Worksheet (StRS), Revision 2.3**, and **Business Analysis Process Worksheet (BA), Revision 2.3** (which selected `ASC3` — Modular and Extensible Robotic Architecture) into concrete architectural viewpoints, candidate architectures, architectural entities, internal/external interfaces, requirement allocations, and Architecture Decision Records (ADRs) for the Mobile Robot Platform for Multi-Agent Robotic System (MARS) Research.

This document is an **Initial Draft (Revision 0.1)** intended to establish the architectural structure, identify candidate trade-offs, and guide engineering trade studies prior to Design Definition (Clause 6.4.5).

### 1.2 Outcomes

In alignment with ISO/IEC/IEEE 15288:2023 Clause 6.4.4.2, the expected outcomes of this process are:

1. **Stakeholder Concerns Addressed:** Architecture-significant stakeholder concerns, constraints (`SC-01`–`SC-07`), quality characteristics (`QC-01`–`QC-11`), and performance targets (`CPP-01`–`CPP-10`) are framed by the architecture.
2. **Architecture Viewpoints and Views Developed:** Consistent viewpoints and architectural views/models are established to describe the system from functional, physical, software, communication, power/safety, and deployment perspectives.
3. **Context, Boundaries, and External Interfaces Defined:** System context, boundary, external entities (`EE-01`–`EE-11`), and external interfaces (`IF-01`–`IF-08`) are refined into architectural interface boundaries.
4. **Architectural Entities and Relationships Defined:** Logical and physical architectural entities (`AE-01`–`AE-12`) and internal interfaces (`IIF-01`–`IIF-12`) are defined.
5. **Allocation Defined:** System functions (`SF-01`–`SF-28`), system requirements (`SYS-*`), constraints, and quality characteristics are allocated to architectural entities.
6. **Candidate Architectures Assessed and Rationale Recorded:** Candidate architectures (`ARCH-1`–`ARCH-4`) are evaluated against defined criteria (`AEC-01`–`AEC-10`), and architectural decisions (`ADR-01`–`ADR-08`) with rationale and trade-offs are documented.
7. **Enabling Systems Available:** Lightweight engineering tools (CAD, PCB EDA, ROS 2/simulation, Git/Markdown) needed for architecture definition are identified and available.
8. **Bidirectional Traceability Established:** Traceability is maintained between stakeholder concerns, SyRS elements (`SE-01`–`SE-10`, `SF-01`–`SF-28`, `SYS-*`), architectural entities (`AE-*`), interfaces (`IF-*`, `IIF-*`), and decisions (`ADR-*`).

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

The architecture is driven by the following authoritative inputs from upstream documents:

| Driver Category | Reference IDs | Key Architectural Implications |
| ----- | ----- | ----- |
| Preferred Solution Class | `ASC3` (BA §3.4.4) | Modular and Extensible Robotic Architecture with standardized hardware, electrical, and software interfaces. |
| Initial Fleet Baseline | `STR-20`, `CPP-01`, `SYS-P-022` | Simultaneous network connection, monitoring, and coordination of **≥ 10 active robots**. |
| Budget Cap | `SC-06`, `STR-06`, `SYS-C-001` | Total initial system development & procurement cost **≤ 100,000 THB** (including ≥ 10 robots + shared charging, localization, and networking infrastructure → target BOM **~7,000–8,000 THB/robot** plus ~20,000–30,000 THB shared infrastructure). |
| Mobility & Endurance | `CPP-02`, `CPP-03`, `CPP-04` | Maximum linear velocity **≥ 0.5 m/s**, waypoint positioning error **≤ 10 cm**, continuous operation **≥ 30 minutes**. |
| Battery Swap & Uptime | `STR-13`, `CPP-05`, `SYS-D-023` | Manual battery swap in **≤ 120 seconds** without powering down onboard volatile storage (requires hold-up/backup power rail). |
| Telemetry & Comms | `CPP-06`, `CPP-07`, `CPP-08` | **≥ 10 Hz** telemetry per robot across a **30 m** lab deployment area; reliable delivery + onboard non-volatile logging (`SYS-D-001`–`SYS-D-024`). |
| Modularity & Maintenance | `CPP-09`, `CPP-10`, `STR-05`, `STR-07` | New sensor payload integration in **≤ 4 hours**; hardware module replacement using standard hand tools in **≤ 15 minutes** without chassis redesign. |
| Safety & Lab Fabrication | `SC-02`–`SC-05`, `SC-07`, `STR-10`, `STR-29` | Hardware E-stop + software trip cutting motor power in **≤ 100 ms**; indoor human-shared safety; manufacturable with in-house FDM/SLA 3D printers, CNC/laser cutters, and 2/4-layer commercial PCBs. |

#### 2.1.2 Stakeholder Architecture Concerns

| ID | Architecture Concern | Primary Stakeholders | Related SyRS / StRS Drivers |
| ----- | ----- | ----- | ----- |
| AC-01 | **Affordability at 10-Robot Fleet Scale:** Balancing compute, sensing, actuation, and shared infrastructure costs so ≥ 10 robots remain within 100,000 THB. | `ST2` (Project Owner), `ST1` (Lab Advisor) | `SC-06`, `STR-06`, `SYS-C-001`, `CPP-01` |
| AC-02 | **Hardware & Software Modularity:** Supporting rapid sensor/actuator swaps, end-effector attachment, and algorithm reuse across student cohorts without chassis or core-firmware redesign. | `ST1`, `ST3` (Engineer), `ST5` (Collaborator) | `QC-08`, `STR-05`, `STR-07`, `CPP-09`, `CPP-10` |
| AC-03 | **Multi-Agent Coordination & Communication Scalability:** Supporting centralized, decentralized, and hybrid coordination across ≥ 10 robots without network congestion or single-point bottlenecks. | `ST1`, `ST3`, `ST4` (Operator) | `QC-04`, `QC-09`, `CR-03`, `CR-05`, `CPP-01`, `CPP-06`–`CPP-08` |
| AC-04 | **Real-Time Safety & Lithium Battery Protection:** Guaranteeing deterministic hardware E-stop (≤ 100 ms), electrical/thermal protection, and safe lithium battery handling/swapping in human-shared labs. | `ST4`, `ST3`, `ST2` | `SC-07`, `QC-01`, `CR-02`, `CR-08`, `STR-10`, `STR-29` |
| AC-05 | **Continuous Operation & Hot-Swap Energy Continuity:** Enabling ≤ 2-minute battery swaps while keeping onboard compute/volatile storage alive, plus fleet-level charging coordination. | `ST4`, `ST2` | `QC-03`, `QC-05`, `CR-02`, `CR-10`, `CPP-04`, `CPP-05` |
| AC-06 | **Research Data Integrity & Reproducibility:** Synchronized, time-stamped onboard telemetry logging (≥ 10 Hz), version-tagged firmware/software, and repeatable experiment configurations. | `ST1`, `ST3`, `ST5` | `QC-06`, `QC-10`, `CR-06`, `CR-09`, `STR-15`, `STR-21` |
| AC-07 | **In-House Manufacturability & Maintainability:** Designing mechanical structures and PCBs for VISTEC lab fabrication (3D printing, laser cutting, 2/4-layer PCB, standard hand-tool assembly). | `ST3`, `ST4` | `SC-02`–`SC-05`, `QC-07`, `CR-07`, `CPP-10` |
| AC-08 | **Ease of Operation & Multi-Operator Control:** Intuitive GUI, fast startup self-diagnostics, and seamless mode switching between manual (1-to-1, 1-to-N, M-to-N) and autonomous modes. | `ST4`, `ST5` | `QC-11`, `STR-08`, `STR-18`, `STR-19`, `STR-28`, `STR-32` |

#### 2.1.3 Architecture Definition Strategy & Enabling Tools

* **Tailored Strategy (ISO 15288 Clause 4.3 & Annex A):** Apply a lightweight, view-based architecture approach tailored for an academic robotic prototype. Architecture models are maintained as version-controlled Markdown tables, interface specifications, and diagrams in Git alongside CAD/EDA/software repositories rather than in heavyweight enterprise MBSE suites.
* **Enabling Systems and Services:**
  * *Architecture & Documentation:* Git/GitHub repository, Markdown + automated web/PDF publishing (`scripts/build_site.py`).
  * *Mechanical & Electrical Architecture Modeling:* Laboratory CAD tools (e.g., SolidWorks/Fusion 360/FreeCAD) and PCB EDA (e.g., KiCad) for mechanical envelope and power/signal harness verification.
  * *Software & Multi-Agent Prototyping:* Linux/ROS 2 (or compatible middleware) development workstations, simulation environment (e.g., Gazebo/Isaac/Webots), and laboratory Wi-Fi/motion-capture testbed.

---

### 2.2 Develop Architecture Viewpoints (Clause 6.4.4.3 b)

Seven viewpoints (aligned with ISO/IEC/IEEE 42010) are selected to address `AC-01`–`AC-08`:

| Viewpoint ID | Viewpoint Name | Concerns Addressed | Model Kinds / Representations | Target Stakeholders |
| ----- | ----- | ----- | ----- | ----- |
| VP-01 | **Context & System Boundary Viewpoint** | `AC-03`, `AC-07`, `AC-08` | System context table, external entity & interface map (`EE-*`, `IF-*`). | `ST1`, `ST2`, `ST3`, `ST4`, `ST5` |
| VP-02 | **Functional & Logical Decomposition Viewpoint** | `AC-02`, `AC-03`, `AC-06` | Logical entity breakdown (`AE-01`–`AE-12`), function-to-entity allocation (`SF-*` → `AE-*`). | `ST1`, `ST3` |
| VP-03 | **Physical & Hardware Architecture Viewpoint** | `AC-01`, `AC-02`, `AC-07` | Modular chassis/stack layout, compute/MCU split, mechanical & electrical expansion interfaces, per-robot BOM envelope. | `ST2`, `ST3`, `ST4` |
| VP-04 | **Software & Control Architecture Viewpoint** | `AC-02`, `AC-03`, `AC-06`, `AC-08` | Layered onboard/offboard software stack, real-time control vs. high-level autonomy split, SDK/API & version-control boundaries. | `ST1`, `ST3`, `ST5` |
| VP-05 | **Communication, Data & Interface Viewpoint** | `AC-03`, `AC-06` | Internal interface matrix (`IIF-01`–`IIF-12`), network topology, telemetry/logging data pipeline, time synchronization. | `ST3`, `ST4`, `ST5` |
| VP-06 | **Power, Energy & Safety Viewpoint** | `AC-04`, `AC-05` | Power distribution tree, hot-swap UPS/hold-up rail, hardware E-stop cutoff path (≤ 100 ms), BMS & thermal protection. | `ST2`, `ST3`, `ST4` |
| VP-07 | **Deployment & Fleet Operations Viewpoint** | `AC-01`, `AC-03`, `AC-05`, `AC-08` | Operational mode topology (Manual, Single-Agent, Full-Fleet ≥ 10 robots), charging/battery-swap workflow, operator station layout. | `ST2`, `ST4` |

---

### 2.3 Develop Models and Views of Candidate Architectures (Clause 6.4.4.3 c)

#### 2.3.1 System Context & External Interface Refinement (`VP-01`)

The architectural boundary aligns 1-to-1 with SyRS Section 2.2 (`EE-01`–`EE-11` and `IF-01`–`IF-08`) and refines each external interface into concrete architectural channels:

| External Interface | External Entity | Primary Architectural Endpoint(s) | Architectural Channel / Medium (Baseline Concept) |
| ----- | ----- | ----- | ----- |
| `IF-01` User Interface | `EE-01`–`EE-05` | `AE-09` (Operator Station & GUI), `AE-06` (Safety & E-Stop) | Web/Desktop Fleet GUI + handheld/wireless teleop controllers + physical robot E-stop button & status LEDs/buzzer. |
| `IF-02` Physical Interface | `EE-06` (Operating Env.) | `AE-01` (Mobility & Chassis), `AE-07` (Modular Payload Bay) | Wheel/floor contact, chassis bumpers/guards, onboard perception sensors, and modular end-effector mounts. |
| `IF-03` Communication Interface | `EE-07` (Comm. Infra.) | `AE-05` (Wireless Comm. Subsystem), `AE-08` (Fleet Coord. Server) | Dedicated lab Wi-Fi 5/6 AP (5 GHz preferred to avoid 2.4 GHz congestion) + optional peer-to-peer/UWB/ESP-NOW link. |
| `IF-04` Power Interface | `EE-08` (Lab AC Power) | `AE-11` (Charging & Energy Station) | Standard 220 V AC lab mains feeding regulated multi-port DC battery chargers with overcurrent/thermal protection. |
| `IF-05` Charging Interface | `EE-09` (Charging/Swap) | `AE-03` (Power, BMS & Hot-Swap) | Keyed, polarity-protected quick-disconnect battery pack interface (e.g., XT30/XT60 + BMS balance/telemetry connector). |
| `IF-06` Dev & Testing Interface | `EE-10` (Lab Facilities) | `AE-02` (Onboard Compute & MCU), `AE-12` (DevOps & Config Mgmt) | USB-C/SWD debug & flashing ports, SSH/Ethernet dev access, bench power test point, and 3D-printable/laser-cut mechanical datum. |
| `IF-07` Collaboration Interface | `EE-05` (Collaborator) | `AE-04` (Onboard Software Stack), `AE-12` (DevOps & Config Mgmt) | Documented ROS 2 topic/service/action APIs, Python/C++ SDK, containerized dev environment, and open lab Git repository. |
| `IF-08` External Positioning Interface | `EE-11` (Positioning Infra.) | `AE-05` (Wireless Comm.), `AE-08` (Fleet Coord. Server) | Low-latency UDP/VRPN/ROS 2 bridge ingesting external pose (e.g., OptiTrack/Vicon MoCap or UWB/fiducial anchors) into robot localization frame. |

#### 2.3.2 Architectural Entities Decomposition (`VP-02` & `VP-03`)

To bridge the 10 logical System Elements (`SE-01`–`SE-10`) in the SyRS to implementable hardware and software subsystems, the system is decomposed into **12 Architectural Entities (`AE-01`–`AE-12`)**:

| Entity ID | Architectural Entity | Domain | Parent SyRS SE | Architectural Responsibilities |
| ----- | ----- | :---: | :---: | ----- |
| AE-01 | **Modular Chassis & Mobility Subsystem** | Hardware (Onboard) | `SE-01` | Structural frame (3D-printed/laser-cut/extrusion), drive train (motors, gearboxes, wheels, encoders), wheel-level odometry, physical safety guards, and standardized top/side mounting grid. |
| AE-02 | **Dual-Tier Onboard Compute & Embedded Control** | Hardware (Onboard) | `SE-01`, `SE-03` | Real-time MCU (low-level PID motor control, encoder/IMU reading, battery ADC/BMS polling, hardware safety watchdog) + High-level SBC or Wi-Fi SoC (autonomy, middleware, telemetry logging). |
| AE-03 | **Power Distribution, BMS & Hot-Swap Hold-Up** | Hardware (Onboard) | `SE-01`, `SE-09` | Swappable battery pack + BMS (voltage, current, temp, SoC), regulated logic/payload power rails (5 V / 3.3 V / 12 V), overcurrent/thermal fuses, and auxiliary hold-up cell/supercapacitor keeping compute/volatile storage alive during ≤ 2 min battery swap (`SYS-D-023`). |
| AE-04 | **Onboard Software & Autonomy Stack** | Software (Onboard) | `SE-02`, `SE-05` | Hardware abstraction layer (HAL), motor/kinematics controller, state estimation/localization fusion, navigation/obstacle avoidance, operating-mode state machine (Manual / Single-Agent / Full-Fleet), and plugin/SDK hooks. |
| AE-05 | **Wireless Communication & Networking Subsystem** | HW/SW (Onboard) | `SE-04` | Wireless transceiver, robot-to-robot and robot-to-server messaging, QoS/retransmission policy, heartbeat generation, link-quality monitoring, and communication-loss fail-safe trigger. |
| AE-06 | **Safety, E-Stop & Diagnostics Subsystem** | HW/SW (Cross-cut) | `SE-01`, `SE-09` | Hardware E-stop switch + software safety relay cutting motor power rail within **≤ 100 ms** (`STR-29`), power-on self-test (POST) diagnostics (`STR-18`), local visual/audible fault alerts (≤ 500 ms, `STR-25`). |
| AE-07 | **Standardized Modular Payload & Expansion Bay** | HW/SW (Onboard) | `SE-01`, `SE-03` | Standardized mechanical mounting grid + keyed electrical expansion connector (regulated power + UART/I2C/SPI/USB/CAN) + plug-and-play software driver template enabling ≤ 4 h sensor/actuator integration (`CPP-09`). |
| AE-08 | **Fleet Coordination & Mission Server** | Software (Offboard) | `SE-04`, `SE-05`, `SE-06` | Central/hybrid coordination node supporting ≥ 10 robots: fleet registry, task allocation/reassignment, external positioning (`IF-08`) relay, cooperative mission orchestration, and fleet availability/energy scheduling. |
| AE-09 | **Operator Station & Fleet GUI** | Software (Offboard) | `SE-08` | Graphical user interface displaying per-robot pose, battery SoC, link quality, mission state, and alerts (`STR-28`); parameter configuration (`STR-08`); remote mode switching (`STR-19`); multi-operator teleoperation routing (`STR-32`). |
| AE-10 | **Research Data Acquisition & Logging Subsystem** | Software (Onboard + Offboard) | `SE-07` | Time-synchronized (NTP/PTP/clock-offset) telemetry capture at ≥ 10 Hz (`CPP-06`), onboard non-volatile local log recording (`STR-15`), offboard aggregation, structured export (e.g., MCAP/ROS bag/CSV), and fleet utilization metrics (`STR-23`). |
| AE-11 | **Shared Charging & Battery-Swap Infrastructure** | Hardware (Offboard) | `SE-06`, `SE-09` | Shared multi-port laboratory charging rack, spare pre-charged battery pool, thermal/electrical safety enclosures, and battery health/inventory tracking supporting continuous 10-robot fleet operations. |
| AE-12 | **Configuration, Version & Maintenance Framework** | Process / Software | `SE-09`, `SE-10` | Git-based source/firmware repository (`STR-26`), version-tagged software & parameter releases (`STR-21`), automated OTA/batch deployment scripts for ≥ 10 robots, complete BoM & schematics (`STR-03`, `STR-27`). |

#### 2.3.3 Internal Interfaces Definition (`VP-05`)

| Interface ID | Connected Entities | Interface Type | Signals / Data / Energy Exchanged | Key Architectural Constraints |
| ----- | ----- | :---: | ----- | ----- |
| IIF-01 | `AE-01` ↔ `AE-02` | Electrical / Mechanical | Motor PWM/direction commands, quadrature encoder pulses, IMU I2C/SPI data, chassis mounting. | Deterministic control loop ≥ 50–100 Hz; tool-accessible connectors (`CPP-10`). |
| IIF-02 | `AE-03` → `AE-01`, `AE-02`, `AE-07` | Electrical (Power) | Switched motor power bus (via `AE-06` cutoff), regulated logic bus (5 V/3.3 V with hot-swap hold-up), fused payload power bus. | Isolated logic rail must survive 120 s main-battery removal (`SYS-D-023`). |
| IIF-03 | `AE-03` ↔ `AE-02` | Electrical (Data) | Battery voltage, current, temperature, SoC, BMS fault flags (I2C/SMBus/UART/ADC). | Sampled ≥ 1–10 Hz for low-battery alerts (`STR-17`, `STR-25`). |
| IIF-04 | `AE-06` → `AE-01`, `AE-03` | Electrical (Safety) | Hardware E-stop loop & MCU safety-enable signal driving high-side MOSFET/relay on motor power bus. | Motor power disconnected in **≤ 100 ms** (`STR-29`); logic power stays alive for diagnostics/logging. |
| IIF-05 | `AE-02` ↔ `AE-04` | Software / Serial | High-level velocity/trajectory commands down; odometry, IMU, current, voltage, fault status up (e.g., micro-ROS / UART binary protocol / SPI). | Low-latency (< 20 ms), checksum-protected, deterministic watchdog timeout. |
| IIF-06 | `AE-07` ↔ `AE-02`, `AE-04` | Mech / Elec / SW | Standardized bolt pattern, keyed expansion header (5 V/12 V + USB/UART/I2C/CAN), standardized sensor/actuator driver API. | Integration of compatible payload in **≤ 4 hours** (`CPP-09`); no chassis cutting (`STR-05`). |
| IIF-07 | `AE-04` ↔ `AE-05` | Software (Network) | ROS 2 DDS topics/services (or lightweight MQTT/UDP/Zenoh), heartbeats, peer-to-peer coordination messages, mode commands. | Supports ≥ 10 robots at ≥ 10 Hz telemetry (`CPP-01`, `CPP-06`). |
| IIF-08 | `AE-05` ↔ `AE-08` | Wireless Network | Fleet telemetry uplink, mission/task assignments, external pose (`IF-08`) downlink, fleet E-stop broadcast. | Operates over 30 m lab area (`CPP-08`); graceful degradation & local safe-stop on link loss. |
| IIF-09 | `AE-08` ↔ `AE-09` | Software (Local API) | Fleet state stream, operator teleop commands (multi-operator), mission configuration, fault/battery alerts. | Alert latency ≤ 500 ms (`STR-25`); supports simultaneous multi-operator control (`STR-32`). |
| IIF-10 | `AE-04`, `AE-08` → `AE-10` | Software (Data) | Time-stamped electrical, motor, IMU, encoder, pose, health, and fleet utilization records. | Onboard non-volatile log guarantees zero research data loss even during transient RF drops. |
| IIF-11 | `AE-11` ↔ `AE-03` | Physical / Electrical | Swappable battery pack mechanical transfer & charging dock electrical connection. | Manual swap ≤ 120 s (`CPP-05`); keyed connectors prevent reverse polarity. |
| IIF-12 | `AE-12` → `AE-02`, `AE-04`, `AE-08` | Software (DevOps) | Version-tagged firmware images, robot software containers/packages, per-robot calibration/config YAML files. | Every experiment log embeds exact software/config version tag (`STR-21`). |

#### 2.3.4 Candidate System Architectures (`VP-03`, `VP-04`, `VP-05`, `VP-06`)

Four distinct candidate architectures are formulated under the selected `ASC3` (Modular & Extensible) paradigm to explore the primary engineering trade-space (compute tier, drive kinematics, coordination middleware, and the 100,000 THB / 10-robot budget cap):

| Candidate ID | Architecture Name | Onboard Compute & Control (AE-02) | Mobility & Kinematics (AE-01) | Middleware & Coordination (AE-04, AE-05, AE-08) | Est. Unit BOM (THB) | Est. 10-Robot + Infra Total (THB) | Key Characteristics |
| :---: | ----- | ----- | ----- | ----- | :---: | :---: | ----- |
| **ARCH-1** | **MCU-Centric Thin-Robot Architecture** | Single Wi-Fi MCU (e.g., ESP32-S3) handling motor PID, sensors, SD logging, and wireless comms; heavy autonomy offloaded to lab server. | 2-wheel differential drive + caster (low-cost geared DC motors w/ encoders). | Custom UDP/MQTT/micro-ROS to central lab server (centralized autonomy & coordination). | ~3,500–4,500 | ~55,000–65,000 | Lowest cost & power; easily meets 100k THB budget; **limited onboard autonomy/extensibility** for heavy sensors (LiDAR/vision) and weak decentralized MARs research support. |
| **ARCH-2** | **Hybrid SBC + RT-MCU Modular Architecture (Recommended Baseline)** | **Dual-tier:** Real-time MCU (STM32 / RP2040 / ESP32) for deterministic motor PID, BMS, E-stop watchdog + Compact Linux SBC (e.g., Raspberry Pi Zero 2 W / Orange Pi / RPi 4-class) for ROS 2, local logging, and modular payloads. | Modular drive base supporting **2WD differential** default with **interchangeable 4WD / mecanum / omni** wheel-pod option on the same chassis frame. | **ROS 2 + Zenoh/DDS** (configurable centralized, decentralized, or hybrid coordination over 5 GHz Wi-Fi). | ~6,500–7,800 | ~85,000–98,000 | Best balance of real-time determinism, full ROS 2/Linux extensibility (`CPP-09`), decentralized multi-agent capability, and 100k THB budget discipline (requires strict BOM control). |
| **ARCH-3** | **High-Compute Edge-AI Autonomous Architecture** | High-performance AI SBC (e.g., Jetson Orin Nano / RPi 5) + dedicated RT-MCU + onboard 2D LiDAR & RGB-D camera per robot. | 4-wheel holonomic (mecanum/omni) with high-torque brushless/BLDC motors. | Full onboard SLAM + decentralized ROS 2 DDS mesh. | ~18,000–30,000 | ~200,000–320,000 | Maximum onboard autonomy and perception; **severely violates `SC-06` / `STR-06` (100,000 THB cap)** for 10 robots by 2–3×. |
| **ARCH-4** | **Commercial Base + Custom Modular Deck** | Commercial educational robot base (e.g., TurtleBot3 / Yahboom / Pololu 3pi+) + custom lab expansion PCB/SBC deck. | Fixed vendor chassis and drivetrain. | Vendor firmware + ROS 2 wrapper. | ~10,000–25,000 | ~120,000–270,000 | Fast initial bring-up; **violates `SC-06` budget cap** at 10 units and restricts low-level hardware ownership/BoM control (`DSN-03`, `STR-03`). |

> **Architectural Feasibility Note (SyRS Rev 2.3 Action Item):**  
> `ARCH-2` demonstrates that a 10-robot modular fleet with Linux/ROS 2 capability can fit within the **100,000 THB** cap (`SC-06`, `SYS-C-001`) *only if* base-robot sensors rely on affordable onboard sensing (wheel encoders + 6/9-DOF IMU + voltage/current sensors) combined with shared lab localization (`IF-08`, e.g., overhead camera/fiducials or existing lab MoCap) rather than putting an expensive LiDAR/RGB-D camera on all 10 base units. High-cost sensors are instead mounted selectively via the modular payload bay (`AE-07`) when required by a specific experiment.

#### 2.3.5 Functional & Requirement Allocation (`VP-02`)

| Architectural Entity | Allocated SyRS System Functions (SF-*) | Allocated SyRS Requirement Categories (SYS-*) | Related CPP Targets |
| ----- | ----- | ----- | ----- |
| `AE-01` Modular Chassis & Mobility | `SF-03`, `SF-07`, `SF-15`, `SF-22` | `SYS-F-006`, `SYS-P-006`–`SYS-P-011`, `SYS-PE-*`, `SYS-M-001`–`SYS-M-011` | `CPP-02`, `CPP-03`, `CPP-10` |
| `AE-02` Dual-Tier Compute & MCU | `SF-07`, `SF-16`, `SF-18`, `SF-23` | `SYS-F-006`, `SYS-IF-001`–`SYS-IF-006`, `SYS-P-001`–`SYS-P-002` | `CPP-02`, `CPP-06` |
| `AE-03` Power, BMS & Hot-Swap | `SF-13`, `SF-18`, `SF-22` | `SYS-P-003`, `SYS-P-028`, `SYS-D-023`, `SYS-S-005`–`SYS-S-010`, `SYS-M-006`, `SYS-M-010` | `CPP-04`, `CPP-05` |
| `AE-04` Onboard Software & Autonomy | `SF-01`, `SF-04`–`SF-07`, `SF-11`, `SF-27`, `SF-28` | `SYS-F-001`–`SYS-F-006`, `SYS-F-011`, `SYS-F-025`, `SYS-IF-010`–`SYS-IF-015` | `CPP-02`, `CPP-03`, `CPP-09` |
| `AE-05` Wireless Comm. Subsystem | `SF-08`, `SF-20`, `SF-21` | `SYS-F-007`, `SYS-P-022`–`SYS-P-025`, `SYS-IF-007`–`SYS-IF-009` | `CPP-01`, `CPP-06`, `CPP-07`, `CPP-08` |
| `AE-06` Safety, E-Stop & Diagnostics | `SF-21`, `SF-23`, `SF-26` | `SYS-S-001`–`SYS-S-018`, `SYS-P-018`–`SYS-P-021` | — (`STR-29` ≤ 100 ms, `STR-25` ≤ 500 ms) |
| `AE-07` Modular Payload Bay | `SF-03`, `SF-15`, `SF-16`, `SF-17` | `SYS-IF-012`–`SYS-IF-014`, `SYS-M-012`, `SYS-P-026`, `SYS-TR-*` | `CPP-09`, `CPP-10` |
| `AE-08` Fleet Coord. & Mission Server | `SF-09`, `SF-10`, `SF-11`, `SF-12`, `SF-13`, `SF-14` | `SYS-F-008`–`SYS-F-014`, `SYS-P-022` | `CPP-01` |
| `AE-09` Operator Station & GUI | `SF-01`, `SF-02`, `SF-12`, `SF-20`, `SF-27` | `SYS-UI-001`–`SYS-UI-014`, `SYS-F-001`, `SYS-F-002` | `CPP-01` |
| `AE-10` Research Data & Logging | `SF-18`, `SF-19`, `SF-25` | `SYS-D-001`–`SYS-D-024`, `SYS-P-024` | `CPP-06`, `CPP-07` |
| `AE-11` Shared Charging & Swap Infra. | `SF-13`, `SF-22` | `SYS-S-008`–`SYS-S-010`, `SYS-C-001`, `SYS-M-010` | `CPP-05` |
| `AE-12` Config, Version & Maintenance | `SF-15`, `SF-17`, `SF-22`, `SF-24`, `SF-28` | `SYS-CM-*`, `SYS-DOC-*`, `SYS-TR-*`, `SYS-C-001` | `CPP-09`, `CPP-10` |

---

### 2.4 Relate the Architecture to Design (Clause 6.4.4.3 d)

To ensure a clean handoff to the **Design Definition Process (Clause 6.4.5)**, the architecture establishes the following design enablers and mandatory interface baselines:

1. **Mechanical Standard (`ICD-MECH`, Owned by `AE-01` & `AE-07`):** Define a fixed M3 mounting-hole grid (e.g., 20 mm pitch) on the top deck, a standardized quick-release battery compartment, and tool-accessible fastener clearances so any module can be replaced in ≤ 15 min (`CPP-10`) using standard hex keys/screwdrivers.
2. **Electrical Power & Safety Standard (`ICD-ELEC`, Owned by `AE-03` & `AE-06`):** Separate the **Motor Power Bus** (switched by hardware E-stop MOSFET/relay, ≤ 100 ms cutoff) from the **Logic Power Bus** (backed by a small hot-swap Li-ion/LiFePO4 hold-up cell or supercapacitor circuit with ideal-diode OR-ing) and a fused **Payload Expansion Bus** (5 V / VBAT).
3. **Embedded-to-SBC Protocol (`ICD-HAL`, Owned by `AE-02` & `AE-04`):** Define a versioned serial/micro-ROS message contract between the RT-MCU and SBC carrying velocity setpoints, encoder ticks, IMU readings, bus voltage/current, BMS telemetry, E-stop state, and heartbeat watchdogs.
4. **Fleet & Research API Standard (`ICD-SW`, Owned by `AE-04`, `AE-08`, `AE-10`):** Standardize ROS 2 namespaces (`/robot_<id>/cmd_vel`, `/robot_<id>/odom`, `/robot_<id>/telemetry`, `/robot_<id>/status`, `/fleet/estop`) and MCAP/CSV log schemas so external collaborators (`ST5`) and student cohorts (`ST1`) can plug in new algorithms without modifying core drivers.

---

### 2.5 Assess Architecture Candidates (Clause 6.4.4.3 e)

#### 2.5.1 Architecture Evaluation Criteria

| Criterion ID | Evaluation Criterion | Weight | Aligned Drivers |
| :---: | ----- | :---: | ----- |
| AEC-01 | **Total Cost Feasibility (≤ 100,000 THB for ≥ 10 Robots + Infra)** | 20% | `AC-01`, `SC-06`, `SYS-C-001` |
| AEC-02 | **Hardware & Software Modularity / Extensibility** | 15% | `AC-02`, `QC-08`, `CPP-09`, `CPP-10` |
| AEC-03 | **Multi-Agent Scalability & Coordination Flexibility** | 15% | `AC-03`, `QC-04`, `CPP-01`, `CPP-06`–`CPP-08` |
| AEC-04 | **Operational Safety & Deterministic E-Stop** | 15% | `AC-04`, `SC-07`, `QC-01`, `STR-29` |
| AEC-05 | **Power Endurance & Hot-Swap Feasibility** | 10% | `AC-05`, `QC-05`, `CPP-04`, `CPP-05` |
| AEC-06 | **Research Data Integrity & Reproducibility** | 10% | `AC-06`, `QC-06`, `QC-10`, `STR-15`, `STR-21` |
| AEC-07 | **In-House Manufacturability & Lab Maintainability** | 10% | `AC-07`, `SC-02`–`SC-05`, `QC-07` |
| AEC-08 | **Usability & External Collaborator Adoption** | 5% | `AC-08`, `QC-11`, `STR-11` |

#### 2.5.2 Candidate Architecture Trade-Off Matrix (Preliminary)

*Scoring scale: **1** = Does Not Meet / Unacceptable, **2** = Marginal, **3** = Acceptable, **4** = Good, **5** = Strong. Weighted Score = Σ (Weight × Score).*

| Criterion ID | Weight | ARCH-1 (MCU-Centric) | ARCH-2 (Hybrid SBC + RT-MCU) | ARCH-3 (Edge-AI) | ARCH-4 (Commercial Base) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `AEC-01` Cost Feasibility (≤ 100k THB) | 20% | 5 | 4 | 1 *(Fail)* | 1 *(Fail)* |
| `AEC-02` Modularity & Extensibility | 15% | 2 | 5 | 5 | 2 |
| `AEC-03` Multi-Agent Scalability | 15% | 3 | 5 | 5 | 3 |
| `AEC-04` Safety & Deterministic E-Stop | 15% | 4 | 5 | 4 | 3 |
| `AEC-05` Endurance & Hot-Swap | 10% | 4 | 4 | 2 | 2 |
| `AEC-06` Data Integrity & Reproducibility | 10% | 3 | 5 | 5 | 3 |
| `AEC-07` Lab Manufacturability | 10% | 5 | 4 | 3 | 2 |
| `AEC-08` Usability & Collaborator SDK | 5% | 2 | 5 | 5 | 4 |
| **Weighted Score (Max 5.00)** | **100%** | **3.65** | **4.60 (Preferred)** | **3.55** *(Budget Fail)* | **2.30** *(Budget Fail)* |

**Preliminary Selection:** **`ARCH-2` (Hybrid SBC + RT-MCU Modular Architecture)** is selected as the **Preferred Candidate Architecture** for detailed design trade studies, subject to closing the open Architecture Decision Records (`ADR-01`–`ADR-08`) and confirming a detailed per-robot BOM ≤ 7,500 THB.

#### 2.5.3 Architecture Decision Records (ADRs) — Open & Proposed

| ADR ID | Decision Topic | Proposed Direction | Alternatives Considered | Status | Linked Drivers |
| :---: | ----- | ----- | ----- | :---: | ----- |
| ADR-01 | **Onboard Compute Tier (`AE-02`)** | Dual-tier: STM32/ESP32 RT-MCU + compact Linux SBC (e.g., RPi Zero 2 W / Orange Pi Zero 3 / RPi 4). | Single ESP32-S3 MCU (`ARCH-1`); Jetson Orin Nano (`ARCH-3`). | **Proposed** — Verify CPU/RAM load with ROS 2 & BOM cost | `AC-01`, `AC-02`, `CPP-06` |
| ADR-02 | **Base Locomotion Kinematics (`AE-01`)** | Modular drive mount defaulting to 2WD differential drive; optional 4WD/mecanum pod for holonomic experiments. | Mandatory 4WD mecanum on all 10 units (higher motor/driver/battery cost). | **Open — Trade Study** (Confirm SyRS holonomic & 15° incline feasibility vs. 100k THB cap) | `AC-01`, `CPP-02`, `CPP-03` |
| ADR-03 | **Battery Chemistry & Hot-Swap Hold-Up (`AE-03`)** | Swappable 3S/4S LiFePO4 or protected Li-ion pack + dedicated 5 V logic hold-up circuit (small backup cell + ideal-diode OR-ing) keeping SBC alive during ≤ 120 s swap. | Supercapacitor-only hold-up (limited 120 s capacity at 5 V/1 A); dual full-size hot-swap batteries (heavy/costly). | **Proposed** — Bench-test 120 s hold-up & thermal safety | `AC-04`, `AC-05`, `CPP-04`, `CPP-05`, `SYS-D-023` |
| ADR-04 | **Communication & Middleware Stack (`AE-05`)** | ROS 2 over 5 GHz lab Wi-Fi using **Zenoh** (or tuned CycloneDDS with discovery server) to prevent multicast storms at ≥ 10 robots. | Default ROS 2 UDP multicast DDS; custom raw UDP/MQTT protocol. | **Proposed** — Benchmark 10-robot 10 Hz load & PDR | `AC-03`, `CPP-01`, `CPP-06`–`CPP-08` |
| ADR-05 | **Hardware E-Stop Architecture (`AE-06`)** | Dual-input safety latch (physical mushroom/pushbutton on chassis + wireless/software watchdog trip) opening high-side motor power MOSFET/relay in ≤ 100 ms while preserving logic power. | Software-only motor disable (non-compliant with `STR-29`); full main-power kill switch (loses diagnostic telemetry/logs). | **Proposed** — Verify ≤ 100 ms cutoff on oscilloscope | `AC-04`, `STR-29`, `QC-01` |
| ADR-06 | **Localization Strategy (`AE-04`, `IF-08`)** | Wheel odometry + IMU fusion onboard, corrected by shared external positioning (`IF-08`: lab MoCap or overhead AprilTag/UWB) for ≤ 10 cm accuracy (`CPP-03`); optional onboard LiDAR via `AE-07`. | Onboard 2D LiDAR SLAM on all 10 robots (exceeds 100k THB budget). | **Open — Trade Study** (Confirm lab MoCap/camera availability) | `AC-01`, `CPP-03`, `IF-08` |
| ADR-07 | **Research Data Logging & Packet Loss (`AE-10`)** | Dual-path logging: 100% lossless local non-volatile recording (onboard SD/eMMC) + live ≥ 10 Hz wireless telemetry stream with NTP/chrony clock sync. | Wireless-only logging (vulnerable to RF drops; cannot guarantee `CPP-07` 100% delivery). | **Proposed** — Align `CPP-07` wording with stakeholders | `AC-06`, `CPP-06`, `CPP-07`, `STR-15` |
| ADR-08 | **Shared Charging & Fleet Energy Topology (`AE-11`)** | 10 robots + 5–10 spare battery packs + shared 4-to-6-port lab charging rack (manual swap ≤ 120 s) with software battery-cycle tracking. | 10 autonomous docking stations (complex & costly); 10 dedicated individual chargers. | **Proposed** — Size spare pack count for continuous lab sessions | `AC-01`, `AC-05`, `CPP-05` |

#### 2.5.4 Key Architectural Risks & Mitigations

| Risk ID | Architectural Risk | Likelihood / Impact | Mitigation Strategy |
| :---: | ----- | :---: | ----- |
| AR-01 | **100,000 THB Budget Overrun at 10-Robot Scale (`SC-06`):** SBC + 4-motor holonomic drive + BMS + hot-swap + shared infra could exceed 100k THB. | High / High | Enforce target BOM budget of ≤ 7,500 THB/robot; default to 2WD differential (`ADR-02`), compact SBC (`ADR-01`), and shared external localization (`ADR-06`); validate BOM before procuring full 10-unit batch (build 2-unit prototype first). |
| AR-02 | **Wi-Fi Multicast Congestion & Packet Drops (`CPP-07`):** Standard ROS 2 DDS multicast degrades rapidly with ≥ 10 robots on lab Wi-Fi. | High / Medium | Adopt Zenoh router or DDS Discovery Server (`ADR-04`), dedicate a 5 GHz lab AP, and guarantee 100% research data capture via onboard non-volatile logging (`ADR-07`). |
| AR-03 | **Hot-Swap Voltage Brownout (`SYS-D-023`):** Switching from main battery to hold-up rail can cause SBC reboot if transient droop occurs. | Medium / High | Use an ideal-diode OR-ing controller with bulk capacitance and dedicated 5 V boost/buck hold-up rail (`ADR-03`); verify on bench with oscilloscope during 50 consecutive swaps. |
| AR-04 | **Lithium Battery Thermal/Electrical Hazard (`SC-07`):** High-rate charging, reverse polarity, or mechanical impact in shared indoor lab. | Low / Critical | Require protected battery packs (or LiFePO4 chemistry), keyed connectors (`IF-05`), inline fuses, thermal cutoffs, and fire-safe LiPo charging bags/enclosures (`AE-11`). |
| AR-05 | **SBC-to-MCU Control Latency or Desync:** Linux OS jitter affecting motor control stability. | Medium / Medium | Isolate all hard real-time PID loops, encoder counting, and E-stop watchdogs on the dedicated RT-MCU (`AE-02`); SBC sends only high-level velocity/pose commands (`IIF-05`). |
| AR-06 | **Fleet Software Drift Across 10 Robots (`STR-21`):** Manual updates leading to inconsistent firmware/configs across units. | Medium / Medium | Implement automated Ansible/SSH or container-based deployment scripts and Git release tags (`AE-12`), logging exact Git SHA in every experiment file. |

---

### 2.6 Manage the Selected Architecture (Clause 6.4.4.3 f)

* **Baseline Control:** This worksheet and its associated interface control definitions (`ICD-MECH`, `ICD-ELEC`, `ICD-HAL`, `ICD-SW`) are maintained under Git version control in this repository. Once `ADR-01`–`ADR-08` are resolved and a 2-unit engineering prototype validates the BOM, hot-swap rail, and E-stop timing, the architecture will be promoted from **Initial Draft (Rev 0.1)** to **Baselined (Rev 1.0)** via stakeholder review (`ST1`–`ST4`) and Git tag.
* **Change Management:** Any change affecting `AE-01`–`AE-12`, external interfaces `IF-01`–`IF-08`, internal interfaces `IIF-01`–`IIF-12`, or `SC-06` (budget) / `SC-07` (safety) requires updating the corresponding ADR and verifying bidirectional traceability back to `SyRS` (`SYS-*`) and `StRS` (`STR-*`).

---

## Appendix A: ISO/IEC/IEEE 15288:2023 Tailored Conformance Assessment

### A.1 Tailoring Context & Lab Prototype Profile (Clause 4.3 & Annex A)

In accordance with **ISO/IEC/IEEE 15288:2023 Clause 4.3 (Tailored conformance)** and **Annex A (Tailoring process, A.2.3)**, the Architecture Definition Process (Clause 6.4.4) is tailored for a **university research laboratory robotic prototype** (BRAIN Robotics Laboratory, IST, VISTEC):

* **Circumstances influencing tailoring (A.2.3 a):** Academic prototype scale (≥ 10 robots), strict 100,000 THB budget (`SC-06`), small student/researcher engineering team, and iterative prototype-driven validation (2-robot pilot before 10-robot batch).
* **Critical properties preserved without reduction (A.2.3 b):** Hardware safety cutoff (`ADR-05`, ≤ 100 ms), lithium battery protection (`AR-04`), modular expansion interfaces (`AE-07`, `IIF-06`), and full traceability to `SyRS` (`SE-*`, `SF-*`, `SYS-*`, `CPP-*`).
* **Tailored simplifications (A.2.3 d–e):** Formal enterprise MBSE tooling (SysML/DoDAF/UPDM repositories) is replaced by structured Markdown architecture views, interface tables, ADRs, and native CAD/KiCad/ROS 2 artifacts stored in Git.

### A.2 Process Outcomes Conformance Check (Clause 6.4.4.2)

| Outcome ID | ISO/IEC/IEEE 15288:2023 Clause 6.4.4.2 Outcome | Status | Evidence & Tailoring Notes |
| :---: | ----- | :---: | ----- |
| 6.4.4.2 a) | Stakeholder concerns are addressed by the architecture. | **Conformant (Draft)** | Section 2.1.2 defines `AC-01`–`AC-08` mapped to `ST1`–`ST5`, `SC-*`, `QC-*`, and `CPP-*`. |
| 6.4.4.2 b) | Architecture viewpoints, views, and models of the system are developed. | **In Progress** | Section 2.2 defines 7 ISO 42010 viewpoints (`VP-01`–`VP-07`); tabular views are drafted in Section 2.3; visual block/schematic/deployment diagrams remain to be added prior to Rev 1.0 baseline. |
| 6.4.4.2 c) | Context, boundaries, and external interfaces of the system are defined. | **Conformant** | Section 2.3.1 refines `EE-01`–`EE-11` and `IF-01`–`IF-08` into architectural channels aligned with SyRS §2.2. |
| 6.4.4.2 d) | Architecture entities and relationships between entities are defined. | **Conformant (Draft)** | Sections 2.3.2–2.3.3 define `AE-01`–`AE-12` and internal interfaces `IIF-01`–`IIF-12`. |
| 6.4.4.2 e) | Allocation of concepts, properties, characteristics, behaviors, functions, or constraints to architectural entities is defined. | **Conformant (Draft)** | Section 2.3.5 allocates `SF-01`–`SF-28`, `SYS-*` categories, and `CPP-01`–`CPP-10` to `AE-01`–`AE-12`. |
| 6.4.4.2 f) | Rationale for architecture decisions and selection of the architecture is recorded. | **In Progress** | Section 2.5 evaluates `ARCH-1`–`ARCH-4` and logs `ADR-01`–`ADR-08`; open trade studies (`ADR-02`, `ADR-06`, BOM check) must be closed before baseline. |
| 6.4.4.2 g) | Enabling systems or services needed for architecture definition are available. | **Tailored Conformant** | Section 2.1.3 identifies lab CAD, KiCad, ROS 2/simulation, and Git/Markdown web/PDF tooling. |
| 6.4.4.2 h) | Traceability of the architecture to stakeholder concerns and system requirements is established. | **Conformant (Draft)** | Bidirectional traceability established across `BA (ASC3)` → `StRS (ST, STR, CPM)` → `SyRS (SE, SF, SYS, CPP)` → `SAD (AC, AE, IIF, ADR)`. |

### A.3 Conformance Summary & Remaining Actions

* **Overall Status:** **Initial Draft (Rev 0.1) — Structurally Aligned with ISO/IEC/IEEE 15288:2023 Clause 6.4.4; Pending Trade Studies, Visual View Diagrams, and Baseline Sign-off.**

**Remaining actions to reach Revision 1.0 Baseline:**

1. Complete the **2-robot pilot BOM & cost trade study** (`ADR-01`, `ADR-02`, `ADR-06`, `AR-01`) to verify that 10 robots + shared infrastructure fit within the 100,000 THB cap (`SC-06`).
2. Add visual architecture diagrams (Context Diagram, Hardware/Power Block Diagram, Software/ROS 2 Node Graph, and Fleet Deployment Diagram) to complete `VP-01`–`VP-07`.
3. Bench-verify critical architectural risk items: ≤ 100 ms hardware E-stop cutoff (`ADR-05`), 120 s hot-swap hold-up rail (`ADR-03`), and 10-robot 10 Hz wireless telemetry load (`ADR-04`).
4. Draft detailed Interface Control Documents (`ICD-MECH`, `ICD-ELEC`, `ICD-HAL`, `ICD-SW`) and obtain formal review/sign-off from `ST1`–`ST4`.

---

**End of System Architecture Definition Process Worksheet — Revision 0.1 (Initial Draft)**
