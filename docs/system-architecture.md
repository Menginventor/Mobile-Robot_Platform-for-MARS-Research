# System Architecture Description (SAD)

**Entity of Interest (EoI):** Mobile Robot Platform for Multi-Agent Robotic System Research  
**Organization:** BRAIN Robotics Laboratory, School of Information Science and Technology (IST), VISTEC  
**Standard Conformance:** ISO/IEC/IEEE 42010:2022 (Architecture Description) & ISO/IEC/IEEE 15288:2023 (Clause 6.4.4)  
**Document Status:** Working Draft  
**Revision:** 1.0  
**Date of Issue:** 2026-12-17  

---

## 1. Architecture Description Identification and Overview (ISO 42010 §6.1)

### 1.1 Entity of Interest (EoI) and Expected Environment

* **Entity of Interest (EoI):** The **Mobile Robot Platform for Multi-Agent Robotic System (MARS) Research**, comprising an initial fleet of at least 10 modular mobile robots built on a **3+1 stacked PCB hardware architecture** (`PCB-01` Base Module, `PCB-02` Smart Power Module, `PCB-03` High-Level Navigation Hat, and reserved `PCB-04` AUX expansion slot), onboard ESP32 embedded firmware, a zero-install Mobile/Web BLE Operator Application, a High-Level Control API (Wi-Fi / BLE / ESP-NOW), an offboard Fleet Coordination & Research Host, research data logging infrastructure, and a shared parallel DC charging & swappable battery pool.
* **Expected Environment:** The EoI is situated within five interacting environmental contexts defined in `StRS §2.3.1.3` and `SyRS §2.2.2`:
  1. **Development Environment (`EE-10`):** BRAIN Robotics Laboratory benches, KiCad EDA, ESP-IDF/PlatformIO/Arduino toolchains, FDM/SLA 3D printers, laser cutters, and soldering/crimping stations (`SC-02`–`SC-05`).
  2. **Integration & Testing Environment (`EE-10`):** Laboratory test rigs, oscilloscopes, regulated bench power supplies, and fixture jigs used to verify PCB bring-up, E-stop timing, and multi-robot integration.
  3. **Physical Operating Environment (`EE-06`):** Indoor human-shared laboratory floors (flat/rigid surfaces and up to 15° inclines, 30 m × 30 m nominal arena) containing obstacles, restricted areas, and experimental payloads for region sweeping, cooperative object transportation, cooperative mobility, and multi-agent navigation.
  4. **Communication & Positioning Environment (`EE-07`, `EE-11`):** 2.4 GHz laboratory Wi-Fi AP infrastructure, direct BLE and ESP-NOW RF space, and interchangeable external positioning systems (overhead projector optical patterns, UWB anchors, or OptiTrack motion-capture).
  5. **Electrical Power & Organizational Environment (`EE-08`, `EE-09`, `SC-01`, `SC-06`, `SC-07`):** Laboratory AC mains feeding a shared parallel DC charging supply, swappable lithium battery handling zones, VISTEC IST laboratory safety/governance policies, and a strict **≤ 100,000 THB** initial fleet budget cap.

### 1.2 Intended Purpose of this Architecture Description

In accordance with **ISO/IEC/IEEE 42010:2022 Clause 6.1**, this Architecture Description (AD) expresses the fundamental concepts, structural and behavioural properties, and governing principles of the MARS Mobile Robot Platform to:

1. Translate the selected Business Analysis solution class (`ASC3` — Modular and Extensible Robotic Architecture), Stakeholder Requirements (`StRS Rev 2.3`), and System Requirements (`SyRS Rev 2.3`, 176 `SYS-*` requirements) into a rigorous, multi-view architecture.
2. Provide a shared contract among stakeholders (`ST1`–`ST5`) prior to **PCB layout freeze (`PCB-01`–`PCB-03`)**, embedded firmware implementation, Web BLE app development, and High-Level Radio API design.
3. Establish verifiable correspondences across views, view components, upstream requirements, and the companion **Architecture Decision Records (`DOC-05 / ADR`)**.
4. Support architecture evaluation, risk mitigation, 2-unit pilot verification, and 10-robot batch procurement under the 100,000 THB budget cap.

### 1.3 Identifying and Supplementary Information

| Attribute | Value |
| ----- | ----- |
| **Document ID** | `DOC-04 / SAD` |
| **Version / Status** | Revision `1.0` — Working Draft (ISO/IEC/IEEE 42010:2022 Conforming Baseline Candidate) |
| **Date of Issue** | `2026-12-17` |
| **Issuing Organization** | BRAIN Robotics Laboratory, School of Information Science and Technology (IST), VISTEC |
| **Authors / Architects** | MARS Systems Engineering & Hardware/Firmware Team (`ST3`) |
| **Reviewers** | Lab Advisor (`ST1`), Project Owner (`ST2`), Lead Operators (`ST4`) |
| **Approving Authority** | Lab Advisor (`ST1`) & Project Owner (`ST2`) |
| **Configuration Management** | Git repository (`docs/system-architecture.md`), synchronized with `docs/architecture-decisions.md` (`DOC-05 / ADR`) and published via `scripts/build_site.py` |
| **Companion AD Work Product** | `DOC-05 / ADR` — *Architecture Decision Records*, Revision `1.0` (`docs/architecture-decisions.md`) |

#### Change History

| Revision | Date | Status | Summary of Changes |
| :---: | :---: | :---: | ----- |
| `0.1` | 2026-12-02 | Initial Draft | Initial ISO/IEC/IEEE 15288:2023 Clause 6.4.4 worksheet defining the 3-tier control stack, 3+1 PCB stack (`PCB-01`–`PCB-04`), `AE-01`–`AE-12`, `IIF-01`–`IIF-12`, `ARCH-1`–`ARCH-4` trade study, and 176-requirement milestone allocation (`MS-1`–`MS-5`, `DOC-INFO`). |
| `1.0` | 2026-12-17 | Working Draft | Reconstructed to full **ISO/IEC/IEEE 42010:2022** conformance (Clauses 4, 6, 8 & Annex B): formalized Stakeholder Perspectives (`SP-01`–`SP-06`), interrogative Concerns (`AC-01`–`AC-08`), Aspects (`ASP-01`–`ASP-07`), versioned Viewpoints (`VP-01`–`VP-07`), Model Kinds (`MK-01`–`MK-08`), Legends (`LEG-01`–`LEG-03`), Views (`VW-01`–`VW-07`), View Components (`VCMP-01`–`VCMP-15`) with architecture diagrams, Correspondences & Correspondence Methods (`CM-01`–`CM-07`, `COR-01`–`COR-08`), and separated full Clause 6.10 ADRs into companion `DOC-05 / ADR`. |

### 1.4 Reference Documents & Standards

* **ISO/IEC/IEEE 42010:2022** — *Software, systems and enterprise — Architecture description* (Normative basis for this AD, viewpoints, model kinds, correspondences, and ADRs).
* **ISO/IEC/IEEE 15288:2023** — *Systems and software engineering — System life cycle processes* (Clause 6.4.4 Architecture Definition).
* **ISO/IEC/IEEE 29148:2018** — *Systems and software engineering — Life cycle processes — Requirements engineering*.
* **DOC-01 / BA:** *Business Analysis Process Worksheet*, Revision 2.3 (`docs/business-analysis.md`).
* **DOC-02 / StRS:** *Stakeholder Needs and Requirements Definition Process Worksheet*, Revision 2.3 (`docs/stakeholder-requirements.md`).
* **DOC-03 / SyRS:** *System Requirements Specification (SyRS)*, Revision 2.3 (`docs/system-requirements.md`).
* **DOC-05 / ADR:** *Architecture Decision Records (ADR)*, Revision 1.0 (`docs/architecture-decisions.md`).

### 1.5 Glossary of Key Architectural Terms

| Term | Definition (ISO/IEC/IEEE 42010:2022 & Project Context) |
| ----- | ----- |
| **Entity of Interest (EoI)** | Subject of an architecture description (§3.12): the MARS Mobile Robot Platform and its supporting fleet/charging infrastructure. |
| **Stakeholder Perspective (`SP-*`)** | Way of thinking about the EoI, especially as it relates to concerns (§3.18). |
| **Concern (`AC-*`)** | Matter of relevance or importance to one or more stakeholders (§3.10), expressed here as interrogative questions. |
| **Aspect (`ASP-*`)** | Part of the EoI's character or nature (§3.9) used to systematically analyze and structure concerns. |
| **Architecture Viewpoint (`VP-*`)** | Set of conventions for creating, interpreting, and using an architecture view to frame one or more concerns (§3.8). |
| **Architecture View (`VW-*`)** | Information part comprising a portion of the AD governed by an architecture viewpoint (§3.7). |
| **View Component (`VCMP-*`)** | Separable portion of one or more architecture views governed by a model kind or legend (§3.19). |
| **Model Kind (`MK-*`)** | Category of model distinguished by its key characteristics and modelling conventions (§3.15). |
| **Legend (`LEG-*`)** | Informal documentation of conventions for non-model-based view components (§3.19 Note 1). |
| **Correspondence (`COR-*`)** | Identified or named relationship between two or more AD elements within or across ADs (§3.11). |
| **Correspondence Method (`CM-*`)** | Rule, practice, or constraint governing AD element correspondences to verify consistency (§5.2.11, §6.9.3). |

### 1.6 Architecture Description Framework (ADF) & Language (ADL) Rationale (§6.10.2)

* **ADF Selection:** This AD does **not** claim adherence to a heavy enterprise ADF (such as UAF, DoDAF, or TOGAF) per ISO 42010:2022 §7.1 ("An AD can adhere to one or more specifications of ADFs, or to no framework specifications"). Instead, it defines a **purpose-built 7-viewpoint set (`VP-01`–`VP-07`)** inspired by Kruchten's 4+1, Rozanski & Woods, and RM-ODP (Annex B.3 & C.7), organized along two ISO 42010 dimensions: **Stakeholder Perspectives (`SP-01`–`SP-06`)** and **Aspects (`ASP-01`–`ASP-07`)**. *Rationale:* Eliminates enterprise-modelling overhead for a small academic robotics team while preserving 100% ISO 42010:2022 Clause 6 & 8 rigor (recorded in `ADR-10`).
* **ADL Selection:** Structured GitHub-Flavored Markdown tables, fenced ASCII block/topology diagrams, KiCad schematics (downstream physical realization), and explicit tabular metamodels (`MK-01`–`MK-08`). *Rationale:* Enables zero-cost Git version control, automated HTML/PDF generation (`scripts/build_site.py`), and universal readability across all laboratory stakeholders (`ST1`–`ST5`) without proprietary MBSE licenses (`SC-02`, `SC-06`, `ADR-10`).

---

## 2. Stakeholders, Perspectives, Concerns, and Aspects (ISO 42010 §6.2–6.5)

### 2.1 Identification of Stakeholders & Impact Analysis (§6.2)

| ID | Stakeholder | Role & Life-Cycle Involvement (`StRS §2.1`) | Possible Impacts of Architecture on Current & Future Stakeholders |
| :---: | ----- | ----- | ----- |
| ST1 | **Lab Advisor** | Research direction, technical guidance, supervision (`LC1`, `LC2`, `LC6`, `LC8`). | *Current:* Gains a reusable, well-documented multi-agent research testbed within 100k THB. *Future:* Enables cross-cohort research continuity (`DSN-16`) and seamless addition of new localization/AI payloads via `PCB-03`/`PCB-04` without platform obsolescence. |
| ST2 | **Project Owner** | Objectives, priorities, budget & resource allocation (`LC1`–`LC9`). | *Current:* Directly impacted by BOM cost (`SC-06`), 10-robot procurement lead times, and charging infrastructure sizing. *Future:* Modular PCB sparing reduces replacement cost and extends fleet service life. |
| ST3 | **Engineer** | Hardware/PCB, embedded firmware, software, integration, V&V, maintenance (`LC1`–`LC9`). | *Current:* Must design, bring up, and verify `PCB-01`–`PCB-03`, ESP32 firmware, Web BLE, and Radio API. *Future:* Standardized `ICD-STACK` and `ICD-API` reduce integration effort for new sensors/actuators (`CPP-09` ≤ 4 h, `CPP-10` ≤ 15 min). |
| ST4 | **Operator** | Experiment execution, teleoperation, fleet monitoring, battery swapping, routine maintenance (`LC1`–`LC8`). | *Current:* Benefits from zero-install Web BLE phone/laptop control, ≤ 120 s battery swap (`CPP-05`), and parallel DC charging. *Future:* Protected by ≤ 100 ms E-stop and `PCB-02` OVP/UVP/OTP/OCP hardware safety cutoffs; must follow powered-off battery swap procedure (`ADR-06`). |
| ST5 | **External Collaborator** | Collaborative research, external algorithm/hardware integration (`LC3`, `LC5`, `LC6`). | *Current:* Can connect via open Web BLE app or High-Level Radio API (Wi-Fi/BLE/ESP-NOW) without deep firmware knowledge. *Future:* Open `PCB-03`/`PCB-04` headers allow external teams to plug in custom hats or companion SBCs. |

#### Consideration of Previous Evaluations (§6.2)

1. **Business Analysis Trade Study (`BA Rev 2.3 §3.4`):** Rejected project-specific (`ASC1`), rigid standardized (`ASC2`), and commercial (`ASC4`) approaches in favor of `ASC3` (Modular and Extensible Robotic Architecture). This recommendation directly drives the 3+1 modular PCB stack (`ARCH-1`).
2. **SAD Rev 0.1 Initial Draft Review:** Identified four gaps to resolve prior to Rev 1.0 baseline: (a) lack of formal ISO 42010:2022 perspectives, aspects, view components, and correspondence verification; (b) need for full standalone ADRs with inter-decision relationships; (c) need for visual block diagrams across views; and (d) open circuit/cell-count trade studies (`ADR-03`, `ADR-05`) and alignment of `STR-13`/`SYS-D-023` with powered-off battery replacement (`ADR-06`). Items (a)–(c) are resolved in this revision; item (d) is explicitly tracked as open issues in Views `VW-03`, `VW-06` and `DOC-05 / ADR`.

