# System Requirements Specification (SyRS)

**System:** Mobile Robot Platform for Multi-Agent Robotic System Research  
**Organization:** BRAIN Robotics Laboratory, School of Information Science and Technology (IST), VISTEC  
**Document Status:** Working Draft  
**Revision:** 2.3

---

## 1. Introduction

### 1.1 Purpose

The purpose of this System Requirements Specification (SyRS) is to define the system-level requirements for the Mobile Robot Platform for Multi-Agent Robotic System Research.

This specification transforms stakeholder requirements, operational concepts, system constraints, and critical performance measures into a technical description of the system. It defines the functional capabilities, performance characteristics, data requirements, user interactions, interfaces, safety considerations, maintainability requirements, and transition requirements of the proposed system.

The specification establishes a basis for:

1. System architecture and design.
2. Hardware and software development.
3. System integration.
4. System verification and validation.
5. Technical performance assessment.
6. System maintenance and evolution.

Each system requirement shall be uniquely identified, unambiguous, verifiable, and traceable to its originating stakeholder requirement, system function, constraint, or quality characteristic.

### 1.2 Scope

The Mobile Robot Platform for Multi-Agent Robotic System Research is a modular and extensible robotic platform intended to support the development, integration, deployment, and operation of individual and multiple mobile robots for research and experimentation.

The system shall provide a common hardware and software foundation that enables researchers to develop, integrate, and evaluate robotic capabilities without requiring substantial redesign of the underlying platform.

The system shall support the following primary operational configurations:

1. **Manual Operation:** An operator directly controls an individual robot or multiple assigned robots through a remote-control interface.
2. **Automated Single-Agent Operation:** An individual robot autonomously performs assigned tasks using its onboard sensing, localization, navigation, and motion-control capabilities.
3. **Full-Fleet Deployment:** Multiple robots operate within a common system, communicating and coordinating their activities to execute individual or cooperative missions.

The platform is intended to support research activities including:

* Region sweeping.
* Cooperative object transportation.
* Cooperative robot mobility.
* Multi-agent navigation and localization.
* Robot-to-robot communication and coordination.
* Evaluation of robotic hardware and integrated capabilities.
* Development and evaluation of custom control algorithms.
* Research data acquisition, recording, and analysis.

The initial system implementation shall support simultaneous network connection, monitoring, and coordination of at least 10 active robotic platforms.

The system shall provide reusable hardware and software components, standardized interfaces, configurable operational capabilities, research data acquisition and management, fleet monitoring, energy management, and maintenance support.

The system shall accommodate future hardware and software integration and capability expansion without requiring substantial redesign of the underlying platform architecture.

### 1.3 Reference Documents

The specification is developed with consideration of the following references:

* ISO/IEC/IEEE 29148 — Requirements Engineering.
* ISO/IEC/IEEE 15288 — System Life Cycle Processes.
* ISO 17469-1:2015 — Strategic Planning and Development.
* BABOK Guide — Business Analysis.
* OMG Business Motivation Model (BMM).

The primary stakeholder requirements source is:

* Stakeholder Needs and Requirements Definition Process Worksheet, Revision 2.3.

The preliminary business analysis source is:

* Business Analysis Process Worksheet — Mobile Robot Platform for Multi-Agent Robotic System Research, Revision 2.3.

Applicable editions and specific clauses shall be confirmed when the document is baselined.

### 1.4 Definitions and Abbreviations

#### 1.4.1 Definitions

| Term | Definition |
| ----- | ----- |
| System | The Mobile Robot Platform for Multi-Agent Robotic System Research, including its robotic platforms, software, communication, coordination, and supporting capabilities. |
| Robot | An individual mobile robotic platform operating as part of the system. |
| Fleet | A collection of robots connected to and managed within a common system. |
| Mission | An assigned operational objective or set of tasks to be performed by an individual robot or a group of robots. |
| Operational Configuration | A defined arrangement of system operation, including Manual Operation, Automated Single-Agent Operation, or Full-Fleet Deployment. |
| Manual Operation | An operational configuration in which a human operator directly controls the movement or other functions of one or more assigned robots. |
| Automated Single-Agent Operation | An operational configuration in which an individual robot autonomously executes assigned tasks using its onboard capabilities. |
| Full-Fleet Deployment | An operational configuration in which multiple robots operate within a common system and may coordinate their activities to execute assigned missions. |
| Active Robot | A robot that is connected to the operational system and available for or participating in an assigned operation. |
| Teleoperation | Remote control of a robot by a human operator through a communication link. |
| End-Effector | A task-specific device attached to a robot to perform a particular operation. |
| Operational Measurement | A measurement acquired during system operation, such as electrical voltage, current, temperature, encoder counts, or IMU data. |
| Telemetry | Operational measurements and system-state information transmitted between system components or to an external monitoring interface. |
| System State | Information describing the operational condition of an individual robot or the overall system. |
| Safe State | A defined system condition intended to prevent or minimize hazardous behaviour following an emergency command, detected fault, or other specified abnormal condition. |
| Replaceable Battery | A battery module designed to be physically removed and replaced with a compatible battery module. |
| Emergency Stop | A safety mechanism that initiates the defined emergency-stopping response to bring the affected robot or system into its specified safe state. |
| System Element | A logical part of the system that represents a distinct set of responsibilities or capabilities and is used for system decomposition and requirement allocation. |
| Critical Performance Measure (CPM) | A stakeholder-level measure used to express an important performance objective of the proposed system. |
| Critical Performance Parameter (CPP) | A measurable system-level parameter used to evaluate technical performance against an associated performance objective. |

#### 1.4.2 Abbreviations

| Abbreviation | Definition |
| ----- | ----- |
| CPM | Critical Performance Measure |
| CPP | Critical Performance Parameter |
| DSN | Derived Stakeholder Need |
| EE | External Entity |
| IF | Interface |
| MARS | Multi-Agent Robotic System |
| QC | Critical Quality Characteristic |
| SC | System Constraint |
| SE | System Element |
| SF | System Function |
| STR | Stakeholder Requirement |
| SYS | System Requirement |
| SyRS | System Requirements Specification |
| StRS | Stakeholder Requirements Specification |
| UI | User Interface |

---

## 2. System Description

### 2.1 System of Interest

The system of interest is the Mobile Robot Platform for Multi-Agent Robotic System Research.

The system provides reusable robotic hardware, software, communication, coordination, and management capabilities to support research and experimentation involving individual and multiple mobile robots.

The platform is intended to provide a common technical foundation upon which different research applications can be developed without requiring substantial redesign of the underlying robotic platform.

The system shall support the integration of new technologies, sensors, actuators, communication modules, and software capabilities through standardized interfaces.

### 2.2 System Boundary

The system boundary identifies the components and capabilities included within the proposed system and distinguishes them from external entities with which the system interacts.

#### 2.2.1 Internal System Elements

| ID | System Element | Description |
| ----- | ----- | ----- |
| SE-01 | Robotic Hardware Platform | Chassis, sensors, actuators, embedded controllers, motor drivers, and onboard power systems. |
| SE-02 | Software Platform | Robot control software, application software, reusable libraries, and runtime environments. |
| SE-03 | Hardware and Software Integration | Interfaces and mechanisms for integrating hardware modules, embedded systems, and software components. |
| SE-04 | Robot Communication and Coordination | Robot-to-robot communication, telemetry exchange, and multi-agent coordination. |
| SE-05 | Mission Execution | Execution of robotic missions, including sweeping, transportation, cooperative mobility, navigation, and localization. |
| SE-06 | Fleet Management | Robot monitoring, resource allocation, energy management, charging coordination, and reassignment. |
| SE-07 | Research Data Management | Acquisition, synchronization, recording, storage, and retrieval of operational measurements and system-state data. |
| SE-08 | Operational Interaction | User interfaces, remote control, monitoring, and operational feedback. |
| SE-09 | Maintenance and Fault Management | Diagnostics, troubleshooting, component replacement, and return-to-service activities. |
| SE-10 | Configuration and Evolution | Platform configuration, version management, reconfiguration, and technology integration. |

#### 2.2.2 External Entities

| ID | External Entity | Description |
| ----- | ----- | ----- |
| EE-01 | Lab Advisor | Provides research direction and technical supervision. |
| EE-02 | Project Owner | Defines project objectives and manages resources. |
| EE-03 | Engineer | Develops, integrates, tests, and maintains the system. |
| EE-04 | Operator | Operates and monitors robotic platforms. |
| EE-05 | External Collaborator | Participates in collaborative research and technology integration. |
| EE-06 | Physical Operating Environment | Physical environments, terrain, obstacles, and surrounding conditions. |
| EE-07 | External Communication Infrastructure | External communication networks and supporting infrastructure. |
| EE-08 | Electrical Power Infrastructure | External electrical power supply. |
| EE-09 | Charging and Battery-Swapping Facilities | Charging stations and battery replacement resources. |
| EE-10 | Laboratory and Testing Facilities | Development laboratories, fabrication equipment, and testing facilities. |
| EE-11 | External Positioning Infrastructure | External systems providing position references for robotic localization, such as motion-capture systems or other compatible positioning systems. |

#### 2.2.3 External System Interfaces

| ID | Interface | Interacting Entities | Description |
| ----- | ----- | ----- | ----- |
| IF-01 | User Interface | EE-01 to EE-05 | Commands, configuration, monitoring, and system feedback. |
| IF-02 | Physical Interface | EE-06 | Physical interaction through robot movement, sensing, and actuation. |
| IF-03 | Communication Interface | EE-07 | Information exchange through external communication infrastructure. |
| IF-04 | Power Interface | EE-08 | Electrical power input and charging. |
| IF-05 | Charging Interface | EE-09 | Energy transfer and battery replacement. |
| IF-06 | Development and Testing Interface | EE-10 | Hardware and software development, integration, and testing. |
| IF-07 | Collaboration Interface | EE-05 | Technical information, software, hardware, and integration resources. |
| IF-08 | External Positioning Interface | EE-11 | Exchange of external position-reference data between the positioning infrastructure and the robotic platform to support localization. |

### 2.3 System Boundary Statement

The system includes robotic hardware, software, hardware and software integration, robot communication and coordination, mission execution, fleet management, research data management, operational interaction, maintenance and fault management, and configuration and evolution capabilities.

The system interacts with stakeholders, physical operating environments, external communication infrastructure, external positioning infrastructure, electrical power infrastructure, charging facilities, and laboratory and testing facilities.

The system boundary does not prescribe a specific hardware architecture, communication technology, navigation algorithm, or multi-agent coordination algorithm. These implementation decisions shall be addressed during system architecture and design.

### 2.4 Initial Fleet Baseline

The initial system implementation shall support simultaneous network connection, monitoring, and coordination of at least 10 active robotic platforms.

This baseline establishes the initial deployment scale for architecture design, integration, verification, and performance assessment.

The initial fleet capacity shall not be interpreted as the maximum architectural limit. Future expansion shall be evaluated according to hardware resources, communication infrastructure, computational resources, and operational requirements.

---

## 3. System Functions

### 3.1 Objective

This section identifies the functions that the system must perform to support its intended operational capabilities and satisfy stakeholder requirements.

System functions describe what the system must do independently of how the functions are implemented.

They provide the basis for deriving system requirements and allocating functions to hardware, embedded software, application software, and external operators.

### 3.2 Operational Modes

#### 3.2.1 Manual Operation

Manual Operation allows an operator to directly control an individual robot or multiple robots.

Representative applications include:

* Robot mobility evaluation.
* Cooperative docking.
* Gripper and end-effector evaluation.
* Cooperative object transportation.
* Hardware and actuator testing.
* Evaluation of physical interactions between multiple robots.

#### 3.2.2 Automated Single-Agent Operation

Automated Single-Agent Operation allows an individual robot to autonomously execute assigned tasks using onboard sensing, localization, navigation, and control capabilities.

Representative applications include:

* Autonomous navigation.
* Localization and position estimation.
* Path planning and trajectory execution.
* Obstacle detection and avoidance.
* Autonomous task execution.
* Robot status monitoring and data recording.

#### 3.2.3 Full-Fleet Deployment

Full-Fleet Deployment allows multiple robots to operate as a coordinated multi-agent robotic system.

Robots communicate and coordinate their activities using centralized or decentralized control and coordination mechanisms, depending on the research application.

Representative applications include:

* Region sweeping.
* Cooperative object transportation.
* Cooperative robot mobility.
* Multi-agent navigation and localization.
* Fleet coordination.
* Task allocation and reassignment.
* Fleet energy management.
* Distributed operation.

### 3.3 System Function Identification

#### 3.3.1 Operational Functions