#### Known Resource Limitations, Constraints & Non-Conformance Disclosure (§6.2, §4)

* **ISO 42010:2022 Clause 4 Conformance Note:** ISO/IEC/IEEE 42010:2022 does not permit "tailoring" for claims of conformance. Accordingly, this AD satisfies all normative requirements of Clauses 6 and 8, and transparently discloses the following **resource limitations** (per §6.2):
  1. *Laboratory Budget & Tooling (`SC-02`, `SC-06`):* No commercial MBSE tool (e.g., Cameo/Capella) is used; models are expressed using Markdown tabular metamodels and ASCII block diagrams, supplemented by KiCad schematics during detailed design.
  2. *Prototype Stage Open Hardware Parameters:* Exact component part numbers for motor current-sense amplifiers (`ADR-03`) and 2S vs. 3S battery/charger ICs (`ADR-05`) remain open pending bench trade studies on Revision A prototypes.
  3. *Known Non-Conformances:* **None** with respect to ISO/IEC/IEEE 42010:2022 Clause 6 (AD), Clause 8.1 (Viewpoints), or Clause 8.2 (Model Kinds). One upstream document consistency discrepancy (`STR-13` / `SYS-D-023` volatile-storage wording vs. `ADR-06`) is explicitly recorded in Section 5.1 (Consistency Analysis).

---

### 2.2 Identification of Stakeholder Perspectives (§6.3)

Six stakeholder perspectives capture the distinct ways stakeholders think about the EoI (present and future):

| ID | Stakeholder Perspective | Associated Stakeholders | Resulting Concerns (`§2.3`) | Governing Viewpoints (`§3.1`) |
| :---: | ----- | :---: | :---: | :---: |
| SP-01 | **Strategic & Research Perspective** — *Research utility, budget envelope, ownership, and cross-cohort longevity.* | `ST1`, `ST2`, `ST5` | `AC-01`, `AC-02`, `AC-06` | `VP-01`, `VP-02`, `VP-03`, `VP-07` |
| SP-02 | **Operational & Fleet Perspective** — *Ease of operation, multi-robot deployment, endurance, and quick turnaround.* | `ST4`, `ST2`, `ST5` | `AC-03`, `AC-05`, `AC-08` | `VP-01`, `VP-04`, `VP-06`, `VP-07` |
| SP-03 | **Logical & Functional Perspective** — *Functional decomposition, 3-tier control logic, and data integrity.* | `ST1`, `ST3` | `AC-02`, `AC-03`, `AC-06` | `VP-01`, `VP-02`, `VP-04`, `VP-05` |
| SP-04 | **Physical & Hardware Engineering Perspective** — *Modular 3+1 PCB stack, lab manufacturability, and mechanical/electrical maintainability.* | `ST3`, `ST4`, `ST2` | `AC-01`, `AC-02`, `AC-07` | `VP-03`, `VP-06` |
| SP-05 | **Technological & Integration Perspective** — *Wireless coexistence, standardized buses, open APIs, and future SBC expansion.* | `ST3`, `ST5`, `ST1` | `AC-02`, `AC-03`, `AC-06`, `AC-08` | `VP-04`, `VP-05` |
| SP-06 | **Safety, Power & Governance Perspective** — *Electrical/lithium battery safety, E-stop determinism, and risk compliance.* | `ST4`, `ST3`, `ST2`, `ST1` | `AC-04`, `AC-05`, `AC-07` | `VP-06`, `VP-07` |

---

### 2.3 Identification of Architecture Concerns (§6.4)

Per ISO/IEC/IEEE 42010:2022 Clause 6.4 Note 3, each concern is formulated as an **interrogative question** and associated many-to-many with stakeholders, perspectives, aspects, and upstream SyRS/StRS drivers:

| ID | Concern Name & Interrogative Formulation | Holding Stakeholders | Perspectives | Related Aspects | Upstream Drivers (`StRS`/`SyRS`) |
| :---: | ----- | :---: | :---: | :---: | ----- |
| AC-01 | **Affordability at 10-Robot Scale:** *How does the architecture deliver ≥ 10 modular robots plus shared charging, localization, and networking infrastructure within ≤ 100,000 THB?* | `ST2`, `ST1`, `ST3` | `SP-01`, `SP-04` | `ASP-02`, `ASP-07` | `SC-06`, `STR-06`, `SYS-C-001`, `CPP-01` |
| AC-02 | **Modular 3+1 PCB Stack & Extensibility:** *How are Base (`PCB-01`), Smart Power (`PCB-02`), Navigation Hat (`PCB-03`), and AUX (`PCB-04`) decoupled so sensors, actuators, or a future SBC integrate without redesigning the base board?* | `ST1`, `ST3`, `ST5` | `SP-01`, `SP-03`, `SP-04`, `SP-05` | `ASP-01`, `ASP-02`, `ASP-07` | `QC-08`, `STR-05`, `STR-07`, `CPP-09`, `CPP-10` |
| AC-03 | **Multi-Modal Wireless Control & Scalability:** *How does the system simultaneously support zero-install Web BLE basic control and scalable Wi-Fi / BLE / ESP-NOW high-level APIs for ≥ 10 coordinated robots over 30 m?* | `ST1`, `ST3`, `ST4`, `ST5` | `SP-02`, `SP-03`, `SP-05` | `ASP-01`, `ASP-03`, `ASP-05` | `QC-04`, `QC-09`, `CR-03`, `CR-05`, `CPP-01`, `CPP-06`–`CPP-08` |
| AC-04 | **Battery Safety, Parallel Charging & Unregulated-Input Protection:** *How does `PCB-02` enforce per-cell OVP/UVP/OTP/OCP, current-controlled parallel charging, and balancing, while preventing raw-battery damage to `PCB-01` and ensuring ≤ 100 ms E-stop cutoff?* | `ST4`, `ST3`, `ST2`, `ST1` | `SP-06` | `ASP-02`, `ASP-03`, `ASP-06` | `SC-07`, `QC-01`, `CR-02`, `CR-08`, `STR-10`, `STR-29` |
| AC-05 | **Continuous Lab Operations & Quick Battery Swap:** *How does the platform achieve ≥ 30 min continuous runtime (`CPP-04`) and ≤ 120 s manual battery replacement (`CPP-05`) between experiments without waiting to recharge?* | `ST4`, `ST2` | `SP-02`, `SP-06` | `ASP-03`, `ASP-06`, `ASP-07` | `QC-03`, `QC-05`, `CR-02`, `CR-10`, `CPP-04`, `CPP-05` |
| AC-06 | **Onboard Sensing, Torque Estimation & Data Integrity:** *How are input V/I, motor current (for torque prediction), IMU, encoders, and pose acquired, synchronized, and logged at ≥ 10 Hz with reproducible version tagging?* | `ST1`, `ST3`, `ST5` | `SP-01`, `SP-03`, `SP-05` | `ASP-01`, `ASP-04`, `ASP-05` | `QC-06`, `QC-10`, `CR-06`, `CR-09`, `STR-14`, `STR-15`, `STR-21` |
| AC-07 | **In-House PCB Manufacturability & Maintainability:** *How are `PCB-01`–`PCB-03` and mechanical assemblies designed for rapid 2/4-layer PCB fabrication (`SC-04`), lab assembly (`SC-02`–`SC-05`), and ≤ 15 min module swap (`CPP-10`)?* | `ST3`, `ST4` | `SP-04`, `SP-06` | `ASP-02`, `ASP-07` | `SC-02`–`SC-05`, `QC-07`, `CR-07`, `CPP-10` |
| AC-08 | **Zero-Friction Operator & Collaborator Usability:** *How can any operator or external collaborator connect from a phone or laptop browser via Web BLE or a documented SDK with minimal setup friction?* | `ST4`, `ST5` | `SP-02`, `SP-05` | `ASP-01`, `ASP-03`, `ASP-05` | `QC-11`, `STR-08`, `STR-18`, `STR-19`, `STR-28`, `STR-32` |

---

### 2.4 Identification of Architecture Aspects (§6.5)

Seven domain aspects partition the character of the EoI and map to applicable concerns:

| ID | Architecture Aspect | Character of EoI Captured | Associated Concerns (`§2.3`) | Evidenced in Views (`§4`) |
| :---: | ----- | ----- | :---: | :---: |
| ASP-01 | **Functional Aspect** | Capabilities, system functions (`SF-01`–`SF-28`), and allocation to architectural entities (`AE-01`–`AE-12`). | `AC-02`, `AC-03`, `AC-06`, `AC-08` | `VW-01`, `VW-02`, `VW-04` |
| ASP-02 | **Structural Aspect** | Physical/logical partitioning into 3+1 PCBs, chassis, offboard nodes, and mechanical/electrical interfaces. | `AC-01`, `AC-02`, `AC-04`, `AC-07` | `VW-01`, `VW-02`, `VW-03` |
| ASP-03 | **Behavioural Aspect** | Control loops, operating-mode arbitration (`E-Stop > Web BLE > High-Level API`), radio coexistence schedules, and operational workflows. | `AC-03`, `AC-04`, `AC-05`, `AC-08` | `VW-04`, `VW-06`, `VW-07` |
| ASP-04 | **Informational Aspect** | Telemetry schemas (V/I, motor current/torque, IMU, encoders, BMS, pose), time synchronization, onboard/host storage, and configuration versioning. | `AC-06` | `VW-04`, `VW-05` |
| ASP-05 | **Connectivity Aspect** | Internal buses (`IIF-01`–`IIF-12`), external interfaces (`IF-01`–`IF-08`), Web BLE GATT, Wi-Fi, and ESP-NOW peer-to-peer links. | `AC-03`, `AC-06`, `AC-08` | `VW-01`, `VW-05` |
| ASP-06 | **Energy & Safety Aspect** | Regulated DC-DC distribution, parallel CC-CV charging, cell balancing, OVP/UVP/OTP/OCP hardware protection, unregulated-input interlock, and ≤ 100 ms E-stop. | `AC-04`, `AC-05` | `VW-06`, `VW-07` |
| ASP-07 | **Programmatic & Life-Cycle Aspect** | BOM cost envelope (`≤ 100k THB`), lab manufacturability, milestone phasing (`MS-1`–`MS-5`), spare battery pool, and configuration management (`DOC-INFO`). | `AC-01`, `AC-02`, `AC-05`, `AC-07` | `VW-03`, `VW-07`, `§7` |

---

## 3. Architecture Viewpoints and Model Kinds (ISO 42010 §6.6 & Clause 8)

### 3.1 Specification of Architecture Viewpoints (§8.1 & Annex B.2)

Each viewpoint below conforms to **ISO/IEC/IEEE 42010:2022 Clause 8.1** and **Annex B.2**, including explicit version identification, framed concerns (and out-of-scope boundaries), associated perspectives and aspects, model kinds/legends, view methods (§8.3), correspondence methods, selection rationale (§6.10.2), and sources.