| ID | System Function | Description | Applicable Mode |
| ----- | ----- | ----- | ----- |
| SF-01 | Manual Robot Control | Allow an operator to control individual robot movement and actuators. | Manual |
| SF-02 | Multi-Robot Manual Control | Allow an operator to control multiple robots. | Manual |
| SF-03 | Hardware Capability Evaluation | Support mobility, docking, manipulation, and cooperative transportation experiments. | Manual |
| SF-04 | Autonomous Navigation | Navigate an individual robot toward a destination or assigned trajectory. | Single-Agent |
| SF-05 | Localization | Estimate robot position and orientation. | Single-Agent |
| SF-06 | Path Planning and Obstacle Handling | Generate and execute navigation paths while accounting for obstacles. | Single-Agent |
| SF-07 | Autonomous Motion Control | Execute commanded movements and trajectories. | Single-Agent |
| SF-08 | Robot Communication | Exchange information between robotic platforms. | Full-Fleet |
| SF-09 | Multi-Agent Coordination | Coordinate the actions of multiple robots. | Full-Fleet |
| SF-10 | Task Allocation and Reassignment | Assign and reassign tasks according to mission requirements and available resources. | Full-Fleet |
| SF-11 | Cooperative Mission Execution | Execute cooperative robotic missions. | Full-Fleet |
| SF-12 | Fleet Monitoring | Monitor robot availability, health, battery, connectivity, and mission progress. | Full-Fleet |
| SF-13 | Fleet Energy Management | Monitor energy availability and coordinate charging and battery replacement. | Full-Fleet |
| SF-14 | Fleet Deployment | Configure and deploy multiple robots for assigned missions. | Full-Fleet |

#### 3.3.2 Supporting Functions

| ID | System Function | Description |
| ----- | ----- | ----- |
| SF-15 | Platform Configuration | Configure hardware modules, sensors, actuators, controllers, and software. |
| SF-16 | Hardware and Software Integration | Integrate hardware, embedded systems, communication components, and software. |
| SF-17 | System Reconfiguration | Modify configurations to accommodate changing research requirements. |
| SF-18 | Research Data Acquisition | Acquire electrical, motor, motion-related, and robot-state measurements. |
| SF-19 | Research Data Management | Synchronize, record, store, and retrieve operational data. |
| SF-20 | System Monitoring and Status Reporting | Provide system-state and operational information to users. |
| SF-21 | Fault Management and Recovery | Detect, diagnose, and recover from hardware, software, and communication faults. |
| SF-22 | Maintenance Support | Support hardware repair, replacement, software updates, and return to service. |
| SF-23 | Operational Readiness Assessment | Perform startup diagnostics and determine robot readiness for deployment. |
| SF-24 | Software and Configuration Management | Maintain identifiable software releases and configuration versions. |
| SF-25 | Fleet Resource Tracking | Record fleet utilization, deployment, and resource allocation information. |
| SF-26 | Emergency Stopping | Initiate emergency motor power disconnection and the defined safe response. |
| SF-27 | Remote Operating-Mode Management | Support remote switching between manual and autonomous operating modes. |
| SF-28 | External Software Integration | Provide software APIs, SDKs, and runtime interfaces for research development and collaboration. |

---

## 4. System Constraints and Critical Quality Characteristics

This section identifies the constraints, quality characteristics, and engineering considerations that influence the development, integration, deployment, and operation of the Mobile Robot Platform for Multi-Agent Robotic System Research.

System constraints establish boundaries arising from project resources, fabrication capabilities, budget limitations, and operational risk considerations. Critical Quality Characteristics identify system properties essential to achieving the intended research objectives. Critical System Considerations identify engineering areas requiring particular attention throughout system development and verification.

### 4.1 System Constraints

System constraints define limitations and conditions that shall be considered when selecting the system architecture, designing hardware and software components, and planning fabrication, integration, and operation.

The following constraints are identified based on the available project resources and development context.

| ID | Constraint | Description | Source |
| ----- | ----- | ----- | ----- |
| SC-01 | Organizational Governance | System design, development, and operational maintenance shall adhere to the administrative oversight and reporting frameworks of BRAIN Robotics Laboratory, IST, VISTEC. | Organizational context |
| SC-02 | Development Facility and Equipment Availability | System development, prototyping, and maintenance shall account for the available laboratory facilities and equipment, including bench power supplies, workbenches, computing infrastructure, FDM/SLA 3D printers, laser cutters, soldering stations, crimping tools, and associated assembly equipment. | Laboratory resources |
| SC-03 | Mechanical Fabrication Capabilities | Custom mechanical and structural components shall be designed for manufacturability using the laboratory's available in-house FDM/SLA 3D printers and CNC/laser cutters, including heat-set inserts and conventional fastening methods where appropriate, without requiring specialized external tooling. | Mechanical fabrication resources |
| SC-04 | Electronics Fabrication and Procurement | Custom printed circuit boards (PCBs) shall utilize standard 2-layer or 4-layer specifications compatible with rapid commercial PCB manufacturing services (e.g., JLCPCB), considering the manufacturing capabilities and lead times of the selected provider. | Electronics fabrication resources |
| SC-05 | Electrical Assembly and Integration | Electrical designs shall account for the available laboratory assembly capabilities, including soldering, wire termination, crimping, and electrical interconnection. | Electronics assembly resources |
| SC-06 | Total System Development Budget | The total development and procurement cost of the initial operational system, comprising at least 10 robotic platforms and all infrastructure and supporting equipment required for operation (such as charging stations, localization modules, and communication equipment), shall not exceed 100,000 THB. | Project budget |
| SC-07 | Operational Safety and Risk Assessment | Platform testing, integration, and multi-robot operations shall strictly comply with indoor laboratory safety guidelines (battery handling, RF spectrum usage, and personnel separation) and address electrical, thermal, mechanical, and lithium battery-related hazards identified through project risk assessments. | Laboratory safety & project risk assessment |

These constraints shall be considered during system architecture selection, component selection, mechanical and electrical design, fabrication, integration, and experimental planning.

The constraints describe the current development context and available resources. They do not prohibit the use of external manufacturing, procurement, or specialized services where necessary and appropriate.

### 4.2 Critical Quality Characteristics

Critical Quality Characteristics (QCs) identify system properties that significantly influence the suitability of the platform for multi-agent robotic research.

These characteristics shall guide architecture decisions, requirement development, and system verification. Their achievement shall be evaluated through the associated system requirements and Critical Performance Parameters.

| ID | Critical Quality Characteristic | Description |
| ----- | ----- | ----- |
| QC-01 | Operational Safety | The system shall minimize risks to personnel, equipment, and the operating environment during development, maintenance, and experimental operation. |
| QC-02 | Reliability | The system shall perform its intended functions consistently under specified operating conditions, including individual and multi-robot operation. |
| QC-03 | Availability | The system shall support sustained experimental activities and minimize interruptions through effective maintenance, fault recovery, and replacement of depleted or faulty components. |
| QC-04 | Communication Robustness | The system shall support reliable information exchange among robots and between robots and external monitoring interfaces, including appropriate responses to communication interruptions. |
| QC-05 | Energy Reliability | The system shall provide sufficient energy availability and monitoring to support intended experiments, including battery replacement and coordination of charging resources. |
| QC-06 | Data Integrity | The system shall preserve the accuracy, identity, temporal consistency, and accessibility of acquired operational and research data. |
| QC-07 | Maintainability | The system shall allow inspection, troubleshooting, repair, and replacement of components with reasonable effort and without unnecessary modification of the robotic platform. |
| QC-08 | Modularity and Extensibility | The system shall support the integration and replacement of hardware and software capabilities through defined interfaces without requiring substantial redesign of the underlying platform. |
| QC-09 | Operational Performance | The system shall provide sufficient mobility, navigation, motion control, communication, and coordination performance to support the intended research activities. |
| QC-10 | Reproducibility | The system shall support repeatable experiments through identifiable hardware configurations, software releases, operational parameters, and research data. |
| QC-11 | Usability | The system shall support effective configuration, operation, monitoring, and maintenance by laboratory personnel and external collaborators. |

The quality characteristics are not independent. For example, modularity and maintainability contribute to availability, while communication robustness and data integrity influence the reliability of multi-agent experiments.

The characteristics shall therefore be considered collectively when evaluating system architecture and technical trade-offs.

### 4.3 Critical System Considerations

Critical System Considerations identify engineering areas that require particular attention because they have a significant influence on system capability, integration complexity, operational safety, or research suitability.

They provide engineering focus areas for system development and do not independently establish additional system requirements.

| ID | Critical System Consideration | Description |
| ----- | ----- | ----- |
| CR-01 | Robot Motion and Actuation | Mobility mechanisms, motor selection, motion control, feedback sensing, and physical interaction capabilities. |
| CR-02 | Battery and Power System | Battery selection, power distribution, energy consumption, electrical protection, thermal management, battery monitoring, and safe battery replacement. Particular attention shall be given to lithium battery hazards during charging, discharging, storage, handling, and maintenance. |
| CR-03 | Robot Communication | Robot-to-robot communication, operator communication, telemetry exchange, network capacity, and communication failure handling. |
| CR-04 | Navigation and Localization | Position and orientation estimation, reference frames, navigation approaches, path planning, and localization performance. |
| CR-05 | Cooperative Robot Operation | Multi-agent coordination, task allocation, cooperative mission execution, collision avoidance, and physically coupled robot operation. |
| CR-06 | Research Data Acquisition | Acquisition of electrical, motor, motion-related, and operational-state measurements, including data synchronization, recording, and storage. |
| CR-07 | System Configuration and Integration | Hardware and software modularity, standardized interfaces, sensor and actuator integration, end-effector integration, and platform reconfiguration. |
| CR-08 | Safety and Emergency Response | Risk identification, emergency stopping, electrical and thermal protection, physical guarding, safe operating procedures, and recovery from abnormal conditions. |
| CR-09 | Software and Configuration Reproducibility | Software version management, configuration identification, build procedures, experiment configuration records, and repeatability of experimental setups. |
| CR-10 | Fleet Resource Management | Robot availability, fleet utilization, task assignment, energy availability, charging resources, battery replacement, and maintenance status. |

The critical system considerations shall be addressed throughout system design, implementation, integration, and verification. Identified hazards and engineering risks shall be evaluated through the project risk assessment process and reflected in the applicable system requirements and verification activities.

---

## 5. System Requirements

### 5.1 Objective

This section defines the system requirements derived from stakeholder requirements, system functions, system constraints, and critical quality characteristics.

The requirements specify the functional capabilities, performance characteristics, data handling, user interaction, interfaces, safety, maintainability, and transition considerations of the proposed system.

Each system requirement shall be uniquely identified, unambiguous, verifiable, traceable to its source, and associated with appropriate requirement attributes.

### 5.2 System Requirement Categories

System requirements are classified into the following categories according to their primary purpose and the characteristics they specify.

| Category ID | Category | Description |
| ----- | ----- | ----- |
| SRC-01 | Functional Requirements | Capabilities, operations, and behaviours that the system shall provide to support its intended operational and research activities. |
| SRC-02 | Performance Requirements | Quantitative and qualitative performance characteristics, operating limits, and measurable system performance criteria. |
| SRC-03 | Data Requirements | Requirements concerning data acquisition, identification, structure, synchronization, recording, storage, retention, and retrieval. |
| SRC-04 | User Interface Requirements | Requirements concerning user interaction, operational control, configuration, monitoring, and presentation of system information and feedback. |
| SRC-05 | Documentation Requirements | Requirements concerning technical, operational, development, integration, and maintenance documentation. |
| SRC-06 | Interface Requirements | Requirements defining the mechanical, electrical, communication, and software interfaces between system components and external entities. |
| SRC-07 | Physical and Environmental Requirements | Requirements specifying physical characteristics and environmental conditions applicable to the system and its operation. |
| SRC-08 | Safety and Reliability Requirements | Requirements concerning safe system behaviour, hazard mitigation, fault detection, fault handling, and recovery from abnormal conditions. |
| SRC-09 | Maintainability and Extensibility Requirements | Requirements concerning inspection, troubleshooting, repair, component replacement, system modification, and future capability expansion. |
| SRC-10 | Transition Requirements | Requirements concerning the reuse, adaptation, migration, and incorporation of existing hardware, software, data, and other resources into the proposed system. |
| SRC-11 | Software and Configuration Management Requirements | Requirements concerning software release identification, version control, configuration management, and experimental reproducibility. |
| SRC-12 | System Constraint Requirements | Requirements that establish mandatory system-level boundaries or limitations derived from project constraints, including budget and available development resources. |

### 5.3 System Requirements

#### 5.3.1 Functional Requirements

Functional requirements define the capabilities and operations that the system shall provide to support its intended operational and research activities.