| Viewpoint ID & Version | Name & Overview | Perspectives (`SP-*`) | Framed Concerns (`AC-*`) & *Not Appropriate For* | Aspects (`ASP-*`) | Stakeholders | Model Kinds (`MK-*`) & Legends (`LEG-*`) | View Methods (§8.3) & Correspondence Methods (`CM-*`) | Selection Rationale (§6.10.2) & Sources |
| :---: | ----- | :---: | ----- | :---: | :---: | :---: | ----- | ----- |
| **VP-01** (`v1.0`) | **Context & System Boundary Viewpoint** — Frames the 3-tier system boundary, external entities (`EE-01`–`EE-11`), and external interfaces (`IF-01`–`IF-08`). | `SP-01`, `SP-02`, `SP-03` | `AC-03`, `AC-07`, `AC-08`. *Not for:* Internal PCB circuits or low-level firmware tasks. | `ASP-01`, `ASP-02`, `ASP-05` | `ST1`–`ST5` | `MK-01` (Context Block Diagram), `MK-02` (External Interface Table) | *Construct:* Map `SyRS §2.2` EEs/IFs to 3 tiers. *Analyse:* Boundary completeness check. *CM:* `CM-01`, `CM-02`. | Establishes unambiguous EoI scope for all stakeholders. *Source:* ISO 42010 Annex B.3 (Rozanski & Woods Context). |
| **VP-02** (`v1.0`) | **Functional & Logical Decomposition Viewpoint** — Frames logical architectural entities (`AE-01`–`AE-12`) and allocation of `SF-01`–`SF-28` and `SYS-*`. | `SP-01`, `SP-03` | `AC-02`, `AC-03`, `AC-06`. *Not for:* Physical PCB layout or RF timing budgets. | `ASP-01`, `ASP-02` | `ST1`, `ST3` | `MK-03` (Entity & Responsibility Catalogue), `MK-04` (Function/Requirement Allocation Matrix) | *Construct:* Refine `SyRS SE-01`–`SE-10` into `AE-01`–`AE-12`. *Analyse:* 100% SF/SYS coverage audit. *CM:* `CM-01`, `CM-03`, `CM-04`. | Guarantees every SyRS function and requirement has an accountable entity. *Source:* ISO 15288 §6.4.4, Clements et al. Module Viewtype. |
| **VP-03** (`v1.0`) | **Modular PCB & Hardware Stack Viewpoint** — Frames the 3+1 PCB hardware stack (`PCB-01`–`PCB-04`), mechanical/electrical bus (`ICD-STACK`), and BOM cost envelope. | `SP-01`, `SP-04` | `AC-01`, `AC-02`, `AC-07`. *Not for:* Multi-agent coordination algorithms or UI flows. | `ASP-02`, `ASP-07` | `ST2`, `ST3`, `ST4` | `MK-05` (Hardware Stack Topology Diagram), `LEG-01` (BOM & Manufacturability Envelope Table) | *Construct:* Partition circuits by change frequency & safety isolation. *Analyse:* BOM summation vs. 100k THB cap (`SC-06`). *CM:* `CM-03`, `CM-05`, `CM-06`. | Directly governs hardware-first PCB design phase and budget compliance. *Source:* Project hardware strategy & Clements Allocation Viewtype. |
| **VP-04** (`v1.0`) | **Embedded Firmware, Web BLE & API Viewpoint** — Frames the 3-tier software stack (ESP32 firmware, Mobile/Web BLE App, High-Level Radio API) and control arbitration. | `SP-02`, `SP-03`, `SP-05` | `AC-02`, `AC-03`, `AC-06`, `AC-08`. *Not for:* Battery chemistry or physical chassis tolerances. | `ASP-01`, `ASP-03`, `ASP-04` | `ST1`, `ST3`, `ST5` | `MK-06` (Layered Software & Arbitration Diagram), `LEG-02` (ICD Contract Summary) | *Construct:* Separate real-time HAL/control from transport/UI layers. *Analyse:* Control priority determinism (`E-Stop > BLE > API`). *CM:* `CM-03`, `CM-06`. | Ensures clean separation between real-time MCU loops, zero-install Web BLE, and research SDKs. *Source:* Kruchten 4+1 (Logical/Process) & RM-ODP Computational. |
| **VP-05** (`v1.0`) | **Communication, Data & Interface Viewpoint** — Frames internal interfaces (`IIF-01`–`IIF-12`), ESP32 2.4 GHz radio coexistence, and ≥ 10 Hz telemetry/logging pipeline. | `SP-03`, `SP-05` | `AC-03`, `AC-06`. *Not for:* Mechanical assembly or parallel DC charging hardware. | `ASP-04`, `ASP-05` | `ST3`, `ST4`, `ST5` | `MK-07` (Internal Interface Matrix), `MK-01` (Radio & Data Flow Block Diagram) | *Construct:* Enumerate all inter-entity electrical/RF/SW links. *Analyse:* Channel bandwidth & coexistence contention audit. *CM:* `CM-02`, `CM-03`, `CM-06`. | Prevents interface mismatches across PCBs and radio contention at ≥ 10 robots. *Source:* Clements Component & Connector Viewtype, RM-ODP Engineering. |
| **VP-06** (`v1.0`) | **Smart Power, Parallel Charging & Safety Viewpoint** — Frames `PCB-02` DC-DC regulation, parallel CC-CV charging, balancing, OVP/UVP/OTP/OCP, unregulated-input interlock, and ≤ 100 ms E-stop. | `SP-02`, `SP-04`, `SP-06` | `AC-04`, `AC-05`. *Not for:* Autonomous path planning or fleet UI layout. | `ASP-03`, `ASP-06` | `ST2`, `ST3`, `ST4` | `MK-08` (Power & Safety Fault-Isolation Diagram), `LEG-03` (Safety & Protection Threshold Table) | *Construct:* Trace energy path from AC mains to motors with hardware cutoffs. *Analyse:* Single-fault hazard & E-stop latency budget check. *CM:* `CM-05`, `CM-06`. | Isolates safety-critical lithium battery & E-stop logic for rigorous review (`SC-07`, `STR-29`). *Source:* Rozanski & Woods Availability/Safety & ISO 42010 Annex B. |
| **VP-07** (`v1.0`) | **Deployment & Fleet Operations Viewpoint** — Frames operational modes (Web BLE Manual, Single-Agent, ≥ 10-Robot Fleet), parallel charging workflow, ≤ 120 s battery swap, and Nav Hat swap. | `SP-01`, `SP-02`, `SP-06` | `AC-01`, `AC-03`, `AC-05`, `AC-08`. *Not for:* On-PCB schematic routing. | `ASP-03`, `ASP-06`, `ASP-07` | `ST2`, `ST4`, `ST5` | `MK-05` (Fleet Deployment Topology), `LEG-01` (Operational Turnaround & Mode Matrix) | *Construct:* Map `SyRS §3.2` modes and `SCN-06`–`SCN-13` onto physical lab workflow. *Analyse:* Fleet duty-cycle & charging throughput check. *CM:* `CM-04`, `CM-06`, `CM-07`. | Validates practical lab usability and continuous experimentation across ≥ 10 robots. *Source:* Kruchten 4+1 (Physical/Scenarios) & Rozanski & Woods Operational. |

### 3.2 Specification of Model Kinds (§8.2) and Legends (§6.8)

#### Model Kinds (`MK-01`–`MK-08`)

| Model Kind ID & Version | Model Kind Name | Conventions, Notation & Metamodel (§8.2 a) | Associated View Methods (§8.3) & Correspondences | Source |
| :---: | ----- | ----- | ----- | ----- |
| **MK-01** (`v1.0`) | **ASCII System Context & Flow Block Diagram** | Fenced `text` box-and-arrow diagrams. Boxes = Entities (`EE-*`, `AE-*`, Tiers); solid arrows (`-->`, `<-->`) = primary data/energy flows; bracketed labels = interface IDs (`IF-*`, `IIF-*`). | *Interpretive:* Read top-to-bottom (Tier 3 → Tier 1) or left-to-right (source → sink). *CM:* `CM-02`, `CM-03`. | Custom Git-native ADL (`ADR-10`). |
| **MK-02** (`v1.0`) | **External Interface Mapping Table** | Markdown table with mandatory columns: `External Interface`, `External Entity`, `Primary Architectural Endpoint(s)`, `Channel / Medium`. | *Analysis:* Verify 100% of `SyRS IF-01`–`IF-08` and `EE-01`–`EE-11` are bound to `AE-*`. *CM:* `CM-02`. | `SyRS §2.2.3`. |
| **MK-03** (`v1.0`) | **Architectural Entity Catalogue** | Markdown table defining `Entity ID (AE-*)`, `Name`, `Tier / Board`, `Parent SyRS SE`, and `Architectural Responsibilities`. | *Analysis:* Verify every `SE-01`–`SE-10` is refined into ≥ 1 `AE-*` with non-overlapping ownership. *CM:* `CM-03`. | ISO 15288 §6.4.4. |
| **MK-04** (`v1.0`) | **Allocation & Traceability Matrix** | Markdown table mapping `AE-*` to `SF-*`, `SYS-*`, and `CPP-*`. Constraint: every `SF-01`–`SF-28` and `SYS-*` appears in ≥ 1 row. | *Analysis:* Completeness count (`28/28` SFs, `176/176` SYS). *CM:* `CM-04`. | ISO 42010 §5.2.11 Ex. 3. |
| **MK-05** (`v1.0`) | **Hardware Stack & Fleet Topology Diagram** | Layered ASCII structural diagram showing mechanical/electrical stacking order (`PCB-01`–`PCB-04`), bus rails, or physical lab arena node layout. | *Interpretive:* Vertical stack reflects physical bottom-to-top assembly order. *CM:* `CM-03`, `CM-05`. | Custom Hardware ADL (`ADR-10`). |
| **MK-06** (`v1.0`) | **Layered Software & Arbitration Diagram** | Tiered ASCII diagram depicting execution layers, radio transports, and strict priority gates (`Priority 1 > Priority 2 > Priority 3`). | *Analysis:* Verify safety override cannot be blocked by higher-level APIs. *CM:* `CM-06`. | Embedded RTOS / Robotics best practice. |
| **MK-07** (`v1.0`) | **Internal Interface Specification Table** | Markdown table with columns: `IIF-*`, `Connected Entities`, `Type`, `Signals / Data / Energy`, `Architectural Constraints`. | *Analysis:* Verify every `IIF-*` endpoint exists in `MK-03` (`AE-01`–`AE-12`). *CM:* `CM-03`. | IEEE / ISO ICD practice. |
| **MK-08** (`v1.0`) | **Power & Safety Fault-Isolation Diagram** | Directed ASCII energy & safety-interlock schematic showing AC/DC source, parallel bus, hardware protection FETs, E-stop cutoff, and isolated logic rail. | *Analysis:* Trace fault paths to confirm hardware cutoff occurs without MCU intervention. *CM:* `CM-05`, `CM-06`. | IEC/Lab safety engineering practice. |

#### Legends for Non-Model-Based View Components (`LEG-01`–`LEG-03`, §6.8)

| Legend ID & Version | Governed View Components | Interpretive Conventions for Users (§8.1) |
| :---: | ----- | ----- |
| **LEG-01** (`v1.0`) | `VCMP-06` (BOM Cost Envelope), `VCMP-15` (Operational Mode & Turnaround Matrix) | Currency values are estimated in Thai Baht (THB) at 2026 academic procurement pricing; ranges (`min–max`) reflect component selection margins prior to Revision A pilot quotes. Turnaround times represent upper-bound operational targets (`CPP-*`). |
| **LEG-02** (`v1.0`) | `VCMP-08` (Interface Control Document Baseline Summary) | Each `ICD-*` entry summarizes the contractual handoff boundary from Architecture Definition (`ISO 15288 §6.4.4`) into Design Definition (`§6.4.5`); normative pinouts and UUIDs are finalized before PCB Gerber release. |
| **LEG-03** (`v1.0`) | `VCMP-13` (Safety & Protection Thresholds Narrative/Table) | Thresholds marked **Hard Requirement** derive directly from `SyRS`/`StRS` (`STR-29`, `SC-07`); parameters marked **TBD (ADR-05)** are pending Revision A bench trade-study closure. |

---

## 4. Architecture Views and View Components (ISO 42010 §6.7 & §6.8)

### 4.1 View VW-01: Context & System Boundary View (`v1.0`)

| View Metadata | Details |
| ----- | ----- |
| **View ID / Version / Status** | `VW-01` · `v1.0` · Working Draft |
| **Governing Viewpoint** | `VP-01` (`v1.0`) — Context & System Boundary Viewpoint |
| **Perspectives / Concerns / Aspects** | `SP-01`, `SP-02`, `SP-03` · `AC-03`, `AC-07`, `AC-08` · `ASP-01`, `ASP-02`, `ASP-05` |
| **View Components** | `VCMP-01` (`v1.0`, `MK-01`), `VCMP-02` (`v1.0`, `MK-02`) |

#### View Component `VCMP-01` (`v1.0`, Model Kind: `MK-01`) — Three-Tier System Context Diagram

```text
+-----------------------------------------------------------------------------------+
| TIER 3: HIGH-LEVEL CONTROL API & RESEARCH HOST (Offboard PC / Fleet Server)       |
|   [AE-09 Fleet Coord. & Research Host] <---> [AE-10 Research Data & Logging]      |
|   [AE-12 Config, Firmware & PCB Mgmt]        External Positioning [EE-11 / IF-08] |
+--------------------+---------------------------------------+----------------------+
                     | Wi-Fi / ESP-NOW Gateway [IF-03/IIF-08]|
                     v                                       |
+-----------------------------------------+                  |
| TIER 2: MOBILE PHONE / WEB APP          |                  |
|   [AE-08 Browser Web BLE App]           |                  |
|   Operators [EE-04] / Collab. [EE-05]   |                  |
+--------------------+--------------------+                  |
                     | Web BLE GATT [IF-01/IIF-07]           |
                     v                                       v
+===================================================================================+
| TIER 1: ONBOARD ROBOT PLATFORM (x >= 10 Active Units, ESP32 + 3+1 PCB Stack)     |
|                                                                                   |
|   +---------------------------------------------------------------------------+   |
|   | [AE-04 PCB-03 Navigation Hat] (Projector / UWB / OptiTrack) <-- [IF-08]   |   |
|   +------------------------------------+--------------------------------------+   |
|                                        | [IIF-05 Hat Header]                      |
|   +------------------------------------v--------------------------------------+   |
|   | [AE-01/AE-02 PCB-01 Base Module] (ESP32-S3, IMU, Motor Drivers + Current/ |   |
|   |  Torque Sense, Input V/I, 2x DC, 2x Servo) <--> [AE-07 Radio & API]       |   |
|   |  <--> [AE-05 PCB-04 AUX / Future SBC Slot]  |  [AE-06 Safety & E-Stop]    |   |
|   +------------------------------------^--------------------------------------+   |
|                                        | [IIF-02/03 Regulated Power + BMS I2C]    |
|   +------------------------------------+--------------------------------------+   |
|   | [AE-03 PCB-02 Smart Power Module] (Regulated DC-DC, Swappable Battery,    |   |
|   |  Parallel CC-CV Charger, Cell Balancer, OVP/UVP/OTP/OCP Protection)       |   |
|   +------------------------------------^--------------------------------------+   |
+========================================|==========================================+
                                         | [IF-04/05 / IIF-11]
                 +-----------------------+-----------------------+
                 | [AE-11 Shared Parallel DC Charging Bus &      |
                 |  Charged Swappable Battery Pool] <-- [EE-08]  |
                 +-----------------------------------------------+
```

#### View Component `VCMP-02` (`v1.0`, Model Kind: `MK-02`) — External Interface Refinement Table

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

**Known Issues in `VW-01` (§6.7 d):** Exact browser compatibility matrix for Web BLE on iOS (requires Bluefy or equivalent WebBLE wrapper, whereas Android/Windows/macOS Chrome/Edge support Web BLE natively) must be documented in operator onboarding guides (`SYS-DOC-001`).

---

### 4.2 View VW-02: Functional & Logical Decomposition View (`v1.0`)

| View Metadata | Details |
| ----- | ----- |
| **View ID / Version / Status** | `VW-02` · `v1.0` · Working Draft |
| **Governing Viewpoint** | `VP-02` (`v1.0`) — Functional & Logical Decomposition Viewpoint |
| **Perspectives / Concerns / Aspects** | `SP-01`, `SP-03` · `AC-02`, `AC-03`, `AC-06` · `ASP-01`, `ASP-02` |
| **View Components** | `VCMP-03` (`v1.0`, `MK-03`), `VCMP-04` (`v1.0`, `MK-04`) |

#### View Component `VCMP-03` (`v1.0`, Model Kind: `MK-03`) — Architectural Entity Catalogue (`AE-01`–`AE-12`)

| Entity ID | Architectural Entity | Tier / Hardware Board | Parent SyRS SE | Architectural Responsibilities |
| :---: | ----- | :---: | :---: | ----- |
| AE-01 | **Base Module Hardware & Mobility (`PCB-01`)** | Tier 1 · `PCB-01` | `SE-01`, `SE-03` | Modular chassis, motors/encoders, **motor driver(s)**, **motor current sensing (torque prediction)**, **input voltage & current monitor**, **onboard IMU**, **2× switched ON/OFF DC channels**, **2× RC servo PWM channels**, and inter-module stack headers. *Contains no main power regulator — requires `PCB-02` (or regulated bench supply) for regulated operation.* |
| AE-02 | **ESP32 MCU & Main Robot Firmware (`PCB-01`)** | Tier 1 · `PCB-01` | `SE-01`, `SE-02`, `SE-05` | Runs primary onboard firmware on **ESP32-S3**: closed-loop motor velocity/position control, **real-time torque estimation from motor current**, IMU fusion, input V/I reporting, 2× DC + 2× servo actuation, mode state machine, setup-phase configuration & calibration persistence in **EEPROM / SPIFFS**, and module bus management. |
| AE-03 | **Smart Power Module (`PCB-02`)** | Tier 1 · `PCB-02` | `SE-01`, `SE-06`, `SE-09` | **Smart battery pack with stable regulated DC-DC supply voltage** for the stack; **swappable battery** design enabling quick between-experiment replacement; **integrated current-controlled charger** allowing parallel connection to one DC supply; **series-cell balancer**; hardware **OVP, UVP, OTP, and OCP** protection per cell; battery telemetry reporting (V, I, SoC, temp, faults) to `PCB-01`. |
| AE-04 | **High-Level Navigation Hat (`PCB-03`)** | Tier 1 · `PCB-03` | `SE-01`, `SE-03`, `SE-05` | Interchangeable top **"hat" PCB** providing research-task-specific localization/navigation sensing: supports interchangeable variants for **overhead projector navigation** (optical sensors), **UWB** ranging, **OptiTrack** motion-capture integration, or future research sensors over the standardized `PCB-01` hat interface. |
| AE-05 | **AUX Expansion Module Slot (`PCB-04` — Future, SBC-Ready)** | Tier 1 · `PCB-04` *(Future)* | `SE-01`, `SE-03` | Reserved standardized mechanical and electrical expansion slot explicitly supporting a **plug-in Companion SBC module** (e.g., Raspberry Pi / Orange Pi / Jetson for onboard ROS 2, SLAM, or vision) as well as custom grippers, sensors, or cooperative linkages. Connects via high-speed UART/USB/SPI + fused power bus while ESP32 (`PCB-01`) remains the real-time low-level controller. |
| AE-06 | **Safety, E-Stop & Diagnostics Subsystem** | Cross-Cut (`PCB-01`/`02`) | `SE-01`, `SE-09` | Hardware E-stop + software safety trip disconnecting motor power in **≤ 100 ms** (`STR-29`), `PCB-02` per-cell OVP/UVP/OTP/OCP cutoff, unregulated-input caution/interlock on `PCB-01`, startup POST self-diagnostics (`STR-18`), and visual/audible fault alerts (≤ 500 ms, `STR-25`). |
| AE-07 | **ESP32 Radio & High-Level Control API** | Tier 3 · Onboard/SDK | `SE-02`, `SE-04` | Unified high-level control API built over the **ESP32 radio stack (Wi-Fi, Bluetooth/BLE, ESP-NOW)**: exposes velocity/waypoint/servo/DC-channel commands, torque/V/I/IMU/battery telemetry, and low-latency **ESP-NOW** peer-to-peer multi-agent messaging. |
| AE-08 | **Mobile Phone & Web App (`Web BLE`)** | Tier 2 · Browser App | `SE-08` | Zero-install responsive **Web App** (phone & desktop browser) communicating directly with `PCB-01` over **Web BLE** for basic manual joystick control, 2× DC channel & 2× servo toggles, mode switching, remote E-stop, and live battery/V/I/torque/IMU readout. |
| AE-09 | **Fleet Coordination & Research Host** | Tier 3 · Offboard PC | `SE-04`, `SE-05`, `SE-06`, `SE-08` | Offboard lab workstation/server communicating with ≥ 10 robots via **Wi-Fi** or an **ESP-NOW USB gateway** for multi-agent mission execution, task allocation, external OptiTrack/projector pose relay (`IF-08`), fleet monitoring, and multi-operator control (`STR-32`). |
| AE-10 | **Research Data Acquisition & Logging** | Tier 1 + Tier 3 | `SE-07` | Synchronized acquisition and logging of input V/I, motor current & predicted torque, wheel encoders, IMU, battery BMS state, and navigation pose at ≥ 10 Hz (`CPP-06`) to onboard non-volatile storage (flash/microSD) and/or host CSV/MCAP logs (`STR-15`). |
| AE-11 | **Parallel DC Charging Bus & Spare Batteries** | Offboard Hardware | `SE-06`, `SE-09` | Shared lab DC power supply with a **parallel multi-tap charging harness/rail** supplying multiple `PCB-02` Smart Power Modules simultaneously (each module self-regulates charge current), plus a pool of swappable charged batteries (`CPP-05`). |
| AE-12 | **Configuration, Firmware & PCB Management** | Process / DevOps | `SE-09`, `SE-10` | Git-managed KiCad schematics/PCB Gerbers (`PCB-01`–`PCB-03`), version-tagged ESP32 firmware (`STR-21`), Web BLE app, High-Level API library, batch OTA/USB flashing for ≥ 10 robots, and complete BoM (`STR-03`, `STR-27`). |

#### View Component `VCMP-04` (`v1.0`, Model Kind: `MK-04`) — Function & Requirement Allocation Matrix

| Architectural Entity | Allocated SyRS System Functions (`SF-*`) | Allocated SyRS Requirement Categories (`SYS-*`) | Related CPP Targets |
| ----- | ----- | ----- | ----- |
| `AE-01` Base Module PCB & Mobility (`PCB-01`) | `SF-03`, `SF-07`, `SF-15`, `SF-18`, `SF-22` | `SYS-F-006`, `SYS-P-006`–`SYS-P-011`, `SYS-PE-*`, `SYS-M-001`–`SYS-M-011` | `CPP-02`, `CPP-03`, `CPP-10` |
| `AE-02` ESP32 MCU & Main Firmware (`PCB-01`) | `SF-01`, `SF-04`–`SF-07`, `SF-18`, `SF-23`, `SF-27` | `SYS-F-001`–`SYS-F-006`, `SYS-IF-001`–`SYS-IF-006`, `SYS-P-001`–`SYS-P-002` | `CPP-02`, `CPP-03`, `CPP-06` |
| `AE-03` Smart Power Module (`PCB-02`) | `SF-13`, `SF-18`, `SF-22` | `SYS-P-003`, `SYS-P-028`, `SYS-D-023`, `SYS-S-005`–`SYS-S-010`, `SYS-M-006`, `SYS-M-010` | `CPP-04`, `CPP-05` |
| `AE-04` High-Level Navigation Hat (`PCB-03`) | `SF-04`, `SF-05`, `SF-06`, `SF-16`, `SF-17` | `SYS-F-003`–`SYS-F-005`, `SYS-IF-012`–`SYS-IF-014`, `SYS-P-006`, `SYS-P-026` | `CPP-03`, `CPP-09` |
| `AE-05` AUX Expansion Slot (`PCB-04`) | `SF-03`, `SF-15`, `SF-16`, `SF-17` | `SYS-IF-012`–`SYS-IF-014`, `SYS-M-012`, `SYS-TR-*` | `CPP-09`, `CPP-10` |
| `AE-06` Safety, E-Stop & Diagnostics | `SF-21`, `SF-23`, `SF-26` | `SYS-S-001`–`SYS-S-018`, `SYS-P-018`–`SYS-P-021` | `STR-29` (≤ 100 ms), `STR-25` (≤ 500 ms) |
| `AE-07` ESP32 Radio & High-Level API | `SF-08`, `SF-09`, `SF-20`, `SF-28` | `SYS-F-007`, `SYS-P-022`–`SYS-P-025`, `SYS-IF-007`–`SYS-IF-015` | `CPP-01`, `CPP-06`, `CPP-07`, `CPP-08` |
| `AE-08` Mobile & Web App (`Web BLE`) | `SF-01`, `SF-02`, `SF-20`, `SF-27` | `SYS-UI-001`–`SYS-UI-014`, `SYS-F-001`, `SYS-F-002` | `CPP-01` |
| `AE-09` Fleet Coord. & Research Host | `SF-02`, `SF-09`–`SF-14`, `SF-20`, `SF-25` | `SYS-F-008`–`SYS-F-014`, `SYS-UI-*`, `SYS-P-022` | `CPP-01`, `CPP-08` |
| `AE-10` Research Data & Logging | `SF-18`, `SF-19`, `SF-25` | `SYS-D-001`–`SYS-D-024`, `SYS-P-024` | `CPP-06`, `CPP-07` |
| `AE-11` Parallel DC Charging & Spare Pool | `SF-13`, `SF-22` | `SYS-S-008`–`SYS-S-010`, `SYS-C-001`, `SYS-M-010` | `CPP-05` |
| `AE-12` Config, Firmware & PCB Mgmt | `SF-15`, `SF-17`, `SF-22`, `SF-24`, `SF-28` | `SYS-CM-*`, `SYS-DOC-*`, `SYS-TR-*`, `SYS-C-001` | `CPP-09`, `CPP-10` |

**Known Issues in `VW-02` (§6.7 d):** Detailed requirement-by-requirement allocation across engineering milestones (`MS-1`–`MS-5`) and `DOC-INFO` is maintained in Section 7 to avoid duplicating 176 IDs inside `VCMP-04`.

---

### 4.3 View VW-03: Modular PCB & Hardware Stack View (`v1.0`)

| View Metadata | Details |
| ----- | ----- |
| **View ID / Version / Status** | `VW-03` · `v1.0` · Working Draft |
| **Governing Viewpoint** | `VP-03` (`v1.0`) — Modular PCB & Hardware Stack Viewpoint |
| **Perspectives / Concerns / Aspects** | `SP-01`, `SP-04` · `AC-01`, `AC-02`, `AC-07` · `ASP-02`, `ASP-07` |
| **View Components** | `VCMP-05` (`v1.0`, `MK-05`), `VCMP-06` (`v1.0`, `LEG-01`) |

#### View Component `VCMP-05` (`v1.0`, Model Kind: `MK-05`) — 3+1 Modular PCB Stack Topology

```text
   TOP LAYER (Task-Specific Swappable Localization)
   +-----------------------------------------------------------------------+
   | PCB-03: HIGH-LEVEL NAVIGATION HAT [AE-04]                             |
   |   Variants: (A) Overhead Projector Optical Array | (B) UWB Module |   |
   |             (C) OptiTrack Marker/Interface Hat                        |
   +-----------------------------------^-----------------------------------+
                                       | IIF-05 (Hat Header: 3.3V/5V, SPI,
                                       |         I2C, UART, Sync/INT GPIOs)
   OPTIONAL EXPANSION LAYER (Reserved Future Slot)
   +-----------------------------------v-----------------------------------+
   | PCB-04: AUX EXPANSION MODULE [AE-05] (Future / SBC-Ready)             |
   |   Supports: Plug-in Companion SBC (RPi/Orange Pi/Jetson), Grippers,   |
   |             Custom Sensors, Cooperative Linkages                      |
   +-----------------------------------^-----------------------------------+
                                       | IIF-06 (AUX Header: Fused Power Rail,
                                       |         UART >=1Mbps / USB / SPI / I2C)
   CORE LAYER (Standardized Across All >= 10 Robots)
   +-----------------------------------v-----------------------------------+
   | PCB-01: BASE MODULE [AE-01 / AE-02 / AE-06]                           |
   |   * ESP32-S3 MCU (Wi-Fi, BLE 5.0, ESP-NOW, USB-C JTAG/CDC)            |
   |   * Motor Drivers + Current-Sense Amps (Torque Prediction) + Encoders |
   |   * Onboard 6/9-DOF IMU | Input Voltage & Current Monitor             |
   |   * 2x Switched DC ON/OFF Channels | 2x RC Servo PWM Channels         |
   |   * Hardware E-Stop Motor-Bus Cutoff (<=100 ms) | Multi-Color LEDs    |
   |   * Unregulated-Input Protection / Keyed Power Header (ADR-04)        |
   +-----------------------------------^-----------------------------------+
                                       | IIF-02 (Regulated Power Bus) +
                                       | IIF-03 (BMS I2C/SMBus Telemetry)
   POWER LAYER (Swappable & Parallel-Chargeable)
   +-----------------------------------v-----------------------------------+
   | PCB-02: SMART POWER MODULE [AE-03]                                    |
   |   * Removable 2S/3S Swappable Battery Pack (Swap <=120 s)             |
   |   * Regulated DC-DC Buck/Boost Converter (Stable Stack Supply)        |
   |   * Integrated CC-CV Charger (Parallel Plug-In to Shared DC Supply)   |
   |   * Series-Cell Balancer + Hardware OVP / UVP / OTP / OCP Protection  |
   +-----------------------------------------------------------------------+
```

#### View Component `VCMP-06` (`v1.0`, Legend: `LEG-01`) — Per-Robot & 10-Robot Fleet BOM Cost Envelope (`SC-06`)