| ID | Requirement |
| ----- | ----- |
| SYS-F-001 | The system shall allow an operator to wirelessly control the movement of an individual robot and the operation of compatible attached modules. |
| SYS-F-002 | The system shall support the following operator-to-robot teleoperation configurations: (a) one operator controlling one robot, (b) one operator controlling multiple assigned robots, and (c) multiple operators independently controlling their respective assigned robots. |
| SYS-F-003 | The system shall allow an individual robot to navigate autonomously using configurable navigation approaches. |
| SYS-F-004 | The system shall determine and provide the estimated position and orientation of each robot relative to a defined reference frame. |
| SYS-F-005 | The system shall generate navigation paths and handle detected obstacles during autonomous navigation, including modifying or replanning paths when necessary. |
| SYS-F-006 | The system shall control robot motion to execute commanded movements and follow specified trajectories using available motion feedback. |
| SYS-F-007 | The system shall enable information exchange between robotic platforms through robot-to-robot communication. |
| SYS-F-008 | The system shall coordinate the actions of multiple robots to execute assigned multi-agent tasks. |
| SYS-F-009 | The system shall allocate and reassign tasks among available robots according to mission requirements and robot availability. |
| SYS-F-010 | The system shall support multi-agent missions, including region sweeping, cooperative object transportation, cooperative robot mobility, and multi-agent navigation and localization. |
| SYS-F-011 | The system shall monitor individual robotic platforms and the overall fleet during operation. |
| SYS-F-012 | The system shall manage fleet energy resources, including monitoring robot energy status and coordinating the use of charging and battery replacement resources. |
| SYS-F-013 | The system shall allow available robots to be assigned and reassigned to fleet deployments. |
| SYS-F-014 | The system shall allow individual robotic platforms to be configured for their intended operational and research applications. |
| SYS-F-015 | The system shall support the integration of compatible hardware and software modules. |
| SYS-F-016 | The system shall support reconfiguration and upgrading of hardware and software capabilities. |
| SYS-F-017 | The system shall acquire operational measurements and system-state data during experiments. |
| SYS-F-018 | The system shall support recording, storing, and retrieving acquired research and operational data. |
| SYS-F-019 | The system shall provide operational status information for individual robots and the overall fleet. |
| SYS-F-020 | The system shall detect, identify, and diagnose faults affecting robotic platforms or fleet operation, and support the corresponding recovery procedures. |
| SYS-F-021 | The system shall support maintenance activities, including component replacement, software updates, and returning robotic platforms to operational service. |
| SYS-F-022 | The system shall provide battery status information, including voltage, current, and temperature measurements. |
| SYS-F-023 | The system shall provide IMU measurements for research applications. |
| SYS-F-024 | The system shall support the integration and operation of task-specific end-effectors. |
| SYS-F-025 | The system shall support cooperative operation of physically coupled robotic platforms. |
| SYS-F-026 | The system shall provide total current consumption measurements across all drive motors. |
| SYS-F-027 | The system shall perform automated self-diagnostics upon power-up to assess the operational readiness of each robot. |
| SYS-F-028 | The system shall allow remote switching between manual teleoperation and autonomous control modes. |
| SYS-F-029 | Each robot shall broadcast heartbeat messages and operational-state telemetry to the designated monitoring system. |
| SYS-F-030 | The system shall monitor battery state of charge and provide low-energy warnings when defined thresholds are reached. |
| SYS-F-031 | The system shall provide runtime execution and diagnostic interfaces for testing custom control algorithms on physical robotic platforms. |
| SYS-F-032 | The system shall provide software APIs and SDKs to support external software integration and collaborative development. |
| SYS-F-033 | The system shall track robot utilization, including active run time, idle time, and maintenance-state history. |
| SYS-F-034 | The system shall support emergency stopping through hardware emergency-stop buttons and software trip signals. |

#### 5.3.2 Performance Requirements

Performance requirements specify measurable characteristics, operating limits, and performance criteria of the system.

Where numerical values or acceptance criteria have not yet been established, the requirement shall be retained as a working requirement. The missing criteria shall be defined before the requirement is baselined.

| ID | Requirement | Rationale |
| ----- | ----- | ----- |
| SYS-P-001 | The physical dimensions of each robotic platform shall not exceed the maximum deployment-space envelope established for the designated operating environment. | Ensures deployment compatibility. |
| SYS-P-002 | The physical dimensions of each robotic platform and its associated storage configuration shall not exceed the available storage-space envelope. | Ensures storage compatibility. |
| SYS-P-003 | Each robot shall operate continuously for at least 30 minutes on a fully charged battery pack under defined representative operating conditions. | Establishes minimum operational endurance. |
| SYS-P-004 | The robotic platform shall support holonomic movement, allowing independent control of its planar translational and rotational motion. | Enables flexible movement. |
| SYS-P-005 | The robotic platform shall support omnidirectional translation without requiring a change in robot heading. | Supports lateral and diagonal movement. |
| SYS-P-006 | The robot shall achieve a waypoint positioning error not exceeding 10 cm under defined operating conditions. | Establishes positioning performance. |
| SYS-P-007 | The robot shall maintain trajectory tracking error within a defined tolerance during autonomous motion. | Supports repeatable motion. |
| SYS-P-008 | The robotic platform shall achieve a maximum linear velocity of at least 0.5 m/s under specified operating conditions. | Establishes mobility performance. |
| SYS-P-009 | The robot motion-control system shall enforce defined limits on acceleration, deceleration, and angular velocity. | Supports predictable movement. |
| SYS-P-010 | The robot shall detect obstacles within the defined detection conditions and execute appropriate avoidance actions during operation. | Reduces collision risk. |
| SYS-P-011 | The system shall support collision avoidance between simultaneously operating robots. | Supports safe multi-agent operation. |
| SYS-P-012 | The robot shall adapt its velocity or trajectory in response to detected obstacles and approaching robots within a defined response time. | Supports dynamic obstacle avoidance. |
| SYS-P-013 | The system shall support reciprocal collision avoidance in which participating robots account for the anticipated movements of other robots when determining collision-free actions. | Supports cooperative collision avoidance. |
| SYS-P-014 | The robot shall maintain collision-free movement during holonomic translation and rotation under defined operating conditions. | Supports safe omnidirectional motion. |
| SYS-P-015 | The platform shall accommodate additional compatible hardware and software capabilities without requiring substantial redesign of the existing system architecture. | Supports extensibility. |
| SYS-P-016 | The system shall preserve the integrity of acquired research data during acquisition, transmission, recording, and retrieval. | Supports data integrity. |
| SYS-P-017 | The system shall detect or identify communication interruptions and execute the specified response appropriate to the affected operation. | Supports communication robustness. |
| SYS-P-018 | The system shall detect and report abnormal operating conditions that may affect safe or reliable operation. | Supports fault management. |
| SYS-P-019 | The robotic platform shall provide standardized mounting interfaces that allow compatible hardware modules to be installed without modifying the main chassis. | Supports hardware modularity. |
| SYS-P-020 | The system shall acquire total motor-bus current measurements across all drive motors at a sampling rate sufficient to capture the defined drivetrain operating behaviour. | Supports drivetrain load analysis. |
| SYS-P-021 | The system shall acquire battery and motor electrical measurements with defined temporal resolution and measurement accuracy. | Supports energy and actuator analysis. |
| SYS-P-022 | The system shall support simultaneous network connection, monitoring, and coordination of at least 10 active robotic platforms. | Establishes initial fleet capacity. |
| SYS-P-023 | The system shall support wireless communication and telemetry exchange among robots and between robots and the operator monitoring system throughout the designated laboratory deployment area. | Supports operational communication coverage. |
| SYS-P-024 | The system shall support a minimum telemetry sampling frequency of 10 Hz per robot under defined operating conditions. | Establishes telemetry acquisition performance. |
| SYS-P-025 | The system shall achieve a packet delivery rate of 100% under the defined communication test conditions. | Supports communication reliability. |
| SYS-P-026 | The system shall complete integration of a compatible sensor payload through standardized expansion interfaces within 4 hours using the defined integration procedure. | Establishes integration effort. |
| SYS-P-027 | The system shall allow replacement of a defined replaceable hardware module using standard hand tools within 15 minutes under the defined maintenance procedure. | Establishes maintainability performance. |
| SYS-P-028 | The system shall support manual replacement of a depleted battery module with a compatible charged replacement within 120 seconds under the defined replacement procedure. | Reduces experiment interruption. |
| SYS-P-029 | The system shall generate visual or auditory alerts within 500 milliseconds of detecting a critical fault or a defined low-battery threshold. | Supports timely operator awareness. |
| SYS-P-030 | The system shall disconnect motor power within 100 milliseconds of activation of a valid hardware emergency-stop button or software trip signal. | Establishes emergency motor-disconnection performance. |

**Performance requirement notes:**

1. SYS-P-001 and SYS-P-002 require the deployment and storage envelopes to be established before baselining.
2. SYS-P-004 specifies the general holonomic movement capability, whereas SYS-P-005 specifies the ability to translate in arbitrary planar directions without changing robot heading.
3. SYS-P-007 requires a defined trajectory tracking tolerance and test conditions before baselining.
4. SYS-P-009 requires numerical motion-control limits to be established during system design.
5. SYS-P-010 to SYS-P-014 address different aspects of obstacle and collision avoidance: static obstacles, inter-robot collision avoidance, dynamic response, reciprocal coordination, and combined holonomic movement.
6. SYS-P-020 and SYS-P-021 require sampling rates, temporal resolution, and measurement accuracy to be defined before baselining.
7. SYS-P-023 shall be verified throughout the designated laboratory deployment area. The coverage geometry and interpretation of the 30 m dimension shall be defined in the verification plan.
8. SYS-P-024 specifies telemetry sampling frequency. Telemetry transmission frequency and monitoring update frequency shall be separately defined if required.
9. SYS-P-025 shall be verified against the 100% packet delivery target. The packet definition, measurement interval, traffic load, test duration, and operating conditions shall be established before baselining.
10. SYS-P-028 shall be measured from the beginning of the defined battery replacement procedure until replacement is completed and the robot is ready for the specified return-to-service procedure.
11. SYS-P-030 concerns motor power disconnection, not necessarily complete mechanical stopping within 100 milliseconds. Stopping distance and residual mechanical motion require separate verification.
12. SYS-P-026 and SYS-P-027 apply to compatible modules and established procedures, not arbitrary new hardware designs.

#### 5.3.3 Data Requirements

Data requirements specify the acquisition, identification, structure, synchronization, recording, storage, retention, and retrieval of operational and research data.

| ID | Requirement | Rationale |
| ----- | ----- | ----- |
| SYS-D-001 | The system shall acquire operational and research data, including electrical measurements, motor measurements, motion-related measurements, and robot operational-state information. | Defines the categories of data required for research and system evaluation. |
| SYS-D-002 | Each acquired measurement and recorded operational-state data item shall be associated with the identity of the robot from which it originated. | Enables identification and differentiation of data from individual robots. |
| SYS-D-003 | The system shall use defined data structures for acquired operational and research measurements and recorded system-state information. | Supports consistent data interpretation and processing. |
| SYS-D-004 | Each acquired measurement shall include an associated timestamp, and the system shall support temporal synchronization of data collected from multiple robots. | Enables temporal analysis and correlation of multi-robot data. |
| SYS-D-005 | The system shall support recording, storage, and retrieval of acquired operational and research data. | Supports subsequent analysis and access to experimental data. |
| SYS-D-006 | The system shall provide documented, machine-readable data formats for acquired research measurements and operational telemetry. | Supports integration with research software and offline analysis tools. |
| SYS-D-007 | The system shall retain and archive research data according to defined data-management and retention requirements. | Preserves experimental records for future reference and analysis. |
| SYS-D-008 | Each recorded experiment shall be associated with an identifiable experiment identifier, the relevant robot configuration, and applicable operating parameters. | Supports experimental traceability and reproducibility. |
| SYS-D-009 | The system shall acquire and record battery voltage, current, and temperature measurements during robot operation. | Supports battery performance and energy-consumption analysis. |
| SYS-D-010 | Each recorded battery measurement shall be associated with the corresponding robot identity and timestamp. | Enables temporal analysis and comparison of battery measurements across robots. |
| SYS-D-011 | The system shall provide access to recorded battery measurements for subsequent analysis of energy consumption and operational endurance. | Supports battery performance evaluation. |
| SYS-D-012 | The system shall acquire and make IMU measurements and derived orientation information available to research applications. | Supports motion analysis and navigation research. |
| SYS-D-013 | The system shall acquire and record total current consumption measurements across all drive motors. | Supports drivetrain loading and power-consumption analysis. |
| SYS-D-014 | Each recorded total motor-bus current measurement shall be associated with the corresponding robot identity and timestamp. | Enables robot-level drivetrain and temporal analysis. |
| SYS-D-015 | The system shall provide access to recorded total motor-bus current measurements for subsequent analysis. | Supports drivetrain performance and energy evaluation. |
| SYS-D-016 | The system shall acquire and provide wheel encoder counts for each instrumented wheel. | Supports odometry, motion estimation, and motion analysis. |
| SYS-D-017 | The system shall acquire and provide electrical bus voltage measurements. | Supports electrical system performance analysis. |
| SYS-D-018 | The system shall record onboard operational telemetry in non-volatile storage using documented, machine-readable log formats. | Preserves operational data independently of external network connectivity. |
| SYS-D-019 | The system shall record robot heartbeat messages and operational-state information, each associated with the corresponding robot identity and timestamp. | Supports historical fleet monitoring and operational analysis. |
| SYS-D-020 | The system shall record robot utilization information, including active run time, idle time, and maintenance-state history. | Supports fleet utilization and resource allocation analysis. |
| SYS-D-021 | The system shall record identifiable software release and configuration version information and associate it with the corresponding experimental records. | Supports software and configuration traceability for experimental reproducibility. |
| SYS-D-022 | The system shall provide access to recorded operational measurements and system-state information for research applications and offline analysis. | Supports research experimentation and subsequent behavioural analysis. |
| SYS-D-023 | The system shall maintain power to onboard volatile storage throughout the defined battery replacement procedure to prevent loss of data retained in volatile storage. | Satisfies the requirement to preserve volatile operational data during battery replacement. |

#### 5.3.4 User Interface Requirements

User interface requirements specify the interaction and information presentation capabilities provided to users.

| ID | Requirement | Rationale |
| ----- | ----- | ----- |
| SYS-UI-001 | The system shall provide a user interface for manual control of individual robots. | Enables individual robot operation. |
| SYS-UI-002 | The system shall provide an interface for configuring operational parameters of individual robotic platforms. | Supports robot-level configuration. |
| SYS-UI-003 | The system shall provide individual robot operational status information to the operator. | Supports robot monitoring. |
| SYS-UI-004 | The system shall provide fleet-level operational information, including robot availability and mission status. | Supports fleet monitoring. |
| SYS-UI-005 | The system shall provide warnings and fault indications for abnormal operating conditions. | Supports operator response. |
| SYS-UI-006 | The system shall provide access to recorded research and operational data. | Supports research analysis. |
| SYS-UI-007 | The system shall provide an operator-accessible remote emergency-stop interface. | Supports emergency response. |
| SYS-UI-008 | Each robot shall provide multi-colour LED status indicators. | Provides local status indication. |
| SYS-UI-009 | The system shall provide documented mapping between LED indications and corresponding robot operational states. | Supports consistent interpretation. |
| SYS-UI-010 | The system shall provide battery, drivetrain status, and total motor-bus current information. | Supports operational monitoring. |
| SYS-UI-011 | The system shall provide a graphical user interface for configuring fleet deployments and their associated operational parameters. | Supports fleet-level configuration. |
| SYS-UI-012 | The system GUI shall display individual robot position, battery level, communication link quality, and current mission state. | Supports operational awareness. |
| SYS-UI-013 | The system shall provide visual or auditory notifications for critical faults and low-battery conditions. | Supports timely operator awareness. |
| SYS-UI-014 | The system shall provide an interface for monitoring fleet utilization, including active run time, idle time, and maintenance history. | Supports resource management. |
| SYS-UI-015 | The system shall provide an interface for initiating remote switching between manual and autonomous control modes. | Supports remote operational control. |

#### 5.3.5 Documentation Requirements

Documentation requirements define the information that shall be maintained to support system operation, development, integration, maintenance, and evolution.

| ID | Requirement | Rationale |
| ----- | ----- | ----- |
| SYS-DOC-001 | The system shall provide documented operating modes and procedures for system operation and maintenance. | Supports consistent operation. |
| SYS-DOC-002 | The system shall provide documentation describing its hardware and software architecture and interfaces. | Supports system understanding. |
| SYS-DOC-003 | The system shall provide an up-to-date bill of materials, including component specifications and supplier details. | Supports procurement and reproduction. |
| SYS-DOC-004 | The system shall provide access to its source code and associated software documentation. | Supports maintenance and reuse. |
| SYS-DOC-005 | The system shall maintain documentation of hardware and software configurations and revisions. | Supports configuration management. |
| SYS-DOC-006 | The system shall provide documentation of communication interfaces, APIs, data structures, and data formats. | Supports integration. |
| SYS-DOC-007 | The system shall provide hardware schematics and electrical design documentation. | Supports hardware development and maintenance. |
| SYS-DOC-008 | The system shall provide mechanical assembly guides and hardware installation procedures. | Supports fabrication and maintenance. |
| SYS-DOC-009 | The system shall provide software build instructions and procedures for reproducing software releases. | Supports reproducibility. |
| SYS-DOC-010 | The system shall provide maintenance procedures covering troubleshooting, component replacement, and return to service. | Supports long-term operation. |
| SYS-DOC-011 | The system shall provide documented APIs, SDKs, and software development interfaces for external integration. | Supports collaboration and software development. |

#### 5.3.6 Interface Requirements

Interface requirements define the mechanical, electrical, communication, and software interfaces necessary for system operation and integration.

| ID | Requirement | Rationale |
| ----- | ----- | ----- |
| SYS-IF-001 | The system shall provide a defined communication interface for data exchange between robotic platforms. | Enables inter-robot communication. |
| SYS-IF-002 | The robotic platform shall provide physical and electrical interfaces for connecting compatible sensors and actuators. | Supports hardware integration. |
| SYS-IF-003 | The system shall provide interfaces for connecting external computing and communication infrastructure. | Supports external infrastructure. |
| SYS-IF-004 | The system shall provide interfaces for integration with research software and data-processing tools. | Supports research development. |
| SYS-IF-005 | The robotic platform shall provide a defined electrical interface for compatible power and charging equipment. | Supports energy management. |
| SYS-IF-006 | The system shall provide a defined interface for the remote emergency-stop mechanism. | Supports emergency-stop integration. |
| SYS-IF-007 | The robotic platform shall define the mounting reference and coordinate-frame relationship for its IMU. | Supports consistent measurements. |
| SYS-IF-008 | The robotic platform shall provide standardized mechanical mounting interfaces for additional hardware modules and accessories. | Supports modularity. |
| SYS-IF-009 | The system shall document mechanical mounting locations, dimensions, and fastening specifications. | Supports compatible module design. |
| SYS-IF-010 | The robotic platform shall provide defined mechanical and electrical connection interfaces for compatible task-specific end-effectors. | Supports manipulation integration. |
| SYS-IF-011 | The system shall define the power and control-signal characteristics required for compatible end-effectors. | Ensures electrical and control compatibility. |
| SYS-IF-012 | The robotic platform shall provide a defined mechanical interface for physically coupling with another robotic platform. | Supports cooperative operation. |
| SYS-IF-013 | The system shall define the coupling geometry, attachment mechanism, and release mechanism for compatible robot-to-robot connections. | Supports repeatable coupling. |
| SYS-IF-014 | The system shall provide standardized physical and electrical expansion interfaces for compatible sensor and actuator modules. | Supports sensor and actuator integration. |
| SYS-IF-015 | The software platform shall provide standardized software interfaces for communication between hardware drivers, control algorithms, and application software. | Supports software modularity. |
| SYS-IF-016 | The system shall provide documented communication interfaces and data exchange protocols for external collaborators. | Supports interoperability. |
| SYS-IF-017 | The robotic platform shall provide an accessible physical interface for connecting compatible replacement battery modules. | Supports battery replacement. |
| SYS-IF-018 | The robotic platform shall provide an interface for monitoring battery state of charge and relevant electrical measurements. | Supports energy monitoring. |

#### 5.3.7 Safety and Reliability Requirements

Safety and reliability requirements specify the system behaviour and protective capabilities necessary to reduce operational risks and support recovery from abnormal conditions.

| ID | Requirement | Rationale |
| ----- | ----- | ----- |
| SYS-S-001 | The system shall provide an emergency-stop mechanism capable of independently initiating the defined safe state. | Supports emergency response. |
| SYS-S-002 | A valid emergency-stop command shall override normal operational commands and cause the affected robot or system to enter its defined safe state. | Ensures emergency-stop priority. |
| SYS-S-003 | The system shall provide confirmation to the operator when an emergency-stop command has been accepted and executed. | Provides operator awareness. |
| SYS-S-004 | The system shall prevent unintended restart of motion following an emergency stop until an authorized reset procedure has been completed. | Prevents unexpected movement. |
| SYS-S-005 | The system shall detect loss of communication with the emergency-stop mechanism and execute the defined safe response. | Reduces emergency-stop communication risk. |
| SYS-S-006 | The system shall execute a defined safe response when inter-robot communication is interrupted during cooperative operation. | Reduces coordination risks. |
| SYS-S-007 | The system shall identify and report detected hardware, software, and communication faults that may affect safe or reliable operation. | Supports fault diagnosis. |
| SYS-S-008 | The system shall prevent unintended robot movement during startup, shutdown, and fault-recovery procedures. | Supports safe state transitions. |
| SYS-S-009 | The system shall identify and report battery operating conditions that exceed defined electrical or temperature limits. | Supports battery protection. |
| SYS-S-010 | The system shall identify and report total motor-bus current conditions that exceed defined operating limits. | Supports drivetrain overcurrent protection. |
| SYS-S-011 | The system shall prevent unintended robot motion during battery replacement. | Protects personnel during maintenance. |
| SYS-S-012 | The robotic platform shall incorporate electrical overcurrent protection, thermal protection, and physical safety guards appropriate to the hazards identified for its operating environment. | Reduces electrical, thermal, and mechanical hazards. |
| SYS-S-013 | The robotic platform shall provide hardware emergency-stop buttons and software trip signals capable of initiating motor power disconnection. | Provides emergency-stop initiation paths. |
| SYS-S-014 | The system shall generate operator notifications when critical faults or defined low-battery thresholds are detected. | Supports timely intervention. |
| SYS-S-015 | The system shall perform an operational readiness assessment following power-up and identify detected conditions that prevent mission deployment. | Prevents deployment of an unready robot. |
| SYS-S-016 | The robotic platform shall incorporate mechanical design features that reduce handling risks, including appropriate mass, accessible handling surfaces, guarded hazardous components, and control of exposed sharp edges. | Reduces mechanical handling hazards. |
| SYS-S-017 | The robotic platform shall operate within defined motion and speed limits appropriate to the designated human-shared indoor operating environment. | Reduces collision and injury risks. |
| SYS-S-018 | The robotic platform shall implement the battery-related risk-control measures identified in the approved project risk assessment for charging, discharging, storage, handling, and maintenance. | Addresses lithium battery-related hazards throughout the battery lifecycle. |

#### 5.3.8 Maintainability and Extensibility Requirements

Maintainability and extensibility requirements define the system's ability to support inspection, troubleshooting, repair, replacement, modification, and future capability expansion.

| ID | Requirement | Rationale |
| ----- | ----- | ----- |
| SYS-M-001 | The system shall allow individual hardware modules to be replaced without requiring replacement of the entire robotic platform. | Reduces maintenance effort. |
| SYS-M-002 | The system shall support software updates independently of hardware replacement where applicable. | Supports software maintenance. |
| SYS-M-003 | Hardware connections and mounting interfaces shall be accessible for inspection, maintenance, and replacement. | Reduces maintenance complexity. |
| SYS-M-004 | The system shall support integration of new sensors, actuators, and hardware modules through defined interfaces. | Supports hardware expansion. |
| SYS-M-005 | The software platform shall support integration and expansion of software capabilities without requiring substantial modification of unrelated software components. | Supports software modularity. |
| SYS-M-006 | The system shall support replacement of an individual robot's battery module with a compatible charged battery module while maintaining the required mechanical and electrical compatibility. | Enables battery replacement. |
| SYS-M-007 | The robotic platform shall support replacement or upgrading of motors and actuators while maintaining defined mechanical and electrical interfaces. | Supports actuator maintenance. |
| SYS-M-008 | The system shall support interchangeable end-effectors through defined mechanical, electrical, and control interfaces. | Supports different research applications. |
| SYS-M-009 | The system shall support physical coupling and separation of compatible robotic platforms. | Supports cooperative robot experiments. |
| SYS-M-010 | The system shall support returning a robot to operational service following replacement of its depleted battery module without requiring modification of the robot's hardware or software configuration. | Minimizes interruption. |
| SYS-M-011 | The system shall support replacement of compatible hardware modules using standard hand tools without requiring structural modification of the main chassis. | Supports modular hardware replacement. |
| SYS-M-012 | The system shall support integration of compatible sensor payloads through standardized expansion interfaces without requiring redesign of the main robotic platform. | Supports rapid sensor integration. |

**Battery replacement clarification:**

SYS-M-006, SYS-M-010, and SYS-P-028 establish the battery replacement capability, compatibility, and replacement time. They do not independently require the robot to remain fully operational during battery replacement. SYS-S-011 addresses prevention of unintended movement, while SYS-D-023 separately requires preservation of volatile storage data during the replacement procedure.

#### 5.3.9 Transition Requirements

Transition requirements define the conditions for incorporating existing resources and migrating to the proposed platform.

| ID | Requirement | Rationale |
| ----- | ----- | ----- |
| SYS-TR-001 | The system shall support reuse of existing hardware components that satisfy defined compatibility requirements. | Reduces unnecessary replacement. |
| SYS-TR-002 | The system shall support reuse or adaptation of existing software components where compatible with the proposed architecture. | Preserves software investments. |
| SYS-TR-003 | The system shall maintain access to relevant technical documentation, bills of materials, source code, and software resources. | Supports ownership and maintenance. |
| SYS-TR-004 | The system shall support migration or integration of existing research data into the defined data-management structure where applicable. | Preserves experimental records. |
| SYS-TR-005 | The system shall support gradual adoption of the proposed platform without requiring all existing robotic resources to be replaced simultaneously. | Enables incremental transition. |

#### 5.3.10 Physical and Environmental Requirements

Physical and environmental requirements specify the physical characteristics of individual robotic platforms and the environmental conditions in which the system is intended to operate.