| Subsystem / Cost Item | Est. Unit Cost (THB) | Qty (Initial Fleet) | Est. Fleet Subtotal (THB) | Manufacturability Notes (`SC-02`–`SC-05`) |
| ----- | :---: | :---: | :---: | ----- |
| `PCB-01` Base Module (4-layer PCB + ESP32-S3, drivers, IMU, current sense) | 1,400–1,900 | 10 | 14,000–19,000 | JLCPCB 4-layer SMT + lab hand-soldered headers |
| `PCB-02` Smart Power Module (PCB + DC-DC, charger/balancer/BMS + battery pack) | 1,100–1,500 | 10 | 11,000–15,000 | JLCPCB 2/4-layer + keyed battery holder |
| `PCB-03` Navigation Hat (Projector optical / UWB / OptiTrack variant) | 700–1,200 | 10 | 7,000–12,000 | 2-layer PCB, standardized `ICD-STACK` header |
| Drivetrain, Motors/Encoders, Wheels & 3D-Printed/Laser-Cut Chassis | 1,300–1,600 | 10 | 13,000–16,000 | In-house FDM/SLA + laser-cut plates + heat-set inserts |
| **Per-Robot Subtotal** | **4,500–6,200** | **10** | **45,000–62,000** | Well within budget envelope |
| Shared Parallel DC Power Supply, Charging Harness & Spare Battery Pool (`AE-11`) | — | 1 set (+5–10 packs) | 8,000–10,000 | Single shared lab DC supply + multi-tap harness |
| Lab Wi-Fi AP / ESP-NOW Gateway & Positioning Infrastructure Consumables | — | 1 set | 7,000–6,000 | Reuses existing lab projector/OptiTrack where available |
| **Total Estimated Initial System Cost (vs. `SC-06` ≤ 100,000 THB Cap)** | — | **10 Robots + Infra** | **60,000–78,000** | **22%–40% Contingency Margin Retained** |

**Known Issues in `VW-03` (§6.7 d):** (1) Exact `PCB-01` GPIO pin assignment for `ESP32-S3` (`ADR-02`) and motor current-sense amplifier selection (`ADR-03`) remain open prior to schematic freeze. (2) Exact 2S vs. 3S cell topology and output rail voltage (`ADR-05`) must be locked before `ICD-STACK` connector current ratings are finalized.

---

### 4.4 View VW-04: Embedded Firmware, Web BLE & API View (`v1.0`)

| View Metadata | Details |
| ----- | ----- |
| **View ID / Version / Status** | `VW-04` · `v1.0` · Working Draft |
| **Governing Viewpoint** | `VP-04` (`v1.0`) — Embedded Firmware, Web BLE & API Viewpoint |
| **Perspectives / Concerns / Aspects** | `SP-02`, `SP-03`, `SP-05` · `AC-02`, `AC-03`, `AC-06`, `AC-08` · `ASP-01`, `ASP-03`, `ASP-04` |
| **View Components** | `VCMP-07` (`v1.0`, `MK-06`), `VCMP-08` (`v1.0`, `LEG-02`) |

#### View Component `VCMP-07` (`v1.0`, Model Kind: `MK-06`) — 3-Tier Software Stack & Control Arbitration

```text
+------------------------------------------------------------------------------+
| CONTROL ARBITRATION PRIORITY (Enforced on PCB-01 ESP32-S3, AE-02 & AE-06)    |
|   [P1: Hardware/Software E-Stop] > [P2: Web BLE Manual] > [P3: High-Level    |
|                                                            API / Future SBC] |
+------------------------------------------------------------------------------+
       |                               |                              |
       v                               v                              v
+------------------+     +---------------------------+    +--------------------+
| TIER 1: ESP32-S3 |     | TIER 2: WEB BLE APP       |    | TIER 3: HIGH-LEVEL |
| FIRMWARE [AE-02] |     | [AE-08 Browser UI]        |    | API [AE-07/AE-09]  |
| - FreeRTOS Tasks |<--->| - HTML5/JS Web Bluetooth  |    | - Python/C++/ROS 2 |
| - PID & Torque   | BLE | - Mobile Joystick & Aux   |    | - Wi-Fi / ESP-NOW  |
| - IMU & V/I Loop |     | - Mode Switch & E-Stop    |    | - Fleet Coord. &   |
| - EEPROM/SPIFFS  |     | - Live SoC/Torque/Faults  |    |   Pose Relay       |
| - POST & Logger  |<------------------------------------>| - CSV/MCAP Export  |
+------------------+        Wi-Fi / ESP-NOW / UART        +--------------------+
```

#### View Component `VCMP-08` (`v1.0`, Legend: `LEG-02`) — Design Handoff Interface Control Documents (`ICD-*`)

| ICD ID | Scope & Connected Entities | Normative Baseline Contract for Design Definition (`ISO 15288 §6.4.5`) |
| :---: | ----- | ----- |
| **ICD-STACK** | `PCB-01` ↔ `PCB-02`, `PCB-03`, `PCB-04` | Board outline dimensions, M3 standoff grid, keyed power/signal header pinouts (regulated rail, GND, I2C, SPI, UART ≥ 1 Mbps, USB, E-stop, sync GPIO), and mechanical clearances (`CPP-10` ≤ 15 min swap). |
| **ICD-PWR** | `PCB-02` (`AE-03`) & `AE-06` | Regulated supply voltage(s) and current rating, parallel DC charger input range and per-module CC-CV limit, balancing & OVP/UVP/OTP/OCP thresholds, BMS I2C register map, ≤ 100 ms E-stop cutoff, and `PCB-01` unregulated-input interlock. |
| **ICD-BLE** | `AE-02` (`PCB-01`) ↔ `AE-08` (Web BLE App) | BLE GATT Service UUIDs and Characteristics for manual drive velocity/steering, 2× DC channel toggles, 2× RC servo angles, mode switching, remote E-stop + execution confirmation (`SYS-S-003`), and telemetry notifications. |
| **ICD-API** | `AE-07` ↔ `AE-09` & Future `PCB-04` SBC | Transport-agnostic command/telemetry packet schema and control arbitration hierarchy (`E-Stop > Web BLE Manual > High-Level API / Companion SBC`) usable across Wi-Fi, BLE, ESP-NOW, and wired `PCB-04` UART/USB. |

**Known Issues in `VW-04` (§6.7 d):** Exact FreeRTOS core pinning (Core 0 for Wi-Fi/BLE/ESP-NOW stack vs. Core 1 for deterministic PID/ADC/torque sampling) requires jitter benchmarking on the Revision A ESP32-S3 pilot board (`ADR-07`).

---

### 4.5 View VW-05: Communication, Data & Interface View (`v1.0`)

| View Metadata | Details |
| ----- | ----- |
| **View ID / Version / Status** | `VW-05` · `v1.0` · Working Draft |
| **Governing Viewpoint** | `VP-05` (`v1.0`) — Communication, Data & Interface Viewpoint |
| **Perspectives / Concerns / Aspects** | `SP-03`, `SP-05` · `AC-03`, `AC-06` · `ASP-04`, `ASP-05` |
| **View Components** | `VCMP-09` (`v1.0`, `MK-07`), `VCMP-10` (`v1.0`, `MK-01`) |

#### View Component `VCMP-09` (`v1.0`, Model Kind: `MK-07`) — Internal Interfaces Matrix (`IIF-01`–`IIF-12`)

| Interface ID | Connected Entities | Interface Type | Signals / Data / Energy Exchanged | Key Architectural Constraints |
| :---: | ----- | :---: | ----- | ----- |
| IIF-01 | `AE-01` ↔ `AE-02` (`PCB-01` internal) | Electrical (On-PCB) | Motor driver PWM/DIR, motor current-sense analog/ADC (torque prediction), wheel encoder A/B pulses, IMU I2C/SPI, input V/I sense ADC, 2× DC MOSFET gate pins, 2× RC servo PWM pins. | Deterministic control & current-sampling loop on ESP32; Kelvin-routed low-noise analog current shunts (`ADR-03`). |
| IIF-02 | `AE-03` (`PCB-02`) → `AE-01` (`PCB-01`) | Electrical (Power Bus) | **Regulated main supply voltage** from `PCB-02` DC-DC converter to `PCB-01` motor & logic rails (motor rail gated by `AE-06` E-stop). | Keyed polarized connector; prevents reverse polarity & raw unregulated battery plug-in (`ADR-04`). |
| IIF-03 | `AE-03` (`PCB-02`) ↔ `AE-02` (`PCB-01`) | Electrical (Data) | BMS & charger telemetry over I2C/SMBus/UART: per-cell voltages, pack current, temperature, SoC, charging/balancing state, OVP/UVP/OTP/OCP fault flags. | Polled ≥ 1–10 Hz for low-battery & thermal alerts (`STR-17`, `STR-25`). |
| IIF-04 | `AE-06` → `AE-01`, `AE-03` | Electrical (Safety) | Hardware E-stop loop + ESP32 safety-enable driving high-side motor-bus cutoff MOSFET/relay; `PCB-02` hardware protection FETs for OVP/UVP/OTP/OCP. | Motor power cut in **≤ 100 ms** (`STR-29`); logic/telemetry stays powered for diagnostics (`ADR-09`). |
| IIF-05 | `AE-04` (`PCB-03` Nav Hat) ↔ `AE-01`/`AE-02` | Mech / Elec / Bus | Standardized **Hat Header**: regulated 3.3 V / 5 V power + SPI + I2C + UART + interrupt/sync GPIOs + mechanical standoffs. | Supports overhead projector, UWB, or OptiTrack hat with ≤ 4 h integration (`CPP-09`, `ADR-08`). |
| IIF-06 | `AE-05` (`PCB-04` AUX / Future SBC) ↔ `AE-01`/`AE-02` | Mech / Elec / Bus | Reserved **AUX Header**: fused high-current power rail (sized for optional SBC 5 V / 3 A) + high-speed UART (≥ 1 Mbps) / USB / SPI / I2C / GPIO + access to 2× DC & 2× RC servo channels. | Enables plug-in Companion SBC or custom payload without redesigning `PCB-01` (`STR-05`, `ADR-08`). |
| IIF-07 | `AE-02` (`PCB-01`) ↔ `AE-08` (Web BLE App) | Wireless (BLE GATT) | **Web BLE GATT Services:** Drive velocity/steering, 2× DC & 2× servo commands, mode switch, E-stop; notifications for battery SoC, input V/I, predicted torque, IMU, faults. | Works directly in Chrome/Edge/Bluefy on mobile phones & laptops; low-latency manual teleop. |
| IIF-08 | `AE-02` ↔ `AE-07` ↔ `AE-09` (Wi-Fi / ESP-NOW) | Wireless (Wi-Fi / ESP-NOW) | **High-Level Control API:** Trajectory/velocity commands, peer-to-peer ESP-NOW state broadcast, ≥ 10 Hz telemetry uplink, external pose downlink, fleet E-stop. | Supports ≥ 10 active robots across 30 m lab (`CPP-01`, `CPP-06`, `CPP-08`); safe-stop on link timeout. |
| IIF-09 | `AE-07` ↔ `AE-07` (Robot-to-Robot) | Wireless (ESP-NOW) | Connectionless low-latency peer-to-peer coordination packets (position, velocity, task state, cooperative load sharing) directly between ESP32 nodes. | Bypasses Wi-Fi AP congestion for decentralized multi-agent experiments (`BO2`, `SF-08`, `SF-09`). |
| IIF-10 | `AE-02`, `AE-09` → `AE-10` (Data) | Software / Storage | Time-stamped telemetry packets (input V/I, motor current/torque, IMU, encoders, nav pose, battery health) logged to onboard flash/SD and host storage. | Guarantees research data capture even during transient RF drops (`STR-15`, `CPP-06`). |
| IIF-11 | `AE-11` (DC Supply) → `AE-03` (`PCB-02`) | Electrical (Parallel Charge) | Parallel DC charging bus voltage into each `PCB-02` onboard current-controlled charger + manual swap of removable battery packs. | Multiple modules charge safely in parallel from one DC supply; manual swap ≤ 120 s (`CPP-05`). |
| IIF-12 | `AE-12` → `AE-02`, `AE-08`, `AE-09` | Software (DevOps) | Version-tagged ESP32 firmware binaries (OTA/USB), Web BLE app builds, High-Level API SDK releases, and KiCad PCB revision tags. | Ensures experiment reproducibility across ≥ 10 robots (`STR-21`). |

#### View Component `VCMP-10` (`v1.0`, Model Kind: `MK-01`) — Radio Coexistence & ≥ 10 Hz Research Data Pipeline

```text
  [Sensors on PCB-01/02/03]           [ESP32-S3 Radio Coexistence (ADR-07)]
   - Input V/I, Motor Current/Torque   - Manual/Setup Mode: BLE Priority (IIF-07)
   - IMU, Encoders, BMS, Nav Pose      - Fleet Mode: Wi-Fi / ESP-NOW Priority (IIF-08/09)
               |                                          |
               v (>= 10 Hz Synced Frame)                  v
      +-----------------+                       +-------------------+
      | Onboard Ring    |----[IIF-10 Local]---->| Flash / microSD   | (Lossless Backup)
      | Telemetry Queue |----[IIF-08 RF]------->| Fleet Host [AE-09]|---> CSV/MCAP Export
      +-----------------+                       +-------------------+     (Tagged w/ Git Rev)
```

**Known Issues in `VW-05` (§6.7 d):** 2.4 GHz RF contention when BLE and Wi-Fi/ESP-NOW operate simultaneously across ≥ 10 robots is a High-likelihood risk (`AR-01`), mitigated by mode-based radio priority profiles (`ADR-07`) and pending empirical packet-delivery benchmarking (`CPP-08`).

---

### 4.6 View VW-06: Smart Power, Parallel Charging & Safety View (`v1.0`)

| View Metadata | Details |
| ----- | ----- |
| **View ID / Version / Status** | `VW-06` · `v1.0` · Working Draft |
| **Governing Viewpoint** | `VP-06` (`v1.0`) — Smart Power, Parallel Charging & Safety Viewpoint |
| **Perspectives / Concerns / Aspects** | `SP-02`, `SP-04`, `SP-06` · `AC-04`, `AC-05` · `ASP-03`, `ASP-06` |
| **View Components** | `VCMP-11` (`v1.0`, `MK-08`), `VCMP-12` (`v1.0`, `LEG-03`) |

#### View Component `VCMP-11` (`v1.0`, Model Kind: `MK-08`) — Power Distribution, Parallel Charging & E-Stop Fault Isolation

```text
[EE-08 Lab AC] -> [AE-11 Single Shared Regulated Lab DC Power Supply]
                         |
                         +====> Parallel DC Bus ====> (to PCB-02 #1 .. #N)
                                                         | [IIF-11]
+--------------------------------------------------------v------------------------+
| PCB-02: SMART POWER MODULE [AE-03]                                              |
|  [Parallel DC Input] -> [Onboard CC-CV Current-Controlled Charger]              |
|                                   |                                             |
|                                   v                                             |
|  [Hardware OVP/UVP/OTP/OCP Protection FETs] <-> [Series-Cell Balancer]          |
|                                   |                                             |
|                                   v                                             |
|  [Keyed Swappable Battery Pack (2S/3S)] -> [Regulated DC-DC Output Converter]   |
|         (NTC Thermistor + BMS I2C [IIF-03])                |                    |
+------------------------------------------------------------|--------------------+
                                                             | [IIF-02 Keyed Regulated Bus]
+------------------------------------------------------------v--------------------+
| PCB-01: BASE MODULE [AE-01 / AE-02 / AE-06]                                     |
|  [Reverse-Polarity & OVP Input Clamp (ADR-04)] -> [Input V/I Monitor]           |
|      |                                                    |                     |
|      | (Always-On Logic Rail)                             | (Motor Power Rail)  |
|      v                                                    v                     |
|  [3.3V/5V LDO/Buck] -> ESP32-S3, IMU,          [AE-06 High-Side E-Stop Cutoff]  |
|                        LEDs, Diagnostics       <-- Physical E-Stop Switch       |
|                        (Stays Alive on Trip)   <-- ESP32 Safety Watchdog        |
|                                                           | (Cut <= 100 ms)     |
|                                                           v                     |
|                                                [Motor Drivers & 2x DC Channels] |
+---------------------------------------------------------------------------------+
```

#### View Component `VCMP-12` (`v1.0`, Legend: `LEG-03`) — Hardware Safety & Power Protection Specifications

| Safety / Power Function | Enforcing Entity | Target / Threshold | Enforcement Mechanism | Basis |
| ----- | :---: | ----- | ----- | :---: |
| **Motor Power E-Stop Cutoff** | `AE-06` (`PCB-01`) | **≤ 100 ms** motor power disconnect (**Hard Requirement**) | High-side P-MOSFET/load switch driven by physical E-stop + ESP32 watchdog (`ADR-09`) | `STR-29`, `SYS-S-001` |
| **Per-Cell OVP / UVP / OTP / OCP** | `AE-03` (`PCB-02`) | Hardware protection IC + NTC thermistor (**TBD — `ADR-05`**) | Autonomous hardware FET cutoff independent of MCU firmware | `SC-07`, `SYS-S-009` |
| **Parallel Charging Current Limit** | `AE-03` + `AE-11` | Per-module CC-CV current limit (**TBD — `ADR-05`**) | Integrated charger IC on each `PCB-02` prevents bus overload when ≥ 2 modules plug in parallel | `AR-02`, `ADR-05` |
| **Unregulated Input Protection** | `AE-01` (`PCB-01`) | Keyed connector + OVP/reverse-polarity clamp (**Hard Requirement**) | Prevents raw battery plug-in damage when `PCB-02` is absent (`ADR-04`) | `AC-04`, `AR-03` |
| **Continuous Operating Endurance** | `AE-03` (`PCB-02`) | **≥ 30 min** continuous runtime (**Hard Requirement**) | Pack Wh sizing against active drivetrain + ESP32 + hat load (`ADR-05`) | `CPP-04`, `SYS-P-003` |
| **Manual Battery Swap Turnaround** | `AE-03` + `AE-11` | **≤ 120 s** powered-off swap (**Hard Requirement**) | Tool-free keyed battery pack swap between experiments (`ADR-06`) | `CPP-05`, `SYS-P-028` |

**Known Issues in `VW-06` (§6.7 d):** Selection between 2S vs. 3S Li-ion/LiFePO4 cell count, exact regulated bus voltage (e.g., 12 V vs. 8.4 V), and charger/protection IC part numbers remain open under `ADR-05`. Upstream wording in `STR-13` / `SYS-D-023` regarding volatile-state preservation during swap is scheduled for harmonization with `ADR-06`.

---

### 4.7 View VW-07: Deployment & Fleet Operations View (`v1.0`)

| View Metadata | Details |
| ----- | ----- |
| **View ID / Version / Status** | `VW-07` · `v1.0` · Working Draft |
| **Governing Viewpoint** | `VP-07` (`v1.0`) — Deployment & Fleet Operations Viewpoint |
| **Perspectives / Concerns / Aspects** | `SP-01`, `SP-02`, `SP-06` · `AC-01`, `AC-03`, `AC-05`, `AC-08` · `ASP-03`, `ASP-06`, `ASP-07` |
| **View Components** | `VCMP-13` (`v1.0`, `MK-05`), `VCMP-14` (`v1.0`, `LEG-01`) |

#### View Component `VCMP-13` (`v1.0`, Model Kind: `MK-05`) — Laboratory Fleet Deployment Topology (30 m Arena)

```text
+------------------------------------------------------------------------------+
| BRAIN ROBOTICS LAB EXPERIMENTAL ARENA (Up to 30 m x 30 m, Indoor Flat/15deg) |
|                                                                              |
|   [EE-11 Overhead Projector / UWB Anchors / OptiTrack Cameras]               |
|             | (Optical / RF Pose Reference -> PCB-03 Hats)                   |
|             v                                                                |
|    (R01) <---ESP-NOW---> (R02) <---ESP-NOW---> ... <---ESP-NOW---> (R10+)    |
|      ^                     ^                                         ^       |
|      | Web BLE (Manual)    +----------- Wi-Fi / ESP-NOW -------------+       |
|      v                                        |                              |
|  [AE-08 Phone/Laptop]                [AE-09 Fleet Research Host + AP]        |
|                                                                              |
|   ------------------------------------------------------------------------   |
|   [CHARGING & MAINTENANCE BENCH]                                             |
|     [AE-11 Shared DC Supply] ===> [PCB-02 Parallel Charging Rail (N bays)]   |
|     [Charged Spare Battery Pool]   [Spare PCB-01 / PCB-03 Hats]              |
+------------------------------------------------------------------------------+
```

#### View Component `VCMP-14` (`v1.0`, Legend: `LEG-01`) — Operational Modes & Turnaround Workflow Matrix

| Operational Configuration (`SyRS §3.2`) | Primary Control Tier | Active Radio Profile (`ADR-07`) | Fleet Scale | Turnaround / Swap Workflow |
| ----- | :---: | :---: | :---: | ----- |
| **Manual Operation** (Setup, HW test, teleop) | Tier 2 (`AE-08` Web BLE App) | BLE Priority | 1-to-1, 1-to-N, M-to-N | Instant browser pairing; no native app install (`AC-08`). |
| **Automated Single-Agent Operation** | Tier 1 (`AE-02`) + Tier 3 (`AE-07`) | Wi-Fi / BLE Coexist | 1 active robot | Setup params persisted in EEPROM/SPIFFS; ≤ 4 h `PCB-03` Nav Hat swap (`CPP-09`). |
| **Full-Fleet Deployment** (Sweeping, Coop. Transport, Nav) | Tier 3 (`AE-09` Host + `AE-07` API) | Wi-Fi + ESP-NOW Priority | **≥ 10 active robots** (`CPP-01`) | Low-battery alert → stop experiment → power off → ≤ 120 s battery swap (`CPP-05`) → depleted pack placed on `AE-11` parallel charging rail. |

**Known Issues in `VW-07` (§6.7 d):** Optimal spare-battery-to-robot ratio (e.g., 1.5× vs. 2.0× packs per robot) depends on final `PCB-02` charge-rate C-rating (`ADR-05`) and lab experiment shift length.

---

## 5. Architecture Correspondences and Consistency Analysis (ISO 42010 §6.9)

### 5.1 Consistency Analysis & Known Inconsistencies (§6.9.1)

An internal consistency analysis was performed across all seven views (`VW-01`–`VW-07`), fourteen view components (`VCMP-01`–`VCMP-14`), companion ADRs (`DOC-05 / ADR`), and upstream documents (`BA`, `StRS`, `SyRS`):

* **Inter-View Entity Consistency:** All 12 architectural entities (`AE-01`–`AE-12`) defined in `VW-02` (`VCMP-03`) appear consistently across `VW-01`, `VW-03`–`VW-07`, and `IIF-01`–`IIF-12` (`VCMP-09`) with zero orphan entities.
* **Concern & Perspective Coverage:** Every stakeholder (`ST1`–`ST5`), perspective (`SP-01`–`SP-06`), concern (`AC-01`–`AC-08`), and aspect (`ASP-01`–`ASP-07`) is framed by ≥ 1 viewpoint and addressed by ≥ 1 view.
* **Requirement Coverage:** All 28 System Functions (`SF-01`–`SF-28`) and all 176 System Requirements (`SYS-*`) in `SyRS Rev 2.3` are allocated to `AE-01`–`AE-12` (`VCMP-04`) and to `MS-1`–`MS-5` + `DOC-INFO` (§7) with zero gaps or duplicates (`151 + 25 = 176`).
* **Known Inconsistency Recorded (§6.9.1):**
  * **INC-01 (`ADR-06` vs. `StRS STR-13` / `SyRS SYS-D-023`):** `ADR-06` (Accepted) establishes a **powered-off between-experiment battery replacement** workflow because setup configuration and calibration already persist in EEPROM/SPIFFS. Current `StRS Rev 2.3` (`STR-13`) and `SyRS Rev 2.3` (`SYS-D-023`) retain earlier phrasing implying volatile operational-state retention across battery swap. *Resolution:* Flagged for harmonization in the next `StRS`/`SyRS` revision (Rev 2.4).

### 5.2 Correspondence Methods (§6.9.3)

| Method ID | Correspondence Method Rule | Origin | Compliance Status (§6.9.3 Note 1) |
| :---: | ----- | :---: | :---: |
| **CM-01** | Every Stakeholder (`ST1`–`ST5`), Perspective (`SP-01`–`SP-06`), Concern (`AC-01`–`AC-08`), and Aspect (`ASP-01`–`ASP-07`) must be framed by ≥ 1 Viewpoint (`VP-*`) and addressed by ≥ 1 View (`VW-*`). | ISO 42010 §6.6–6.7 | **Satisfied** (Verified in §2.2–2.4 & §3.1). |
| **CM-02** | Every External Entity (`EE-01`–`EE-11`) and External Interface (`IF-01`–`IF-08`) in `SyRS Rev 2.3` must map to ≥ 1 Architectural Entity (`AE-*`) in `VW-01`. | `VP-01`, `MK-02` | **Satisfied** (`VCMP-02` covers `EE-01`–`EE-11` & `IF-01`–`IF-08`). |
| **CM-03** | Every Internal Interface (`IIF-01`–`IIF-12`) in `VW-05` must connect valid Architectural Entities (`AE-01`–`AE-12`) defined in `VW-02`. | `VP-02`, `VP-05`, `MK-07` | **Satisfied** (`VCMP-09` verified against `VCMP-03`). |
| **CM-04** | Every System Function (`SF-01`–`SF-28`) and System Requirement (`176 SYS-*`) in `SyRS Rev 2.3` must be allocated to ≥ 1 `AE-*` and exactly 1 Milestone/Track (`MS-1`–`MS-5` or `DOC-INFO`). | `VP-02`, `MK-04`, ISO 15288 §6.4.4 | **Satisfied** (`28/28` SFs; `151 + 25 = 176` SYS). |
| **CM-05** | Total estimated 10-robot + infrastructure BOM cost in `VW-03` (`VCMP-06`) must not exceed `SC-06` / `SYS-C-001` (`≤ 100,000 THB`). | `VP-03`, `VP-06` | **Satisfied** (60,000–78,000 THB est.; pending pilot BOM quote). |
| **CM-06** | Every essential architecture decision (`ADR-01`–`ADR-10` in `DOC-05 / ADR`) must link to ≥ 1 Concern (`AC-*`), ≥ 1 Aspect (`ASP-*`), and ≥ 1 affected AD Element (`AE-*`, `IIF-*`, `VW-*`). | ISO 42010 §6.10.1 | **Satisfied** (Verified in `DOC-05 / ADR §2–3`). |
| **CM-07** | Architectural decisions must remain consistent with upstream `StRS`/`SyRS` requirements; any intentional divergence must be logged as a known inconsistency and scheduled for upstream update. | `SAD §5.1`, `VP-07` | **Violated (Tracked — `INC-01`)**: `ADR-06` diverges from legacy volatile-state wording in `STR-13`/`SYS-D-023`; scheduled for Rev 2.4 cleanup. |

### 5.3 AD Element Correspondences (§6.9.2)

| Corr. ID | Correspondence Name & Relation | Participating AD Elements | Participating ADs / Docs | Governing Method |
| :---: | ----- | ----- | :---: | :---: |
| **COR-01** | *Refines Solution Class* | `BA:ASC3` → `SAD:ARCH-1`, `SAD:VW-03`, `ADR:ADR-01` | `BA Rev 2.3`, `SAD Rev 1.0`, `ADR Rev 1.0` | `CM-06` |
| **COR-02** | *Frames Stakeholder Concerns* | `StRS:ST1`–`ST5` ↔ `SAD:SP-01`–`SP-06` ↔ `SAD:AC-01`–`AC-08` ↔ `SAD:VP-01`–`VP-07` | `StRS Rev 2.3`, `SAD Rev 1.0` | `CM-01` |
| **COR-03** | *Binds System Boundary* | `SyRS:EE-01`–`EE-11`, `IF-01`–`IF-08` ↔ `SAD:VCMP-01`, `VCMP-02` | `SyRS Rev 2.3`, `SAD Rev 1.0` | `CM-02` |
| **COR-04** | *Refines System Elements* | `SyRS:SE-01`–`SE-10` → `SAD:AE-01`–`AE-12` (`VCMP-03`) | `SyRS Rev 2.3`, `SAD Rev 1.0` | `CM-03` |
| **COR-05** | *Allocates Functions & Requirements* | `SyRS:SF-01`–`SF-28`, `176 SYS-*` → `SAD:VCMP-04`, `MS-1`–`MS-5`, `DOC-INFO` | `SyRS Rev 2.3`, `SAD Rev 1.0` | `CM-04` |
| **COR-06** | *Connects Internal Entities* | `SAD:AE-01`–`AE-12` ↔ `SAD:IIF-01`–`IIF-12` (`VCMP-09`) ↔ `ICD-STACK`/`PWR`/`BLE`/`API` (`VCMP-08`) | `SAD Rev 1.0` | `CM-03` |
| **COR-07** | *Governs Design Choices* | `ADR:ADR-01`–`ADR-10` → `SAD:VW-01`–`VW-07`, `AE-01`–`AE-12`, `IIF-01`–`IIF-12` | `ADR Rev 1.0`, `SAD Rev 1.0` | `CM-06` |
| **COR-08** | *Tracks Upstream Harmonization* | `ADR:ADR-06` ↔ `StRS:STR-13`, `SyRS:SYS-D-023` (`INC-01`) | `ADR Rev 1.0`, `StRS Rev 2.3`, `SyRS Rev 2.3` | `CM-07` |