These requirements establish the operating surface characteristics, ground inclination limits, and positioning infrastructure necessary to ensure compatibility with the designated laboratory operating environment.

| ID | Requirement | Rationale |
| ----- | ----- | ----- |
| SYS-ENV-001 | The system shall support robotic operation on flat, rigid, and continuous ground surfaces suitable for wheeled robotic platforms. | Establishes the required ground surface characteristics for reliable robot mobility. |
| SYS-ENV-002 | The system shall support robotic operation on ground surfaces with an inclination of up to 15° from the horizontal plane, in addition to the baseline surface conditions specified in SYS-ENV-001. | Establishes the maximum operating ground inclination. |
| SYS-ENV-003 | The system shall support receiving external position-reference data from compatible positioning infrastructure for use in robotic localization. | Enables integration of external positioning systems to support localization and navigation experiments. |

**Requirement interpretation and measurement considerations:**

1. **Operating surface:** The operating surface shall be evaluated for flatness, rigidity, continuity, and suitability for the intended wheel-ground interaction. Quantitative surface tolerances shall be established in the verification plan.
2. **Ground inclination:** The inclination shall be measured relative to the horizontal plane. The verification conditions shall define the direction of inclination and the applicable mobility requirements.
3. **Positioning infrastructure:** External positioning infrastructure may include motion-capture systems or other compatible positioning systems. The supported interface and positioning accuracy requirements shall be defined in the applicable interface and performance requirements.

Where environmental characteristics or infrastructure have not yet been fully established, the corresponding requirements shall be retained as working requirements until their operating conditions and acceptance criteria are defined.

#### 5.3.11 Software and Configuration Management Requirements

Software and configuration management requirements define the capabilities necessary to maintain identifiable software releases, hardware configurations, and experimental configurations.

| ID | Requirement | Rationale |
| ----- | ----- | ----- |
| SYS-CM-001 | The system shall support version-tagged software releases. | Supports software identification and reproducibility. |
| SYS-CM-002 | The system shall support version-controlled configuration files associated with identifiable software releases. | Supports repeatable experimental configurations. |
| SYS-CM-003 | The system shall maintain software source code and software build instructions in a centralized repository accessible under laboratory permissions. | Supports development continuity. |
| SYS-CM-004 | The system shall maintain identifiable hardware and software configuration information for each supported robotic platform. | Supports configuration traceability. |
| SYS-CM-005 | The system shall associate experimental records with the relevant software release and configuration version. | Supports experiment reproducibility. |
| SYS-CM-006 | The system shall provide mechanisms for identifying the software and configuration versions currently deployed on each robot. | Supports fleet configuration monitoring. |

#### 5.3.12 System Constraint Requirements

System constraint requirements establish mandatory system-level boundaries derived from project constraints.

| ID | Requirement | Rationale |
| ----- | ----- | ----- |
| SYS-C-001 | The total development and procurement cost of the initial operational system, including at least 10 robotic platforms and all required shared infrastructure and supporting equipment, shall not exceed 100,000 THB. | Ensures delivery of the complete operational system within the allocated project budget. |

### 5.4 Requirement Attributes and Management

This section defines the identification, attributes, prioritization, verification, status management, and change control applicable to system requirements.

Each system requirement shall be uniquely identified and maintained with sufficient attributes to support requirements analysis, allocation, implementation, verification, and change management throughout the system life cycle.

#### 5.4.1 Requirement Identification

Each system requirement shall have a unique identifier consisting of a category prefix and a sequential number.

The following prefixes shall be used:

| Prefix | Requirement Category |
| ----- | ----- |
| SYS-F | Functional Requirements |
| SYS-P | Performance Requirements |
| SYS-D | Data Requirements |
| SYS-UI | User Interface Requirements |
| SYS-DOC | Documentation Requirements |
| SYS-IF | Interface Requirements |
| SYS-S | Safety and Reliability Requirements |
| SYS-M | Maintainability and Extensibility Requirements |
| SYS-TR | Transition Requirements |
| SYS-CM | Software and Configuration Management Requirements |
| SYS-C | System Constraint Requirements |
| SYS-ENV | Physical and Environmental Requirements |

The identifier shall remain unchanged throughout the requirement life cycle. Modifications to a requirement shall retain its existing identifier unless the modification changes its fundamental intent or requires the requirement to be divided into separate requirements.

Withdrawn or superseded identifiers shall not be reassigned to new requirements.

#### 5.4.2 Requirement Attributes

Each system requirement shall be maintained with the attributes defined below.

| Attribute | Description |
| ----- | ----- |
| Requirement ID | Unique identifier assigned according to the requirement identification convention. |
| Requirement Statement | Complete and unambiguous statement defining what the system shall provide or satisfy. |
| Requirement Category | Classification of the requirement according to its assigned requirement prefix. |
| Rationale | Explanation of the need for the requirement and its intended contribution to system objectives or operational capabilities. |
| Source / Traceability | References to originating stakeholder requirements, system functions, system constraints, critical quality characteristics, or documented engineering considerations. |
| Priority | Relative implementation priority assigned according to operational importance, stakeholder needs, and project constraints. |
| System Element Allocation | Identification of the system element or elements responsible for satisfying the requirement. |
| Verification Method | Method or combination of methods selected to demonstrate that the requirement has been satisfied. |
| Acceptance Criteria | Conditions and measurable criteria that shall be satisfied for the requirement to be considered compliant. |
| Verification Case | Reference to the verification case or procedure used to evaluate compliance with the requirement. |
| Verification Evidence | Records, measurements, inspection results, analysis results, or other evidence supporting the verification outcome. |
| Requirement Status | Current review and approval state of the requirement. |
| Implementation Status | Current state of implementation of the requirement in the system. |
| Verification Status | Current state and outcome of the verification activities. |
| Risk Classification | Assessment of the risk associated with failure to satisfy the requirement, considering potential consequences and likelihood. |
| Baseline Reference | Identification of the approved requirements baseline and revision in which the requirement is included. |

The attributes shall be maintained in the system requirements traceability records or an associated requirements management tool.

Where an attribute has not yet been determined, it shall be recorded as pending rather than assigned an assumed value. Attributes that are not applicable to a particular requirement shall be identified accordingly.

#### 5.4.3 Requirement Priority

Each system requirement shall be assigned a priority to support implementation planning and resource allocation.

| Priority | Definition |
| ----- | ----- |
| P1 — Essential | Required for the initial operational system or necessary to satisfy a critical operational, safety, or research need. |
| P2 — Important | Important for system capability, usability, maintainability, or performance, but may be implemented after essential capabilities. |
| P3 — Desirable | Provides additional value or supports future system development but is not necessary for the initial operational system. |

Priority shall be assigned based on stakeholder importance, operational necessity, contribution to research objectives, technical dependencies, and project constraints.

Priority represents implementation importance and shall not be interpreted as an indication of requirement risk, implementation status, or verification status.

#### 5.4.4 Verification Method

Each system requirement shall be associated with one or more appropriate verification methods.

| Method | Description |
| ----- | ----- |
| Test | Execute the system or an applicable system element under defined conditions and measure the resulting behaviour or performance. |
| Analysis | Use engineering analysis, calculations, models, simulations, or other analytical evidence to demonstrate compliance. |
| Inspection | Examine the system, its components, documentation, or physical characteristics against specified criteria. |
| Demonstration | Operate or present the system to show that the required capability or behaviour is available. |

The selected verification method shall be appropriate to the nature of the requirement and its acceptance criteria.

Each requirement shall be associated with defined acceptance criteria and a verification case or procedure specifying the applicable verification conditions and required evidence.

A requirement may use multiple verification methods when necessary to demonstrate complete compliance.

#### 5.4.5 Requirement Status

Requirement status shall be maintained using separate classifications for requirement approval, implementation, and verification.

**A. Requirement Approval Status**

| Status | Definition |
| ----- | ----- |
| Proposed | Identified and documented but not yet formally reviewed. |
| Reviewed | Undergone technical review for clarity, consistency, feasibility, traceability, and verifiability. |
| Approved | Accepted by the authorized stakeholders or designated approval authority. |
| Baselined | Included in an approved and controlled requirements baseline. |
| Withdrawn | Formally removed from the active requirements set through the change-management process. |
| Superseded | Replaced by another requirement or set of requirements while retaining its historical record. |

**B. Implementation Status**

| Status | Definition |
| ----- | ----- |
| Not Started | Implementation has not commenced. |
| In Progress | Implementation activities are underway. |
| Implemented | The required capability or characteristic has been realized in the system. |
| Deferred | Implementation has been postponed to a later development stage. |

**C. Verification Status**

| Status | Definition |
| ----- | ----- |
| Not Verified | No verification activity has been completed. |
| In Verification | Verification activities are underway. |
| Verified | Compliance has been demonstrated against the defined acceptance criteria, with supporting evidence recorded. |
| Failed | Verification has demonstrated that the requirement is not satisfied. |
| Blocked | Verification cannot proceed because required conditions, resources, or acceptance criteria are unavailable. |

Approval, implementation, and verification statuses shall be maintained independently. For example, a requirement may be baselined but not yet implemented, or implemented but not yet verified.

A requirement determined to be inapplicable to the system scope shall be formally dispositioned and documented rather than assigned an implementation status of Not Applicable.

#### 5.4.6 Risk Classification

Each system requirement shall be assigned a risk classification based on the risk associated with failing to satisfy that requirement.

The classification shall consider both the likelihood of requirement non-satisfaction and the potential consequences for system safety, operation, performance, and research activities.

| Risk | Definition |
| ----- | ----- |
| High | Failure to satisfy the requirement is reasonably likely or may result in severe consequences, including unacceptable safety outcomes, major mission failure, or significant loss of research capability. |
| Medium | Failure to satisfy the requirement may occur under foreseeable conditions and may significantly degrade system performance, reliability, maintainability, or usability. |
| Low | Failure to satisfy the requirement is unlikely or would have limited impact on system operation or research activities. |

Risk classification shall consider the operational context, technical complexity, dependencies on other requirements, and relevant project risk assessments.

Safety-related requirements shall be evaluated with particular attention to hazards identified through the project risk assessment.

Requirement risk classification shall not replace the separate project risk assessment or formal hazard analysis.

#### 5.4.7 Requirement Change Management

Changes to system requirements shall be controlled to preserve consistency, traceability, and the integrity of the approved requirements baseline.

Each proposed requirement change shall be documented and evaluated for its effects on:

* Stakeholder requirements and their associated traceability relationships.
* Other system requirements and their dependencies.
* System architecture and allocated system elements.
* Verification methods, acceptance criteria, and verification cases.
* Project scope, implementation effort, schedule, and budget.
* Safety, reliability, and other critical quality characteristics.

Proposed changes shall be reviewed and approved by the designated authority before incorporation into an approved requirements baseline.

Approved changes shall be incorporated into the applicable requirements revision, with affected requirement attributes and traceability records updated accordingly.

The revision history shall identify modified, added, withdrawn, or superseded requirements and summarize the nature and justification of each approved change.

---

### 5.5 Requirements Traceability

#### 5.5.1 Traceability Approach

System requirements shall be traceable to their originating stakeholder requirements, system functions, system constraints, and critical quality characteristics.

Traceability shall also be maintained between system requirements, system elements, and verification cases.

The intended traceability chain is:

Business Objectives and Future Capabilities → Stakeholder Needs → Derived Stakeholder Needs → Stakeholder Requirements → System Functions and System Requirements → System Elements → Verification Cases.

The Stakeholder Needs and Requirements Definition Process Worksheet is the authoritative source for stakeholder needs and stakeholder requirements.

This SyRS uses the stakeholder requirements defined in the Stakeholder Needs and Requirements Definition Process Worksheet, Revision 2.3, as inputs for deriving system requirements.

The relationship between original stakeholder needs, consolidated stakeholder needs, and stakeholder requirements is maintained in the StRS and shall not be duplicated in this specification.

Traceability relationships shall identify the originating requirement or engineering consideration that justifies each system requirement. Where a system requirement is derived from an engineering need, architectural consideration, or necessary implementation capability rather than directly from a stakeholder requirement, the derivation shall be documented.

The current system-level traceability is preliminary because stakeholder review, validation, and formal baseline agreement remain pending.

#### 5.5.2 Stakeholder Requirements to System Requirements

The following matrix provides traceability between stakeholder requirements defined in the Stakeholder Needs and Requirements Definition Process Worksheet, Revision 2.3, and the corresponding system requirements.

A stakeholder requirement may be decomposed into multiple system requirements when different system-level capabilities or characteristics are necessary to satisfy it.

A system requirement may also contribute to the satisfaction of multiple stakeholder requirements.

| Stakeholder Requirement | Related System Requirements |
| ----- | ----- |
| STR-01 | SYS-F-003 to SYS-F-010, SYS-F-025, SYS-P-004 to SYS-P-014 |
| STR-02 | SYS-F-015, SYS-F-016, SYS-P-015, SYS-M-004, SYS-M-005 |
| STR-03 | SYS-DOC-003, SYS-TR-003 |
| STR-04 | SYS-F-014, SYS-TR-001, SYS-TR-002, SYS-TR-004, SYS-TR-005, SYS-M-001 to SYS-M-005, SYS-M-007 |
| STR-05 | SYS-P-019, SYS-IF-008, SYS-IF-009, SYS-M-001, SYS-M-007, SYS-M-011 |
| STR-06 | SYS-C-001 |
| STR-07 | SYS-IF-002, SYS-IF-008, SYS-IF-014, SYS-P-026, SYS-M-004, SYS-M-012 |
| STR-08 | SYS-F-013, SYS-F-014, SYS-UI-002, SYS-UI-011 |
| STR-09 | SYS-F-021, SYS-P-027, SYS-M-001, SYS-M-003, SYS-M-007, SYS-M-011 |
| STR-10 | SYS-S-006 to SYS-S-012, SYS-S-016, SYS-S-017, SYS-S-018, SYS-IF-005 |
| STR-11 | SYS-F-032, SYS-IF-003, SYS-IF-004, SYS-IF-015, SYS-IF-016, SYS-DOC-006, SYS-DOC-011 |
| STR-12 | SYS-F-007, SYS-F-029, SYS-P-017, SYS-P-022, SYS-P-023, SYS-P-024, SYS-P-025, SYS-IF-001, SYS-S-006 |
| STR-13 | SYS-P-028, SYS-D-018, SYS-D-023, SYS-IF-017, SYS-M-006, SYS-M-010, SYS-S-011 |
| STR-14 | SYS-F-004, SYS-F-017, SYS-F-022, SYS-F-023, SYS-F-026, SYS-P-016, SYS-P-020, SYS-P-021, SYS-D-001 to SYS-D-004, SYS-D-009, SYS-D-012 to SYS-D-017, SYS-D-022, SYS-IF-018, SYS-UI-006 |
| STR-15 | SYS-F-018, SYS-P-016, SYS-D-005, SYS-D-006, SYS-D-007, SYS-D-018, SYS-UI-006 |
| STR-16 | SYS-F-011, SYS-F-019, SYS-F-029, SYS-P-018, SYS-D-019, SYS-UI-003, SYS-UI-004 |
| STR-17 | SYS-F-012, SYS-F-022, SYS-F-030, SYS-D-009, SYS-D-010, SYS-D-011, SYS-IF-018, SYS-UI-010 |
| STR-18 | SYS-F-027, SYS-S-008, SYS-S-015 |
| STR-19 | SYS-F-001, SYS-F-028, SYS-UI-001, SYS-UI-015 |
| STR-20 | SYS-F-008, SYS-F-011, SYS-F-013, SYS-P-022 |
| STR-21 | SYS-CM-001, SYS-CM-002, SYS-CM-004, SYS-CM-005, SYS-CM-006, SYS-D-008, SYS-D-021 |
| STR-22 | SYS-IF-008, SYS-IF-014, SYS-IF-015, SYS-M-001, SYS-M-004, SYS-M-005 |
| STR-23 | SYS-F-033, SYS-D-020, SYS-UI-014 |
| STR-24 | SYS-F-031, SYS-IF-003, SYS-IF-004, SYS-IF-015 |
| STR-25 | SYS-P-018, SYS-P-029, SYS-F-020, SYS-F-030, SYS-UI-005, SYS-UI-013, SYS-S-007, SYS-S-014 |
| STR-26 | SYS-CM-003, SYS-DOC-004, SYS-DOC-009, SYS-TR-003 |
| STR-27 | SYS-DOC-001, SYS-DOC-002, SYS-DOC-003, SYS-DOC-005, SYS-DOC-007, SYS-DOC-008, SYS-DOC-010, SYS-TR-003 |
| STR-28 | SYS-UI-003, SYS-UI-004, SYS-UI-012 |
| STR-29 | SYS-F-034, SYS-IF-006, SYS-UI-007, SYS-S-001 to SYS-S-005, SYS-S-013, SYS-P-030 |
| STR-30 | SYS-F-006, SYS-P-006, SYS-P-008 |
| STR-31 | SYS-P-003 |
| STR-32 | SYS-F-001, SYS-F-002, SYS-UI-001 |

##### 5.5.2.1 Derived System Requirements

Per ISO/IEC/IEEE 15288:2023 Clause 6.4.3.3 d) 3) (Note 23), the following system requirements are explicitly documented as engineering-derived requirements arising from operational scenarios, system constraints, physical operating conditions, or architectural considerations rather than direct one-to-one decompositions of a single stakeholder requirement.

| Derived Requirement ID | Derivation Source | Engineering Rationale |
| ----- | ----- | ----- |
| SYS-P-001, SYS-P-002 | SC-02, OC6 | Deployment and storage physical envelopes derived from laboratory workspace and storage constraints. |
| SYS-F-024, SYS-IF-010, SYS-IF-011, SYS-M-008 | SCN-11, OC7 | Task-specific end-effector interfaces and interchangeability derived to support cooperative object transportation and manipulation experiments. |
| SYS-IF-012, SYS-IF-013, SYS-M-009 | SCN-12, SYS-F-025 | Mechanical coupling and release interfaces derived to support physically coupled cooperative robot mobility. |
| SYS-IF-007 | CR-04, SYS-F-023 | Defined IMU mounting reference and coordinate frame derived to ensure consistent multi-robot motion and orientation estimation. |
| SYS-UI-008, SYS-UI-009 | OC8, QC-11 | Local multi-colour LED status indicators and documented state mapping derived to aid rapid laboratory troubleshooting and safe fleet observation. |
| SYS-ENV-001, SYS-ENV-002, SYS-ENV-003 | OC6, OC7, IF-08 | Ground surface characteristics, 15° inclination limit, and external positioning-infrastructure support derived from the intended indoor laboratory operational environment. |

**Traceability notes:**

1. STR-01 is decomposed into autonomous navigation, localization, path planning, motion control, robot communication, multi-agent coordination, task allocation, and cooperative mission execution requirements. SYS-F-025 addresses physically coupled robot operation as a derived capability supporting cooperative mobility; this specific implementation capability is not explicitly stated in STR-01.
2. STR-06 was restored in Revision 2.3 to establish direct stakeholder-level traceability to the 100,000 THB total system development budget constraint (SC-06 and SYS-C-001).
3. STR-07 is decomposed into hardware interface, modularity, and sensor integration requirements. Specific actuator-module integration and compatibility criteria shall be confirmed during interface definition.
4. STR-10 is decomposed into electrical, thermal, mechanical, and operational safety requirements, including human-shared speed limits (SYS-S-017) and battery risk-control measures (SYS-S-018). Detailed protective-device specifications and applicable safety criteria remain to be defined.
5. STR-12 is decomposed into fleet capacity, robot communication, communication coverage, interruption handling, telemetry sampling, packet delivery, and communication interface requirements.
6. STR-13 is decomposed into battery replacement performance, compatibility, safe motion prevention during replacement (SYS-S-011), and preservation of recorded operational information. SYS-D-018 addresses non-volatile operational logging, whereas SYS-D-023 separately addresses preservation of volatile storage data during battery replacement. These capabilities shall be verified separately.
7. STR-14 supports the acquisition of electrical bus, total motor-bus current, encoder, and IMU measurements, including robot identity, timestamps, synchronization, and sampling/accuracy requirements. SYS-F-004 and derived orientation information provide additional capabilities for navigation and motion research.
8. STR-21 is decomposed into software release identification, configuration management, fleet version identification (SYS-CM-006), and experimental configuration traceability.
9. STR-29 distinguishes emergency-stop initiation, confirmation, remote interface, comms-loss failsafe, and motor power disconnection from separate mechanical stopping performance.
10. STR-30 is decomposed into linear velocity, waypoint positioning accuracy, and associated motion-control capabilities.
11. STR-32 is addressed by SYS-F-001, SYS-F-002, and SYS-UI-001 through single- and multiple-operator wireless teleoperation configurations.
12. Engineering-derived system requirements are explicitly accounted for in Section 5.5.2.1 so that 100% of active system requirements (SYS-*) maintain bidirectional traceability.

#### 5.5.3 System Functions to System Requirements

The following matrix establishes traceability between the identified system functions and the system requirements that realize or support them.

| System Function | Related System Requirements |
| ----- | ----- |
| SF-01 Manual Robot Control | SYS-F-001, SYS-UI-001, SYS-ENV-001, SYS-ENV-002 |
| SF-02 Multi-Robot Manual Control | SYS-F-002, SYS-ENV-001, SYS-ENV-002 |
| SF-03 Hardware Capability Evaluation | SYS-F-001, SYS-F-002, SYS-F-024, SYS-F-025 |
| SF-04 Autonomous Navigation | SYS-F-003, SYS-F-005, SYS-F-006, SYS-ENV-003 |
| SF-05 Localization | SYS-F-004, SYS-F-023, SYS-D-012, SYS-ENV-003 |
| SF-06 Path Planning and Obstacle Handling | SYS-F-005, SYS-P-010, SYS-P-012 |
| SF-07 Autonomous Motion Control | SYS-F-006, SYS-P-004 to SYS-P-009, SYS-P-014, SYS-ENV-001, SYS-ENV-002 |
| SF-08 Robot Communication | SYS-F-007, SYS-F-029, SYS-IF-001, SYS-P-017, SYS-P-023 to SYS-P-025 |
| SF-09 Multi-Agent Coordination | SYS-F-008, SYS-P-011 to SYS-P-014 |
| SF-10 Task Allocation and Reassignment | SYS-F-009, SYS-F-013 |
| SF-11 Cooperative Mission Execution | SYS-F-010, SYS-F-024, SYS-F-025 |
| SF-12 Fleet Monitoring | SYS-F-011, SYS-F-019, SYS-F-029, SYS-F-030, SYS-UI-003 to SYS-UI-005, SYS-UI-010 to SYS-UI-014 |
| SF-13 Fleet Energy Management | SYS-F-012, SYS-F-022, SYS-F-030, SYS-D-009 to SYS-D-011, SYS-M-006, SYS-P-028 |
| SF-14 Fleet Deployment | SYS-F-013, SYS-F-014, SYS-P-022 |
| SF-15 Platform Configuration | SYS-F-014, SYS-UI-002, SYS-UI-011 |
| SF-16 Hardware and Software Integration | SYS-F-015, SYS-F-024, SYS-F-025, SYS-IF-002 to SYS-IF-004, SYS-IF-008 to SYS-IF-016 |
| SF-17 System Reconfiguration | SYS-F-016, SYS-P-015, SYS-P-019, SYS-M-001 to SYS-M-005 |
| SF-18 Research Data Acquisition | SYS-F-017, SYS-F-022, SYS-F-023, SYS-F-026, SYS-D-001 to SYS-D-004, SYS-D-009, SYS-D-012 to SYS-D-017 |
| SF-19 Research Data Management | SYS-F-018, SYS-D-002 to SYS-D-008, SYS-D-018 to SYS-D-023 |
| SF-20 System Monitoring and Status Reporting | SYS-F-011, SYS-F-019, SYS-F-029, SYS-F-030, SYS-UI-003 to SYS-UI-005, SYS-UI-008 to SYS-UI-014 |
| SF-21 Fault Management and Recovery | SYS-F-020, SYS-F-027, SYS-P-018, SYS-P-029, SYS-S-007 to SYS-S-010, SYS-S-015 |
| SF-22 Maintenance Support | SYS-F-021, SYS-M-001 to SYS-M-012, SYS-DOC-001, SYS-DOC-010 |
| SF-23 Operational Readiness Assessment | SYS-F-027, SYS-S-015 |
| SF-24 Software and Configuration Management | SYS-CM-001 to SYS-CM-006 |
| SF-25 Fleet Resource Tracking | SYS-F-033, SYS-D-020, SYS-UI-014 |
| SF-26 Emergency Stopping | SYS-F-034, SYS-S-001 to SYS-S-005, SYS-S-013, SYS-P-030 |
| SF-27 Remote Operating-Mode Management | SYS-F-028, SYS-UI-015 |
| SF-28 External Software Integration | SYS-F-031, SYS-F-032, SYS-IF-003, SYS-IF-004, SYS-IF-015, SYS-IF-016, SYS-DOC-011 |

**Traceability notes:**

1. A system function may be realized through multiple system requirements.
2. A system requirement may support more than one system function.
3. SYS-F-024 and SYS-F-025 support hardware capability evaluation and cooperative mission execution, while their mechanical and electrical implementation is further specified by the interface and maintainability requirements.
4. Research data acquisition (SF-18) and research data management (SF-19) are distinguished by their primary responsibilities: acquisition of measurements versus synchronization, recording, storage, and retrieval. SYS-D-023 is included under SF-19 because it addresses preservation of recorded information during battery replacement.

#### 5.5.4 System Constraints to System Requirements

The following matrix identifies the system requirements that shall consider the applicable system constraints.