---

## 6. Architecture Decisions, Candidate Assessment, and Rationale (ISO 42010 §6.10)

### 6.1 Candidate Architecture Evaluation & Selection Rationale (§6.10.2)

Four candidate architectures under `ASC3` were evaluated against eight weighted criteria (`AEC-01`–`AEC-08`) to provide formal evidence of alternatives considered (`ADR-01`):

| Criterion ID | Evaluation Criterion | Weight | ARCH-1 (3-PCB ESP32 Stack) | ARCH-2 (Single-PCB ESP32) | ARCH-3 (SBC + MCU) | ARCH-4 (Commercial Base) |
| :---: | ----- | :---: | :---: | :---: | :---: | :---: |
| `AEC-01` | **Total Cost Feasibility (≤ 100,000 THB for ≥ 10 Robots + Infra)** | 20% | 5 | 5 | 2 | 1 *(Fail)* |
| `AEC-02` | **Modular 3+1 PCB Extensibility & Sensor Hat Swappability** | 15% | 5 | 2 | 4 | 2 |
| `AEC-03` | **Multi-Agent Scalability (Wi-Fi / BLE / ESP-NOW) & Fleet Control** | 15% | 5 | 4 | 5 | 3 |
| `AEC-04` | **Battery Safety (OVP/UVP/OTP/OCP), Parallel Charging & E-Stop** | 15% | 5 | 3 | 4 | 3 |
| `AEC-05` | **Power Endurance & Swappable Battery Continuity** | 10% | 5 | 3 | 3 | 2 |
| `AEC-06` | **Onboard Sensing (V/I, Torque, IMU) & Data Integrity** | 10% | 4 | 4 | 5 | 3 |
| `AEC-07` | **In-House 2/4-Layer PCB Manufacturability & Maintainability** | 10% | 5 | 4 | 3 | 2 |
| `AEC-08` | **Zero-Install Mobile/Web BLE Usability & Collaborator API** | 5% | 5 | 4 | 3 | 3 |
| — | **Weighted Score (Max 5.00)** | **100%** | **4.90 (Selected)** | **3.65** | **3.60** | **2.25** *(Budget Fail)* |

*Scoring scale: 1 = Fail, 2 = Marginal, 3 = Acceptable, 4 = Good, 5 = Strong.*  
**Selection Rationale:** **`ARCH-1`** (Modular 3-PCB ESP32 Stack + Web BLE + Multi-Radio API) is selected (`ADR-01`). It maintains a 22%–40% budget margin under the 100,000 THB cap (`SC-06`), cleanly isolates lithium battery safety & parallel charging onto `PCB-02`, enables ≤ 4 h localization swaps via `PCB-03`, and preserves `PCB-04` AUX for future optional Companion SBC expansion without penalizing the initial 10-robot BOM or power budget.

### 6.2 Architecture Decision Records (ADR) Master Index (§6.10.1)

Full ISO/IEC/IEEE 42010:2022 Clause 6.10 records (including decision authority, constraints, assumptions, rejected alternatives, trade-offs, inter-decision relationships, consequences, timestamps, and citations) are maintained in the companion document **`DOC-05 / ADR`** (`docs/architecture-decisions.md`):

| ADR ID | Decision Title | Status | Decision Owner | Affected AD Elements | Linked Concerns |
| :---: | ----- | :---: | :---: | ----- | :---: |
| **ADR-01** | Selection of Baseline System Architecture (`ARCH-1`: 3+1 PCB ESP32 Stack) | **Accepted** | `ST1`, `ST2`, `ST3` | `VW-01`–`VW-07`, `AE-01`–`AE-12` | `AC-01`–`AC-08` |
| **ADR-02** | Primary MCU Selection on `PCB-01` (`ESP32-S3`) | **Proposed** | `ST3` | `AE-01`, `AE-02`, `AE-07`, `IIF-01` | `AC-01`, `AC-03`, `AC-06` |
| **ADR-03** | Total 4-Motor Bus Current Monitoring via `INA219` (`PCB-01`) | **Accepted** | `ST3` | `AE-01`, `AE-02`, `IIF-01`, `VW-03` | `AC-06` |
| **ADR-04** | `PCB-01` Unregulated-Input Protection & Keyed Power Interlock | **Proposed** | `ST3` | `AE-01`, `AE-06`, `IIF-02`, `VW-06` | `AC-04`, `AC-07` |
| **ADR-05** | `PCB-02` Battery Topology, Parallel CC-CV Charger & Protection IC | **Open** | `ST3`, `ST2` | `AE-03`, `AE-11`, `IIF-02`, `IIF-03`, `IIF-11` | `AC-01`, `AC-04`, `AC-05` |
| **ADR-06** | Powered-Off Between-Experiment Battery Replacement Workflow (`CPP-05`) | **Accepted** | `ST2`, `ST3`, `ST4` | `AE-02`, `AE-03`, `AE-11`, `VW-06`, `VW-07` | `AC-05` |
| **ADR-07** | ESP32 2.4 GHz Radio Coexistence Strategy (`Wi-Fi` + `BLE` + `ESP-NOW`) | **Proposed** | `ST3` | `AE-02`, `AE-07`, `AE-08`, `IIF-07`–`IIF-09` | `AC-03`, `AC-08` |
| **ADR-08** | Standardized `PCB-03` Nav Hat & `PCB-04` AUX / Future SBC Bus (`ICD-STACK`) | **Proposed** | `ST3`, `ST1` | `AE-01`, `AE-04`, `AE-05`, `IIF-05`, `IIF-06` | `AC-01`, `AC-02`, `AC-07` |
| **ADR-09** | Independent Hardware E-Stop Motor-Power Cutoff (`AE-06`, ≤ 100 ms) | **Proposed** | `ST3`, `ST4` | `AE-01`, `AE-06`, `IIF-04`, `VW-06` | `AC-04` |
| **ADR-10** | Purpose-Built ISO 42010:2022 Viewpoint Set & Git/Markdown ADL | **Accepted** | `ST1`, `ST3` | `SAD`, `ADR`, `VP-01`–`VP-07`, `MK-01`–`MK-08` | `AC-01`, `AC-07`, `AC-08` |

### 6.3 Key Architectural Risks & Mitigations

| Risk ID | Architectural Risk | Likelihood / Impact | Mitigation Strategy | Linked ADR |
| :---: | ----- | :---: | ----- | :---: |
| AR-01 | **2.4 GHz Radio Contention (Wi-Fi + BLE + ESP-NOW on Single ESP32):** Shared RF front-end can cause latency spikes or packet drops at ≥ 10 robots. | High / Medium | Mode-based radio priority profiles (Web BLE for manual/setup; ESP-NOW/Wi-Fi for 10-robot fleet) + lossless onboard flash/SD telemetry logging (`AE-10`). | `ADR-07` |
| AR-02 | **Parallel Charging Inrush or Thermal Runaway on `PCB-02`:** Plugging 10 Smart Power Modules in parallel to one DC supply could cause overcurrent or thermal stress. | Medium / High | Per-module CC-CV current limiting, NTC thermistor OTP cutoff, per-cell hardware OVP/UVP/OCP protection IC, and current-limited shared lab DC supply. | `ADR-05` |
| AR-03 | **Accidental Unregulated Battery Connection to `PCB-01`:** Plugging a raw battery directly into `PCB-01` (which lacks a main regulator) could damage electronics. | Medium / High | Keyed polarized connector matching only `PCB-02`, input reverse-polarity/OVP clamp on `PCB-01`, and prominent silkscreen warning. | `ADR-04` |
| AR-04 | **Motor-Bus Current Measurement Noise:** PWM switching transients on the shared `6.0V_MOT` rail can introduce ripple into aggregate 4-motor current readings. | Low / Low | Mitigated by `ADR-03`: digital I2C `INA219` with built-in averaging/conversion filtering on the regulated `6.0V_MOT` bus (per-motor analog torque sensing removed). | `ADR-03` |
| AR-05 | **Inter-Board Stack Connector Fatigue or Misalignment:** Repeated swapping of `PCB-03` Hats and `PCB-02` Power Modules in student lab use. | Medium / Medium | Robust shrouded/keyed board-to-board headers with M3 brass standoffs providing mechanical strain relief (`ICD-STACK`). | `ADR-08` |
| AR-06 | **Unflushed Experiment Log Loss on Abrupt Power-Off:** Powering off mid-experiment before stopping telemetry recording could lose buffered samples. | Low / Low | Clean buffer flush on experiment stop (`SYS-D-018`); setup configuration and calibration are already persisted in EEPROM/SPIFFS. | `ADR-06` |

---

## 7. Development Milestones & System Requirement Allocation (`176 SYS-*`)

To keep hardware, firmware, and software engineering milestones focused on buildable and testable deliverables, all **176 System Requirements (`SYS-*`)** from *System Requirements Specification (SyRS), Revision 2.3* are partitioned into:

1. **Five Engineering Development Milestones (`MS-1`–`MS-5`):** **151 technical development requirements** (`35 + 47 + 16 + 11 + 42 = 151`).
2. **Cross-Cutting Documentation & Information Management Track (`DOC-INFO`):** **25 documentation, specification, configuration-management, and information-access requirements** maintained continuously under `AE-12`.

Every requirement is assigned to **one primary bucket** (`151 + 25 = 176`, 100% exact coverage with zero gaps or duplicates, satisfying `CM-04`).

### 7.1 Milestone Roadmap Overview

| Milestone ID | Milestone Name | Primary Engineering Scope & Deliverables | Mapped Entities | Key Exit Gate / Verification | Req. Count |
| :---: | ----- | ----- | :---: | ----- | :---: |
| MS-1 | **Base Module Electronics** | `PCB-01` hardware (ESP32-S3, IMU, motor driver + current-sense torque circuit, input V/I sense, 2× DC on/off, 2× RC servo, ≤ 100 ms hardware E-stop cutoff, multi-colour LEDs, `ICD-STACK` headers for `PCB-02`/`03`/`04`) + modular chassis/drivetrain. | `AE-01`, `AE-05`, `AE-06` | Bench bring-up on regulated supply; E-stop cutoff ≤ 100 ms on scope; IMU, encoders, motor current, input V/I, 2× DC & 2× servo verified; BOM within per-unit target. | **35** |
| MS-2 | **Base Module Firmware** | ESP32 main firmware on `PCB-01`: closed-loop motor PID & motion limits, motor-current torque prediction, ≥ 10 Hz IMU/encoder/V/I acquisition, onboard non-volatile telemetry logging, POST self-diagnostics, E-stop/watchdog safety state machine, and local fault alerts. | `AE-02`, `AE-06`, `AE-10` | Closed-loop velocity/torque test; POST & fault-alert latency ≤ 500 ms; lossless onboard log verified; safe stop on comms/E-stop loss. | **47** |
| MS-3 | **Power Module Electronics + Firmware** | `PCB-02` Smart Power Module hardware & BMS firmware: swappable battery pack, regulated DC-DC output rail, integrated current-controlled charger for **parallel DC bus charging**, series-cell balancer, hardware OVP/UVP/OTP/OCP protection, and BMS telemetry to `PCB-01`. | `AE-03`, `AE-06`, `AE-11` | Continuous ≥ 30 min runtime (`CPP-04`); ≤ 120 s manual battery swap (`CPP-05`); parallel charging of ≥ 2 modules from one DC supply; OVP/UVP/OTP/OCP trip tests pass. | **16** |
| MS-4 | **Manual Software** | Tier 2 zero-install **Mobile Phone & Web App over Web BLE**: single-robot & multi-operator teleoperation (1-to-1, 1-to-N, M-to-N), 2× DC & 2× servo toggles, parameter configuration, mode switching, remote E-stop with execution confirmation, and live battery/motor/torque/fault alerts. | `AE-08` | Mobile phone & laptop browser connect via Web BLE; smooth manual drive & actuator control; remote E-stop confirmed; fault/low-battery notifications displayed. | **11** |
| MS-5 | **Research API** | Tier 3 **High-Level Control API over ESP32 Wi-Fi, BLE & ESP-NOW** + `PCB-03` Navigation Hat (Overhead Projector / UWB / OptiTrack) + Offboard Fleet Host: autonomous navigation, ≤ 10 cm waypoint accuracy, obstacle/reciprocal collision avoidance, ≥ 10-robot fleet coordination & energy/utilization tracking, time-synced data export, and collaborator SDK. | `AE-04`, `AE-07`, `AE-09`, `AE-10` | ≥ 10 robots connected & coordinated at ≥ 10 Hz across 30 m lab (`CPP-01`, `CPP-06`–`CPP-08`); Nav Hat swapped in ≤ 4 h (`CPP-09`); cooperative mission & collaborator API demo pass. | **42** |
| — | **Engineering Subtotal (`MS-1`–`MS-5`)** | **Hardware, Firmware, Manual App & Research API Deliverables** | `AE-01`–`AE-11` | **Technical System Verification** | **151** |
| DOC-INFO | **Documentation & Information Management** *(Cross-Cutting Track)* | Schematics, BoM, assembly/maintenance guides, ICD/API/SDK docs, LED/mounting/coupling specs, data-format & retention policies, Git version control, and release/config traceability (see §7.3). | `AE-12` | All required design docs, BoM, Git tags, and user/API guides published & synchronized with each milestone release. | **25** |
| — | **Total SyRS Coverage** | **Complete SyRS Rev 2.3 Allocation (Zero Untraced Requirements)** | `AE-01`–`AE-12` | **Full System & Documentation Baseline** | **176** |