| System Constraint | Related System Requirements | Traceability Interpretation |
| ----- | ----- | ----- |
| SC-01 Organizational Governance | No direct system requirement | Organizational oversight and reporting framework. |
| SC-02 Development Facility and Equipment Availability | SYS-P-001, SYS-P-002 | Laboratory workspace, storage, and development resource consideration. |
| SC-03 Mechanical Fabrication Capabilities | SYS-P-019, SYS-IF-008, SYS-IF-009, SYS-M-001, SYS-M-003, SYS-M-011 | Influences mechanical design and modularity. |
| SC-04 Electronics Fabrication and Procurement | SYS-IF-002, SYS-IF-005, SYS-IF-014, SYS-IF-017 | Influences electrical interface and PCB design. |
| SC-05 Electrical Assembly and Integration | SYS-IF-002, SYS-IF-005, SYS-IF-010, SYS-IF-014, SYS-IF-017 | Influences electrical integration. |
| SC-06 Total System Development Budget | SYS-C-001 | Direct budget compliance for the complete operational system (≤ 100,000 THB). |
| SC-07 Operational Safety and Risk Assessment | SYS-S-001 to SYS-S-018, SYS-P-009 to SYS-P-014, SYS-P-030 | Safety-related engineering requirements and performance considerations. |

These relationships identify requirements that must consider the relevant constraints. They do not imply that every constraint can be fully satisfied by a single system requirement.

SYS-S-018 specifically addresses implementation of battery-related risk-control measures identified through the approved project risk assessment. Its applicability and implementation shall be evaluated against the approved risk assessment and the associated battery lifecycle activities.

#### 5.5.5 Critical Quality Characteristics to System Requirements

The following matrix identifies the system requirements that contribute to achieving the critical quality characteristics.

Coverage indicates the extent to which the current system requirements address the corresponding quality characteristic. It does not represent verified achievement.

| Critical Quality Characteristic | Related System Requirements | Coverage |
| ----- | ----- | :---: |
| QC-01 Operational Safety | SYS-S-001 to SYS-S-018, SYS-P-009 to SYS-P-014, SYS-P-030 | Partial |
| QC-02 Reliability | SYS-P-016 to SYS-P-018, SYS-S-005 to SYS-S-010, SYS-F-020, SYS-F-027 | Partial |
| QC-03 Availability | SYS-F-011 to SYS-F-013, SYS-F-020, SYS-F-021, SYS-M-001 to SYS-M-012 | Partial |
| QC-04 Communication Robustness | SYS-F-007, SYS-F-008, SYS-F-029, SYS-IF-001, SYS-P-017, SYS-P-023 to SYS-P-025, SYS-S-005, SYS-S-006 | Partial |
| QC-05 Energy Reliability | SYS-F-012, SYS-F-022, SYS-F-030, SYS-P-003, SYS-D-009 to SYS-D-011, SYS-M-006, SYS-P-028, SYS-S-009, SYS-S-018 | Partial |
| QC-06 Data Integrity | SYS-F-017, SYS-F-018, SYS-D-001 to SYS-D-008, SYS-D-018, SYS-D-021, SYS-D-023, SYS-P-016 | Partial |
| QC-07 Maintainability | SYS-F-020, SYS-F-021, SYS-M-001 to SYS-M-012, SYS-DOC-001 to SYS-DOC-010, SYS-P-027 | Partial |
| QC-08 Modularity and Extensibility | SYS-F-014 to SYS-F-016, SYS-P-015, SYS-P-019, SYS-M-001 to SYS-M-012, SYS-IF-008 to SYS-IF-016 | Partial |
| QC-09 Operational Performance | SYS-F-003 to SYS-F-010, SYS-P-004 to SYS-P-014, SYS-P-022 to SYS-P-025 | Partial |
| QC-10 Reproducibility | SYS-D-008, SYS-D-021, SYS-CM-001 to SYS-CM-006, SYS-DOC-005, SYS-DOC-009 | Direct |
| QC-11 Usability | SYS-UI-001 to SYS-UI-015, SYS-DOC-001, SYS-DOC-008, SYS-DOC-010 | Partial |

**Coverage definitions:**

* **Direct:** The current system requirements explicitly address the principal aspects of the quality characteristic.
* **Partial:** Some aspects are addressed, but additional measurable requirements, acceptance criteria, or supporting capabilities remain to be established.
* **Gap:** No adequate system requirement currently addresses the quality characteristic.

**Traceability notes:**

1. QC-01 requires further safety analysis and verification criteria, particularly for collision avoidance, human-shared operation, and battery-related hazards.
2. QC-02 requires measurable reliability and fault-recovery acceptance criteria.
3. QC-03 requires measurable availability targets, including operational availability, recovery time, or other suitable availability measures. Existing monitoring and maintenance capabilities alone do not establish an availability target.
4. QC-04 requires defined communication interruption detection, recovery behaviour, and communication performance criteria.
5. QC-05 requires further definition of battery energy-management performance, charging management, and relevant operating limits. Existing endurance and battery replacement requirements address only some aspects of energy reliability.
6. QC-06 includes requirements for data identification, structure, timestamps, synchronization, retention, and version traceability. SYS-D-023 additionally addresses preservation of volatile data during battery replacement. Data integrity performance is addressed by SYS-P-016.
7. QC-07 requires further measurable maintenance and recovery performance criteria beyond individual module replacement time.
8. QC-08 requires additional acceptance criteria for interface compatibility, extensibility, and the extent of modification permitted when adding new capabilities.
9. QC-09 requires additional acceptance criteria for trajectory tracking, motion control, and collision avoidance.
10. QC-10 is supported by requirements for experiment identification, software and configuration versioning, documentation, and reproducible software builds.
11. QC-11 requires additional usability acceptance criteria, such as user interaction efficiency, learnability, and operational error prevention.

#### 5.5.6 System Requirements to System Elements

The following allocation identifies the system elements responsible for realizing or supporting each system requirement.

A system requirement may be allocated to multiple system elements when its implementation depends on coordinated hardware, software, integration, communication, operational, or management capabilities.

The allocation is preliminary and shall be refined during system architecture development.

| System Element | Related System Requirements |
| ----- | ----- |
| SE-01 Robotic Hardware Platform | SYS-F-001, SYS-F-003, SYS-F-004, SYS-F-006, SYS-F-017, SYS-F-022 to SYS-F-027, SYS-F-034, SYS-P-001 to SYS-P-014, SYS-P-019 to SYS-P-021, SYS-P-026, SYS-P-027, SYS-P-028, SYS-P-030, SYS-D-009, SYS-D-012, SYS-D-013, SYS-D-016, SYS-D-017, SYS-D-023, SYS-IF-002, SYS-IF-005 to SYS-IF-014, SYS-IF-017, SYS-IF-018, SYS-S-001, SYS-S-008 to SYS-S-013, SYS-S-016 to SYS-S-018, SYS-M-001, SYS-M-003, SYS-M-006 to SYS-M-012, SYS-ENV-001 to SYS-ENV-003 |
| SE-02 Software Platform | SYS-F-001 to SYS-F-023, SYS-F-026 to SYS-F-033, SYS-P-006 to SYS-P-018, SYS-P-020 to SYS-P-025, SYS-P-029, SYS-D-001 to SYS-D-023, SYS-S-002 to SYS-S-008, SYS-S-014, SYS-S-015, SYS-M-002, SYS-M-005, SYS-CM-001 to SYS-CM-006 |
| SE-03 Hardware and Software Integration | SYS-F-014 to SYS-F-016, SYS-F-024 to SYS-F-026, SYS-F-027, SYS-P-026, SYS-IF-002 to SYS-IF-004, SYS-IF-008 to SYS-IF-018, SYS-M-001 to SYS-M-005, SYS-M-007 to SYS-M-012, SYS-D-023, SYS-S-018, SYS-DOC-006, SYS-DOC-011 |
| SE-04 Robot Communication and Coordination | SYS-F-007 to SYS-F-010, SYS-F-029, SYS-P-011 to SYS-P-014, SYS-P-017, SYS-P-022 to SYS-P-025, SYS-IF-001, SYS-S-005, SYS-S-006 |
| SE-05 Mission Execution | SYS-F-003 to SYS-F-010, SYS-F-024, SYS-F-025, SYS-P-004 to SYS-P-014 |
| SE-06 Fleet Management | SYS-F-009 to SYS-F-013, SYS-F-029, SYS-F-030, SYS-F-033, SYS-P-022 to SYS-P-025, SYS-D-009 to SYS-D-011, SYS-D-019, SYS-D-020, SYS-M-006, SYS-P-028 |
| SE-07 Research Data Management | SYS-F-017, SYS-F-018, SYS-F-022, SYS-F-023, SYS-F-026, SYS-D-001 to SYS-D-023, SYS-P-016, SYS-P-020, SYS-P-021, SYS-CM-005 |
| SE-08 Operational Interaction | SYS-F-001, SYS-F-002, SYS-F-019, SYS-F-028, SYS-F-029, SYS-F-030, SYS-F-034, SYS-UI-001 to SYS-UI-015, SYS-DOC-001 |
| SE-09 Maintenance and Fault Management | SYS-F-020, SYS-F-021, SYS-F-027, SYS-F-034, SYS-S-007 to SYS-S-018, SYS-M-001 to SYS-M-012, SYS-P-027 to SYS-P-030, SYS-DOC-010 |
| SE-10 Configuration and Evolution | SYS-F-014 to SYS-F-016, SYS-F-031, SYS-F-032, SYS-P-015, SYS-P-019, SYS-P-026, SYS-M-001 to SYS-M-005, SYS-M-011, SYS-M-012, SYS-TR-001 to SYS-TR-005, SYS-CM-001 to SYS-CM-006, SYS-DOC-002 to SYS-DOC-009, SYS-DOC-011 |

**Allocation notes:**

1. The allocation does not imply that a system element independently satisfies the entire requirement. Some requirements require coordinated implementation across multiple elements.
2. SE-01 is responsible for physical sensing, actuation, power, and hardware-based safety functions.
3. SE-02 is responsible for software-based control, data processing, communication services, and application capabilities.
4. SE-03 is responsible for integration of hardware, embedded systems, and software components.
5. SE-04 is responsible for inter-robot communication and multi-agent coordination capabilities.
6. SE-05 is responsible for mission-level execution and associated navigation and cooperative behaviours.
7. SE-06 is responsible for fleet-level monitoring, energy management, deployment, and resource allocation.
8. SE-07 is responsible for research data acquisition, synchronization, recording, storage, and retrieval.
9. SE-08 is responsible for user interaction, remote operation, and operational feedback.
10. SE-09 is responsible for maintenance, fault management, and operational recovery.
11. SE-10 is responsible for platform configuration, version management, and system evolution.
12. SYS-C-001 is a system-wide cost constraint and shall be evaluated across all applicable system elements and shared infrastructure. It is therefore not allocated exclusively to an individual system element.

#### 5.5.7 System Requirements to Verification Cases

Each system requirement shall be associated with at least one verification case.

The following preliminary verification case identification scheme establishes a one-to-one reference between active system requirements and their corresponding verification cases.

| Requirement Category | Requirement ID Range | Verification Case ID Range | Primary Verification Methods |
| ----- | ----- | ----- | ----- |
| Functional | SYS-F-001 to SYS-F-034 | VC-F-001 to VC-F-034 | Demonstration / Test / Analysis |
| Performance | SYS-P-001 to SYS-P-030 | VC-P-001 to VC-P-030 | Test / Analysis / Inspection |
| Data | SYS-D-001 to SYS-D-023 | VC-D-001 to VC-D-023 | Test / Inspection / Analysis |
| User Interface | SYS-UI-001 to SYS-UI-015 | VC-UI-001 to VC-UI-015 | Demonstration / Inspection / Test |
| Documentation | SYS-DOC-001 to SYS-DOC-011 | VC-DOC-001 to VC-DOC-011 | Inspection |
| Interface | SYS-IF-001 to SYS-IF-018 | VC-IF-001 to VC-IF-018 | Inspection / Test / Analysis |
| Safety and Reliability | SYS-S-001 to SYS-S-018 | VC-S-001 to VC-S-018 | Test / Analysis / Inspection |
| Maintainability and Extensibility | SYS-M-001 to SYS-M-012 | VC-M-001 to VC-M-012 | Demonstration / Inspection / Test |
| Transition | SYS-TR-001 to SYS-TR-005 | VC-TR-001 to VC-TR-005 | Inspection / Demonstration |
| Software and Configuration Management | SYS-CM-001 to SYS-CM-006 | VC-CM-001 to VC-CM-006 | Inspection / Test |
| System Constraint | SYS-C-001 | VC-C-001 | Inspection / Analysis |
| Physical and Environmental | SYS-ENV-001 to SYS-ENV-003 | VC-ENV-001 to VC-ENV-003 | Inspection / Measurement |

The verification case identifiers above establish preliminary traceability references. They do not imply that the verification procedures have already been developed or executed.

Each verification case shall define, as applicable:

1. The requirement being verified.
2. The verification objective.
3. The verification method.
4. The required test configuration and equipment.
5. The operating conditions and test procedure.
6. The measurement parameters and data to be collected.
7. The acceptance criteria.
8. The verification result and supporting evidence.

The verification methods are defined as follows:

| Method | Description |
| ----- | ----- |
| Test | Execute the system under defined conditions and measure the resulting behaviour or performance. |
| Analysis | Use engineering analysis, calculations, models, or simulations to demonstrate compliance. |
| Inspection | Examine the system, documentation, or physical characteristics. |
| Demonstration | Operate or present the system to show that the required capability is available. |

Detailed verification procedures, operating conditions, test configurations, and acceptance criteria shall be defined in the system verification plan.

A requirement shall only be considered verified when its corresponding verification case has been executed and the resulting evidence demonstrates compliance with its acceptance criteria.

For SYS-C-001, VC-C-001 shall verify compliance with the total system budget by inspecting and analysing the bill of materials, procurement records, and other applicable cost records for the complete operational system. The cost-accounting boundary and treatment of existing laboratory-owned assets, development labour, shipping, taxes, consumables, and contingency shall be established before formal verification.

#### 5.5.8 Critical Performance Measures to Critical Performance Parameters

The following matrix establishes the relationship between stakeholder-level Critical Performance Measures (CPMs) and system-level Critical Performance Parameters (CPPs).

| Critical Performance Measure | Related Critical Performance Parameters | Measurement |
| ----- | ----- | ----- |
| CPM-01 Fleet Capacity | CPP-01 | Number of simultaneously active robots |
| CPM-02 Mobility | CPP-02, CPP-03 | Maximum linear velocity and waypoint positioning accuracy |
| CPM-03 Operational Endurance | CPP-04 | Continuous operating duration |
| CPM-04 Battery Maintenance | CPP-05 | Battery replacement time |
| CPM-05 Data Acquisition and Communication | CPP-06, CPP-07, CPP-08 | Telemetry sampling frequency, packet delivery performance, and communication coverage |
| CPM-06 System Integration | CPP-09 | Sensor payload integration time |
| CPM-07 Maintainability | CPP-10 | Hardware module replacement time |

The stakeholder-level CPMs establish the performance objectives. The corresponding CPPs provide measurable system-level parameters for verification and technical performance assessment.

The relationship between CPPs and their associated system requirements is defined in Section 6.2.

CPP values shall be measured under defined operating conditions. The verification plan shall establish the test setup, measurement methods, operating profiles, and acceptance criteria for each parameter.

**Traceability notes:**

1. CPP-01 establishes the initial fleet capacity target of at least 10 simultaneously active robots and is associated with SYS-P-022.
2. CPP-02 and CPP-03 establish the mobility targets of at least 0.5 m/s maximum linear velocity and no more than 10 cm waypoint positioning error.
3. CPP-04 establishes the minimum continuous operating duration of 30 minutes under defined representative operating conditions.
4. CPP-05 establishes the battery replacement target of no more than 120 seconds, consistent with SYS-P-028.
5. CPP-06 establishes the minimum telemetry sampling frequency of 10 Hz per robot.
6. CPP-07 establishes the packet delivery performance target. The 100% packet delivery target shall be retained as a working target until the packet definition, test duration, traffic load, and operating conditions are established.
7. CPP-08 establishes communication coverage throughout the designated laboratory deployment area. The deployment-area geometry and the interpretation of the 30 m dimension shall be defined before baselining.
8. CPP-09 establishes the sensor payload integration target of no more than 4 hours using the defined integration procedure.
9. CPP-10 establishes the hardware module replacement target of no more than 15 minutes using standard hand tools and the defined maintenance procedure.

---

### 5.6 Expected Outputs

The expected outputs of this activity are:

1. System Requirements Specification.
2. System requirement classification and identification.
3. Requirement rationale and attributes.
4. System-level requirement traceability matrices.
5. Requirement allocation to system elements.
6. Critical performance parameter definitions.
7. Preliminary system verification plan.
8. Approved system requirement baseline.

---

## 6. Critical Performance Parameters

### 6.1 Objective

This section identifies the critical performance parameters that enable assessment of the technical achievement of the Mobile Robot Platform for Multi-Agent Robotic System Research.

Critical Performance Parameters (CPPs) represent measurable system characteristics used to evaluate whether the system achieves its intended operational capabilities and stakeholder performance expectations.

The parameters in this section are aligned with the seven Critical Performance Measures (CPM-01 to CPM-07) established in the Stakeholder Needs and Requirements Definition Process Worksheet, Revision 2.3.

### 6.2 Critical Performance Parameters

#### 6.2.1 Fleet Capacity

| CPP ID | Critical Performance Parameter | Measurement | Target | Related Requirements |
| ----- | ----- | ----- | :---: | ----- |
| CPP-01 | Simultaneous Fleet Capacity | Number of active robots connected and coordinated within the common operational system. | ≥ 10 robots | SYS-P-022 |

#### 6.2.2 Mobility and Motion Control

| CPP ID | Critical Performance Parameter | Measurement | Target | Related Requirements |
| ----- | ----- | ----- | :---: | ----- |
| CPP-02 | Maximum Linear Velocity | Maximum achievable linear velocity (m/s). | ≥ 0.5 m/s | SYS-P-008 |
| CPP-03 | Waypoint Positioning Accuracy | Position error between the commanded waypoint and measured robot position (cm). | ≤ 10 cm | SYS-P-006 |

#### 6.2.3 Operational Endurance

| CPP ID | Critical Performance Parameter | Measurement | Target | Related Requirements |
| ----- | ----- | ----- | :---: | ----- |
| CPP-04 | Operational Endurance | Continuous operating duration under defined representative conditions (minutes). | ≥ 30 minutes | SYS-P-003 |

#### 6.2.4 Battery Maintenance

| CPP ID | Critical Performance Parameter | Measurement | Target | Related Requirements |
| ----- | ----- | ----- | :---: | ----- |
| CPP-05 | Battery Replacement Time | Time required to replace a depleted battery module with a compatible charged replacement (seconds). | ≤ 120 seconds | SYS-P-028, SYS-M-006, SYS-M-010 |

#### 6.2.5 Data Acquisition and Communication

| CPP ID | Critical Performance Parameter | Measurement | Target | Related Requirements |
| ----- | ----- | ----- | :---: | ----- |
| CPP-06 | Telemetry Sampling Frequency | Number of acquired telemetry samples per second per robot (Hz). | ≥ 10 Hz | SYS-P-024 |
| CPP-07 | Packet Delivery Performance | Percentage of transmitted packets successfully received under defined test conditions. | 100% | SYS-P-025 |
| CPP-08 | Communication Coverage | Coverage throughout the designated laboratory deployment area. | 30 m deployment area | SYS-P-023 |

#### 6.2.6 System Integration

| CPP ID | Critical Performance Parameter | Measurement | Target | Related Requirements |
| ----- | ----- | ----- | :---: | ----- |
| CPP-09 | Sensor Integration Time | Time required to integrate a compatible sensor payload using standardized interfaces (hours). | ≤ 4 hours | SYS-P-026, SYS-IF-014, SYS-M-012 |

#### 6.2.7 Maintainability

| CPP ID | Critical Performance Parameter | Measurement | Target | Related Requirements |
| ----- | ----- | ----- | :---: | ----- |
| CPP-10 | Hardware Module Replacement Time | Time required to replace a defined hardware module using standard hand tools (minutes). | ≤ 15 minutes | SYS-P-027, SYS-M-011 |

### 6.3 Relationship Between CPPs and CPMs

The CPPs above decompose the seven stakeholder-level Critical Performance Measures into measurable system-level parameters.

| Stakeholder CPM | Critical Performance Parameters |
| ----- | ----- |
| CPM-01 Fleet Capacity | CPP-01 |
| CPM-02 Mobility | CPP-02, CPP-03 |
| CPM-03 Operational Endurance | CPP-04 |
| CPM-04 Battery Maintenance | CPP-05 |
| CPM-05 Data Acquisition and Communication | CPP-06, CPP-07, CPP-08 |
| CPM-06 System Integration | CPP-09 |
| CPM-07 Maintainability | CPP-10 |

The stakeholder-level CPMs establish the performance objectives. The corresponding CPPs provide the system-level measurements used for verification and technical performance assessment.

CPP values shall be measured under defined operating conditions. The verification plan shall establish the test setup, measurement methods, operating profiles, and acceptance criteria for each parameter.

---

## Appendix A: ISO/IEC/IEEE 15288:2023 Tailored Conformance Assessment

### A.1 Tailoring Context & Lab Prototype Profile (Clause 4.3 & Annex A)

In accordance with **ISO/IEC/IEEE 15288:2023 Clause 4.3 (Tailored conformance)** and **Annex A (Tailoring process, A.2.3)**, the System Requirements Definition Process (Clause 6.4.3) and supporting management processes are tailored for a **university research laboratory robotic prototype** (BRAIN Robotics Laboratory, IST, VISTEC):

* **Circumstances influencing tailoring (A.2.3 a):** Academic prototype scale (≥ 10 robots), strict 100,000 THB total budget (`SC-06`, `SYS-C-001`), small student/researcher engineering team, and iterative laboratory experimentation.
* **Critical properties preserved without reduction (A.2.3 b):** Operational safety and lithium-battery risk controls (`SC-07`, `SYS-S-001`–`SYS-S-018`), standardized modular interfaces (`SYS-IF-*`), budget compliance (`SYS-C-001`), and `CPP-01`–`CPP-10`.
* **Tailored simplifications (A.2.3 d–e):**
  * *Configuration Management (Clause 6.3.5):* Managed via Git version control, GitHub tags/releases, and pull-request review rather than a formal Configuration Control Board (CCB) or formal FCA/PCA audits.
  * *Verification Planning (Clause 6.4.9):* While `VC-*` IDs preserve 1-to-1 traceability (Section 5.5.7), execution may group requirements into integrated laboratory verification scenarios (e.g., Multi-Agent Mission Test, Bench Electrical/Safety Test) rather than 176 standalone test documents.
  * *Requirement Attributes (Section 5.4.2):* For prototype iterations, active tracking prioritizes ID, Statement, Traceability, Priority, Allocation, Verification Method, and Status; remaining attributes are populated as verification matures.

### A.2 Process Outcomes Conformance Check (Clause 6.4.3.2)

| Outcome ID | ISO/IEC/IEEE 15288:2023 Clause 6.4.3.2 Outcome | Status | Evidence & Tailoring Notes |
| :---: | ----- | :---: | ----- |
| 6.4.3.2 a) | The system description, including system external interfaces, functions, and boundaries, for a system solution is defined. | **Conformant** | Sections 2–3 define `SE-01`–`SE-10`, `EE-01`–`EE-11`, `IF-01`–`IF-08`, boundary statement, 3 operational modes, and `SF-01`–`SF-28`. |
| 6.4.3.2 b) | System requirements (functional, performance, process, quality, and interface) and design constraints are defined. | **Conformant (Working Draft)** | Sections 4–5 define unified `SC-01`–`SC-07`, `QC-01`–`QC-11`, `CR-01`–`CR-10`, and 176 `SYS-*` requirements across 12 categories. Working-draft TBD tolerances in Section 5.3.2 are explicitly flagged for closure prior to baseline. |
| 6.4.3.2 c) | Critical performance measures are defined. | **Conformant** | Sections 5.5.8 & 6 map `CPM-01`–`CPM-07` to measurable `CPP-01`–`CPP-10`. |
| 6.4.3.2 d) | The system requirements are analysed. | **Partially Conformant** | Consistency, completeness, and 100% traceability/allocation were verified in Rev 2.3. Quantitative feasibility & affordability analysis (Clause 6.4.3.3 c) 1) Note 15–16 — validating holonomic drive, 15° incline, battery-replacement data preservation (`SYS-D-023`), and 10 robots within 100,000 THB, plus `SYS-P-025` 100% wireless PDR realism) remains open prior to baseline. |
| 6.4.3.2 e) | Enabling systems or services needed for system requirements definition are available. | **Tailored Conformant** | Git/Markdown repository, static site generator (`scripts/build_site.py`), and GitHub Pages web/PDF suite serve as enabling tools. |
| 6.4.3.2 f) | Traceability of system requirements to stakeholder requirements is developed. | **Conformant** | Rev 2.3 achieves 100% bidirectional traceability across all 176 `SYS-*` requirements via Section 5.5.2 (`STR → SYS`), Section 5.5.2.1 (Derived Requirements), and Section 5.5.6 (100% `SE` allocation, with system-wide `SYS-C-001` documented in Note 12). |

### A.3 Conformance Summary & Remaining Actions

* **Overall Status:** **Tailored Conformant on Definition & Traceability Outcomes (a, b, c, e, f); Outcome (d) Partially Conformant Pending Feasibility Analysis & Baseline Sign-off.**

**Remaining actions to baseline:**

1. Perform a lightweight **System Analysis (Clause 6.4.6)** BOM/power/mobility check to confirm affordability of all P1 requirements within the 100,000 THB cap (`SYS-C-001`).
2. Resolve working-draft TBDs in Section 5.3.2 (`SYS-P-001`, `SYS-P-002`, `SYS-P-007`, `SYS-P-009`, `SYS-P-020`, `SYS-P-021`) and review `SYS-P-025` (100% wireless packet delivery rate).
3. Obtain stakeholder agreement (Clause 6.4.3.3 d) 1) and tag the approved baseline in Git.

---

**End of System Requirements Specification — Revision 2.3 (Working Draft)**