> **Cross-Milestone Note:** System-wide budget cap `SYS-C-001` (≤ 100,000 THB for ≥ 10 robots + shared infrastructure) is assigned primarily to `MS-1` as the initial hardware BOM gate, re-verified at `MS-3` (power & charging BOM), and closed at `MS-5` (full 10-robot + Navigation Hat procurement).

### 7.2 Development Requirements Categorized by Milestone (`151 Requirements`)

#### 7.2.1 MS-1: Base Module Electronics (`35 Requirements`)

| Category | Allocated `SYS-*` IDs | Engineering Focus in MS-1 |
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

#### 7.2.2 MS-2: Base Module Firmware (`47 Requirements`)

| Category | Allocated `SYS-*` IDs | Engineering Focus in MS-2 |
| ----- | ----- | ----- |
| **Functional (13)** | `SYS-F-006`, `SYS-F-014`, `SYS-F-016`, `SYS-F-017`, `SYS-F-018`, `SYS-F-020`, `SYS-F-021`, `SYS-F-023`, `SYS-F-026`, `SYS-F-027`, `SYS-F-028`, `SYS-F-029`, `SYS-F-034` | Closed-loop motion control, robot configuration, IMU & motor-current sensing (torque prediction), operational measurement acquisition & onboard logging, POST self-diagnostics, fault diagnosis, remote mode switching, heartbeat telemetry, and E-stop firmware trip. |
| **Performance (8)** | `SYS-P-009`, `SYS-P-016`, `SYS-P-017`, `SYS-P-018`, `SYS-P-020`, `SYS-P-021`, `SYS-P-024`, `SYS-P-029` | Motion acceleration/velocity limits, data integrity, comms-loss safe response, abnormal-condition detection, motor-current/electrical sampling accuracy, ≥ 10 Hz telemetry rate, and ≤ 500 ms fault alert generation. |
| **Data (12)** | `SYS-D-001`, `SYS-D-002`, `SYS-D-003`, `SYS-D-005`, `SYS-D-012`, `SYS-D-013`, `SYS-D-014`, `SYS-D-015`, `SYS-D-016`, `SYS-D-017`, `SYS-D-018`, `SYS-D-019` | Structured, robot-ID-tagged acquisition & onboard non-volatile logging of input bus voltage, motor current/torque, IMU orientation, wheel encoders, and heartbeats. |
| **User Interface (1)** | `SYS-UI-013` | Local visual/audible critical-fault & low-battery alerts. |
| **Interfaces (2)** | `SYS-IF-006`, `SYS-IF-015` | Remote E-stop software interface and clean HAL/driver-to-control-algorithm firmware boundaries. |
| **Safety (8)** | `SYS-S-002`, `SYS-S-004`, `SYS-S-005`, `SYS-S-007`, `SYS-S-008`, `SYS-S-010`, `SYS-S-015`, `SYS-S-017` | E-stop override & authorized reset interlock, E-stop link-loss safe stop, startup/shutdown/recovery motion inhibit, overcurrent motor fault reporting, POST readiness gate, and indoor speed limits. |
| **Maintainability (2)** | `SYS-M-002`, `SYS-M-005` | Independent firmware updates (OTA/USB) and modular firmware extensibility. |
| **Transition (1)** | `SYS-TR-002` | Reuse/adaptation of existing compatible lab firmware/libraries. |

#### 7.2.3 MS-3: Power Module Electronics + Firmware (`16 Requirements`)

| Category | Allocated `SYS-*` IDs | Engineering Focus in MS-3 |
| ----- | ----- | ----- |
| **Functional (2)** | `SYS-F-022`, `SYS-F-030` | Battery voltage, current, temperature reporting and SoC monitoring with low-energy threshold warnings. |
| **Performance (2)** | `SYS-P-003`, `SYS-P-028` | ≥ 30 min continuous operating endurance and ≤ 120 s manual battery swap. |
| **Data (4)** | `SYS-D-009`, `SYS-D-010`, `SYS-D-011`, `SYS-D-023` | Robot-ID/timestamped battery V/I/T logging (`SYS-D-023` tracked under `INC-01` / `ADR-06`). |
| **Interfaces (3)** | `SYS-IF-005`, `SYS-IF-017`, `SYS-IF-018` | Parallel DC charging electrical interface, accessible swappable battery mechanical/electrical interface, and BMS SoC/telemetry interface to `PCB-01`. |
| **Safety (3)** | `SYS-S-009`, `SYS-S-011`, `SYS-S-018` | Per-cell OVP/UVP/OTP/OCP limit detection & reporting, motion inhibit during battery swap, and full lithium battery risk-control compliance during parallel charging/handling. |
| **Maintainability (2)** | `SYS-M-006`, `SYS-M-010` | Compatible swappable battery replacement and immediate return to service without HW/SW reconfiguration. |

#### 7.2.4 MS-4: Manual Software — Mobile & Web BLE App (`11 Requirements`)

| Category | Allocated `SYS-*` IDs | Engineering Focus in MS-4 |
| ----- | ----- | ----- |
| **Functional (2)** | `SYS-F-001`, `SYS-F-002` | Wireless manual control of individual robot & attached 2× DC / 2× servo modules across 1-to-1, 1-to-N, and M-to-N operator configurations via Web BLE. |
| **User Interface (7)** | `SYS-UI-001`, `SYS-UI-002`, `SYS-UI-003`, `SYS-UI-005`, `SYS-UI-007`, `SYS-UI-010`, `SYS-UI-015` | Mobile/web manual joystick UI, per-robot parameter config, live robot/battery/motor/torque status, warnings/faults, remote E-stop button, and manual/autonomous mode switch. |
| **Safety (2)** | `SYS-S-003`, `SYS-S-014` | Explicit operator confirmation when remote E-stop is accepted/executed, and real-time critical-fault & low-battery operator notifications. |

#### 7.2.5 MS-5: Research API — ESP32 Radio, Navigation Hat & Fleet (`42 Requirements`)

| Category | Allocated `SYS-*` IDs | Engineering Focus in MS-5 |
| ----- | ----- | ----- |
| **Functional (15)** | `SYS-F-003`, `SYS-F-004`, `SYS-F-005`, `SYS-F-007`, `SYS-F-008`, `SYS-F-009`, `SYS-F-010`, `SYS-F-011`, `SYS-F-012`, `SYS-F-013`, `SYS-F-019`, `SYS-F-025`, `SYS-F-031`, `SYS-F-032`, `SYS-F-033` | Autonomous navigation, pose estimation, path/obstacle planning, ESP-NOW/Wi-Fi robot-to-robot comms, multi-agent coordination & task allocation, cooperative missions & coupled operation, fleet monitoring/energy/utilization tracking, custom algorithm runtime, and external collaborator APIs/SDKs. |
| **Performance (11)** | `SYS-P-006`, `SYS-P-007`, `SYS-P-010`, `SYS-P-011`, `SYS-P-012`, `SYS-P-013`, `SYS-P-014`, `SYS-P-022`, `SYS-P-023`, `SYS-P-025`, `SYS-P-026` | ≤ 10 cm waypoint accuracy, trajectory tracking, obstacle & reciprocal multi-robot collision avoidance, ≥ 10 simultaneous active robots over 30 m lab area, packet delivery verification, and ≤ 4 h `PCB-03` Navigation Hat / sensor integration. |
| **Data (5)** | `SYS-D-004`, `SYS-D-008`, `SYS-D-020`, `SYS-D-021`, `SYS-D-022` | Multi-robot time synchronization, experiment ID tagging, fleet utilization logs, software-version-linked experiment records, and offline research data retrieval. |
| **User Interface (5)** | `SYS-UI-004`, `SYS-UI-006`, `SYS-UI-011`, `SYS-UI-012`, `SYS-UI-014` | Fleet-level dashboard GUI (position, battery, link quality, mission state, availability), fleet parameter config, utilization monitoring, and recorded research data access. |
| **Interfaces (3)** | `SYS-IF-001`, `SYS-IF-003`, `SYS-IF-004` | Robot-to-robot (ESP-NOW/Wi-Fi), external computing/network, and research software/data tool interfaces. |
| **Safety (1)** | `SYS-S-006` | Defined safe response when inter-robot communication is interrupted during cooperative missions. |
| **Transition (1)** | `SYS-TR-004` | Migration/integration of existing lab research data into the platform data structure. |
| **Environment (1)** | `SYS-ENV-003` | External position-reference ingestion via `PCB-03` Navigation Hat (Overhead Projector / UWB / OptiTrack). |

### 7.3 Separated Documentation & Information Management Track (`DOC-INFO`, `25 Requirements`)

| Category | Allocated `SYS-*` IDs | Documentation / Information Deliverable | Synced With |
| ----- | ----- | ----- | :---: |
| **Technical & User Docs (11)** | `SYS-DOC-001`–`SYS-DOC-011` | Operating/maintenance procedures, architecture/interface docs, BoM (specs & suppliers), source code docs, HW/SW revision records, comms/API/data format docs, KiCad schematics, mechanical assembly guides, software build instructions, and collaborator API/SDK guides. | `MS-1`–`MS-5` |
| **Interface & UI Specs (5)** | `SYS-UI-009`, `SYS-IF-009`, `SYS-IF-011`, `SYS-IF-013`, `SYS-IF-016` | Documented LED state-mapping table, mechanical mounting dimensions/fasteners (`ICD-STACK`), end-effector power/signal specs, robot-to-robot coupling geometry specs, and external collaborator protocol specs (`ICD-API`). | `MS-1`, `MS-2`, `MS-5` |
| **Data Format & Retention (2)** | `SYS-D-006`, `SYS-D-007` | Documented machine-readable telemetry/log schemas and research data archiving/retention policy. | `MS-2`, `MS-5` |
| **Configuration Management (6)** | `SYS-CM-001`–`SYS-CM-006` | Version-tagged software releases, version-controlled config files, centralized Git repository, per-robot HW/SW config records, experiment-to-version linkage, and deployed-version query mechanism. | Continuous (`MS-2`–`MS-5`) |
| **Information Access (1)** | `SYS-TR-003` | Open laboratory access to technical documentation, BoM, source code, and software resources. | Continuous |

---

## Appendix A: ISO/IEC/IEEE 42010:2022 Conformance Verification Matrix

Per **ISO/IEC/IEEE 42010:2022 Clause 4**, conformance is claimed for: (1) this **Architecture Description (Clause 6)**, (2) the seven **Architecture Viewpoints (Clause 8.1)**, and (3) the eight **Model Kinds (Clause 8.2)**. No tailoring is applied.

| ISO 42010:2022 Clause | Normative Requirement Summary | Status | Evidence in this AD (`SAD`) & Companion `ADR` |
| :---: | ----- | :---: | ----- |
| **§6.1** | Identify EoI, expected environment, intended purpose, identifying & supplementary info. | **Conformant** | §1.1–1.5 (EoI, 5 environment contexts, purpose, metadata, change history, glossary, references). |
| **§6.2** | Identify stakeholders, impacts, prior evaluation recommendations, resource limitations, non-conformances. | **Conformant** | §2.1 (`ST1`–`ST5`, current/future impacts, BA & Rev 0.1 review inputs, limitations, zero non-conformances). |
| **§6.3** | Identify stakeholder perspectives, associate with stakeholders, enumerate resulting concerns. | **Conformant** | §2.2 (`SP-01`–`SP-06` mapped to `ST1`–`ST5` and `AC-01`–`AC-08`). |
| **§6.4** | Identify concerns relevant to EoI and associate with holding stakeholders. | **Conformant** | §2.3 (`AC-01`–`AC-08` as interrogative questions mapped many-to-many to `ST1`–`ST5`). |
| **§6.5** | Identify aspects relevant to EoI and associate with applicable concerns. | **Conformant** | §2.4 (`ASP-01`–`ASP-07` mapped to `AC-01`–`AC-08` and evidenced in `VW-01`–`VW-07`). |
| **§6.6 & §8.1** | Include versioned viewpoints conforming to Clause 8.1; frame every concern and perspective. | **Conformant** | §3.1 (`VP-01`–`VP-07`, all `v1.0`, full Annex B.2 / Clause 8.1 specification). |
| **§6.7** | Include ≥ 1 versioned view per viewpoint addressing all perspectives, concerns, aspects, and known issues. | **Conformant** | §4.1–4.7 (`VW-01`–`VW-07`, all `v1.0`, each with explicit Known Issues per §6.7 d). |
| **§6.8 & §8.2** | Compose views from versioned view components governed by model kinds (§8.2) or legends. | **Conformant** | §3.2 (`MK-01`–`MK-08`, `LEG-01`–`LEG-03`, all `v1.0`) & §4 (`VCMP-01`–`VCMP-14`, all `v1.0`). |
| **§6.9** | Record consistency analysis, known inconsistencies, correspondences, and correspondence methods with satisfaction status. | **Conformant** | §5.1–5.3 (`INC-01`, `CM-01`–`CM-07` with Satisfied/Violated status, `COR-01`–`COR-08`). |
| **§6.10** | Record essential architecture decisions, rejected alternatives, and rationale (for viewpoints, ADF/ADL, decisions, limitations). | **Conformant** | §1.6, §3.1, §6.1–6.2, and full Clause 6.10 catalog in **`DOC-05 / ADR`** (`docs/architecture-decisions.md`). |

---

**End of System Architecture Description (SAD) — Revision 1.0 (Working Draft)**
