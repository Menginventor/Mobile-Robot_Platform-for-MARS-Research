# Stakeholder Needs and Requirements Definition Process Worksheet

**System:** Mobile Robot Platform for Multi-Agent Robotic System Research  
**Organization:** BRAIN Robotics Laboratory, School of Information Science and Technology (IST), VISTEC  
**Document Status:** Working Draft  
**Revision:** 2.3

---

## 1. General

### 1.1 Purpose

The Stakeholder Needs and Requirements Definition Process identifies, analyzes, and documents stakeholders’ needs, expectations, and concerns about a system or capability throughout its life cycle.

This process establishes an understanding of:

* Who the stakeholders are and how they relate to the system.
* What stakeholders need and expect from the system.
* The operational context and environments in which the system will be used.
* Constraints and conditions that may influence the system or its life cycle.
* The stakeholder requirements that the system must satisfy.

The process provides a basis for defining system requirements and helps ensure that the resulting system addresses stakeholder needs and achieves its intended purpose.

### 1.2 Outcomes

The expected outcomes of this process are:

1. **Stakeholder identified:** Stakeholders are identified, classified, and documented, including their interests and life-cycle involvement (Section 2.1).
2. **Operational context defined:** The context of use and operational concepts are defined across relevant life-cycle stages, including CONOPS and representative scenarios (Section 2.3.1 & Section 2.3.6).
3. **System constraints identified:** Constraints affecting system capabilities, development, manufacturing, and operation are defined and documented (Section 2.4).
4. **Stakeholder needs identified:** Stakeholder needs, expectations, and concerns are elicited, analyzed, consolidated (DSN-01 to DSN-24), and documented (Section 2.3.2 to Section 2.3.5).
5. **Stakeholder requirements defined and prioritized:** Needs are transformed into clear, verifiable stakeholder requirements (STR-01 to STR-32) and prioritized according to importance (Section 2.3.7).
6. **Critical performance measures defined:** Measures (CPM-01 to CPM-07) are established to evaluate system performance and effectiveness against stakeholder expectations (Section 2.5).
7. **Stakeholder agreement established:** Stakeholders have reviewed and formally validated the baseline requirements, system constraints, and performance measures.
8. **Traceability established:** Traceability between stakeholder needs, stakeholder requirements, operational concepts, scenarios, system constraints, and critical performance measures is documented to support requirements verification and change-impact analysis.

**Current worksheet status:** Stakeholder identification, operational context, preliminary stakeholder needs, prioritization, consolidated stakeholder needs (DSN-01 to DSN-24), representative scenarios, stakeholder requirements (STR-01 to STR-32), system constraints (SC-01 to SC-07), and critical performance measures (CPM-01 to CPM-07) have been documented. Stakeholder review, validation, and formal baseline agreement remain pending.

### 1.3 Preliminary Information

Refer to *Business Analysis Process Worksheet — Mobile Robot Platform for Multi-Agent Robotic System Research, Revision 2.3* for the preliminary Business Analysis information used as the basis for this worksheet.

#### 1.3.1 Preliminary Life-Cycle Concepts

| ID | Life-Cycle Stage | Preliminary Concept |
| ----- | ----- | ----- |
| LC1 | Concept Development | Identify research opportunities, mission needs, and required system capabilities. |
| LC2 | System Development | Define and develop modular hardware, reusable software components, and the overall system architecture. |
| LC3 | Integration | Integrate hardware modules, embedded systems, communication interfaces, and software components. |
| LC4 | Verification and Validation | Verify individual components and validate the integrated robotic system against its requirements. |
| LC5 | Deployment | Configure, install, and prepare robotic platforms for experimental or operational use. |
| LC6 | Operation | Use robotic platforms to conduct research experiments and execute assigned missions. |
| LC7 | Maintenance | Perform hardware repairs, software updates, troubleshooting, and component replacement. |
| LC8 | Evolution and Upgrade | Incorporate new technologies, improve existing capabilities, and adapt platforms to changing requirements. |
| LC9 | Retirement | Decommission obsolete components or systems while retaining reusable components where appropriate. |

## 2. Activities

### 2.1 Identify Stakeholders

#### Objective

Identify individuals, organizations, groups, and other entities that have an interest in, influence on, or are affected by the system throughout its life cycle.

#### 2.1.1 Stakeholder Identification

Based on the organizational context and preliminary life-cycle concepts established during Business Analysis, the following stakeholder groups have been initially identified.

| ID | Stakeholder | Description |
| ----- | ----- | ----- |
| ST1 | Lab Advisor | Provides research direction, technical guidance, and supervision. Reviews research objectives, technical approaches, and project outcomes. |
| ST2 | Project Owner | Defines project objectives, establishes project priorities, allocates resources, and is responsible for achieving project outcomes. |
| ST3 | Engineer | Designs, develops, integrates, tests, deploys, and maintains robotic hardware and software components. |
| ST4 | Operator | Operates the robotic platform during research experiments and missions, monitors its operation, and performs routine operational activities. |
| ST5 | External Collaborator | An individual or organization outside the organization that participates in research collaboration, technology development, system integration, or other project-related activities. |

#### 2.1.2 Stakeholder Involvement Throughout the Life Cycle

The matrix shows preliminary potential involvement. Actual participation depends on project responsibilities, collaboration arrangements, and the selected solution. A check mark indicates potential involvement, not mandatory participation in every project.

| Stakeholder | LC1 Con Dev | LC2 Sys Dev | LC3 Integration | LC4 V&V | LC5 Deploy | LC6 Op | LC7 Maintenance | LC8 Evo & Upgrade | LC9 Retire |
| ----- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Lab Advisor | ✓ | ✓ |  |  |  | ✓ |  | ✓ |  |
| Project Owner | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Engineer | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Operator | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |  |
| External Collaborator |  |  | ✓\* |  | ✓ | ✓ |  |  |  |

\*External Collaborator involvement in LC3 is included because SCN-03 allows external collaborators to contribute to integration. Confirm this with the project team.

### 2.2 Analyze Stakeholder Interests and Influence

#### Objective

Analyze stakeholder interests, influence, and concerns to understand how each stakeholder may affect or be affected by the system throughout its life cycle.

#### 2.2.1 Stakeholder Analysis

The following is a preliminary analysis based on the stakeholder groups identified in Section 2.1. Validate it with the actual stakeholders.

| ID | Stakeholder Role | Influence on the System | Interests and Concerns |
| ----- | ----- | ----- | ----- |
| ST1 | Lab Advisor | Provides research direction and technical guidance; influences research and technical decisions. | Research contribution, technical feasibility, research quality, and achievement of research objectives. |
| ST2 | Project Owner | Defines project objectives, establishes priorities, allocates resources, and makes project-level decisions. | Project outcomes, budget, schedule, resource utilization, and achievement of project objectives. |
| ST3 | Engineer | Influences system architecture, hardware and software design, integration, and implementation decisions. | Modularity, reusability, interoperability, maintainability, scalability, and technical feasibility. |
| ST4 | Operator | Influences operational activities through system use and feedback. | Ease of operation, accessibility, system compatibility, and safe operation. |
| ST5 | External Collaborator | Influences system development and operation through external expertise, collaboration, and technology contributions. | Compatibility, interoperability, integration, information exchange, and collaboration requirements. |

### 2.3 Define Stakeholder Needs

#### 2.3.1 Context of Use

##### Objective

Define the context in which the system is intended to be used, considering the preliminary CONOPS, life-cycle concepts, operational activities, and operating environments established during Business Analysis.

##### 2.3.1.1 Context of Use Based on Operational Concept

The proposed modular and extensible robotic architecture is intended to support research and development involving individual robotic platforms and multi-agent robotic systems.

| ID | Operational Activity | Context of Use |
| ----- | ----- | ----- |
| OC1 | Requirement Definition | Identify research objectives, mission requirements, and required robotic capabilities for each project. |
| OC2 | Platform Configuration | Select and configure reusable hardware modules and platform components according to project requirements. |
| OC3 | Software Development and Integration | Develop, adapt, or reuse software components, control algorithms, and communication capabilities. |
| OC4 | System Integration | Integrate hardware and software components through defined interfaces. |
| OC5 | System Verification and Validation | Verify component functionality and validate the integrated robotic system against its requirements. |
| OC6 | Deployment | Prepare and deploy individual robots or multi-agent robotic systems in the target environment. |
| OC7 | Mission Execution | Execute robotic tasks across supported application domains, including region sweeping, cooperative object transportation, cooperative robot mobility, and multi-agent navigation and localization, using appropriate centralized or decentralized control and coordination mechanisms. Relevant operational measurements and system-state data are acquired, synchronized, recorded, stored, and made accessible for research evaluation. |
| OC8 | Fleet Monitoring | Monitor robot health, battery status, communication connectivity, mission progress, and operational availability. |
| OC9 | Energy and Charging Management | Estimate fleet energy availability, assign robots to available charging resources, manage charging schedules, and identify robots that need charging or battery replacement. |
| OC10 | Fleet Deployment and Reassignment | Assign and reassign available robots according to mission requirements, energy status, and resource availability. |
| OC11 | Maintenance and Fault Management | Diagnose faults, perform maintenance, replace defective or depleted components, and return robots to service after repair, component replacement, or charging. |
| OC12 | System Reconfiguration | Modify hardware configurations, software components, fleet parameters, or deployment plans to support changing research requirements. |

##### 2.3.1.2 Context of Use Across the Life Cycle

| ID | Life-Cycle Stage | Context of Use |
| ----- | ----- | ----- |
| LC1 | Concept Development | Identify research opportunities, mission needs, and required system capabilities. |
| LC2 | System Development | Design and develop modular hardware, reusable software components, and the overall system architecture. New modules may be developed when existing capabilities are insufficient. |
| LC3 | Integration | Integrate hardware modules, embedded systems, communication interfaces, and software components. |
| LC4 | Verification and Validation | Verify individual components and validate the integrated robotic system against its requirements. |
| LC5 | Deployment | Configure, install, and prepare robotic platforms for experimental or operational use. |
| LC6 | Operation | Use robotic platforms to conduct research experiments and execute assigned missions. |
| LC7 | Maintenance | Perform hardware repairs, software updates, troubleshooting, and component replacement. |
| LC8 | Evolution and Upgrade | Incorporate new technologies, improve existing capabilities, and adapt platforms to changing requirements. |
| LC9 | Retirement | Decommission obsolete components or systems while retaining reusable components where appropriate. |

##### 2.3.1.3 Operating Environment

The proposed modular and extensible robotic architecture is intended to support robotic hardware and software development, system integration, experimental validation, and multi-agent robotic research.

The system will be used in laboratory development environments and in target environments where robotic experiments and missions are conducted.

| Environment | Description and Characteristics |
| ----- | ----- |
| Development Environment | Laboratory environment equipped with engineering resources for designing and developing robotic hardware modules, embedded systems, software components, communication capabilities, and multi-agent coordination mechanisms. |
| Integration and Testing Environment | Laboratory and experimental facilities used to integrate hardware modules, sensors, actuators, embedded controllers, communication interfaces, and software components. These environments support component-level testing, system integration, verification, and validation. |
| Operational Environment | Experimental environments in which individual robots or multiple robots perform assigned research missions. These may include region sweeping, cooperative object transportation, cooperative robot mobility, and multi-agent navigation and localization. The environment may contain obstacles, restricted areas, uneven terrain, and other conditions relevant to the experimental mission. |
| Communication Environment | Communication infrastructure supporting information exchange between individual robots and supporting systems. The architecture should accommodate different communication technologies and configurations according to research requirements, including robot-to-robot communication and distributed coordination. |
| Infrastructure and Resources | Supporting resources required for robotic development and operation, including electrical power, batteries, charging equipment, shared charging resources, laboratory facilities, storage, and maintenance equipment. Multi-robot experiments may require coordination of shared resources such as charging stations and provisions for battery module replacement. |

The operating environment may vary between research projects depending on the robotic platform configuration, mission objectives, experimental conditions, and selected technologies. The architecture is intended to accommodate different environments and configurations without requiring substantial redesign of the entire system.

##### 2.3.1.4 User–System Interactions

This preliminary description identifies where users interact with the robotic platform across its life cycle. It is based on the operational concepts and scenarios in this worksheet. The specific commands, information displays, alerts, and response procedures have not yet been defined and require stakeholder review.

| ID | User or Stakeholder | Interaction Context | User Action or Input | System Activity or Response | Related Concept or Scenario |
| ----- | ----- | ----- | ----- | ----- | ----- |
| UI-01 | Operator | Mission execution | Operates the platform during an experiment or mission. The specific commands and control method remain to be defined. | Executes robotic tasks using the selected centralized or decentralized control and coordination approach. | OC7; SCN-06, SCN-11–SCN-13 |
| UI-02 | Operator | Fleet monitoring | Monitors the mission and robot status. The status information presented to the operator remains to be defined. | Monitors robot health, battery status, communication connectivity, mission progress, and operational availability. | OC8; SCN-07 |
| UI-03 | Operator | Energy and charging management | Participates in charging or battery replacement activities as required. The operator’s specific role and any system prompts remain to be defined. | Supports monitoring of energy availability and coordination of charging resources, schedules, or battery replacement. | OC9; SCN-07 |
| UI-04 | Operator | Fleet deployment and reassignment | Participates in deployment or reassignment decisions. The decision authority and interaction method remain to be defined. | Supports assigning or reassigning available robots according to mission requirements, energy status, and resource availability. | OC10; SCN-07 |
| UI-05 | Operator and Engineer | Maintenance and fault management | Performs or supports troubleshooting, maintenance, and return-to-service activities. The diagnostic information and procedures remain to be defined. | Supports fault diagnosis and maintenance activities; the specific diagnostic and recovery functions remain to be defined. | OC11; SCN-08 |
| UI-06 | Engineer | Platform configuration and integration | Selects and configures platform components, and develops, adapts, or integrates software and hardware modules. | Provides the platform and component interfaces used for configuration and integration. The interface details remain to be defined. | OC2–OC4; SCN-02–SCN-03 |
| UI-07 | Engineer | System reconfiguration and upgrade | Changes hardware configurations, software components, fleet parameters, or deployment plans to address changing research requirements. | Supports reconfiguration and integration of updated capabilities. The specific procedures and constraints remain to be defined. | OC12; SCN-09 |
| UI-08 | Lab Advisor and Project Owner, with Engineer input | Research and requirement definition | Establishes research objectives and identifies required platform capabilities; Engineers assess existing capabilities and gaps. | The platform’s role in capturing or managing these inputs has not been defined. | OC1; SCN-01 |
| UI-09 | External Collaborator, where applicable | Collaborative development or integration | Participates in research collaboration, technology development, or system integration. The access and interaction arrangements remain to be defined. | Supports the relevant platform collaboration or integration activities; specific access and information-sharing functions remain to be defined. | Stakeholder ST5; SCN-03 |

#### 2.3.2 Identify Stakeholder Needs

The needs below are preliminary statements. Business Analysis references are retained as supplied; references to trade-space factors (e.g., Platform Ownership and Information Access, Cost-Effectiveness, Usability, Operational Safety, Adaptability) reflect supporting business-analysis considerations.

##### ST1 – Lab Advisor

| Need ID | Stakeholder Need | Traceability to Business Analysis |
| ----- | ----- | ----- |
| SN-ST1-01 | Achieve the laboratory’s main research goals through the robotic platform. | BO1, BO2 |
| SN-ST1-02 | Maintain technological readiness to explore new concepts. | FC6, LC8 |
| SN-ST1-03 | Support cross-disciplinary research through technology integration. | FC6 |
| SN-ST1-04 | Maintain ownership and control of the laboratory’s robotic hardware. | Platform Ownership and Information Access\* |
| SN-ST1-05 | Maintain access to the system’s Bill of Materials (BoM). | Platform Ownership and Information Access\* |
| SN-ST1-06 | Maintain access to the system’s source code and software. | Platform Ownership and Information Access\* |
| SN-ST1-07 | Maintain access to technical documentation and system information. | Platform Ownership and Information Access\* |
| SN-ST1-08 | Ensure research continuity across student cohorts through standardized platform architecture and documentation. | BO1, LC8, FC7 |
| SN-ST1-09 | Maintain identifiable versions of software and system configurations used in research experiments to support reproducibility. | FC7, FC10 |

##### ST2 – Project Owner

| Need ID | Stakeholder Need | Traceability to Business Analysis |
| ----- | ----- | ----- |
| SN-ST2-01 | Fulfil the defined research requirements. | BO1, BO2, OC1 |
| SN-ST2-02 | Reuse existing robotic hardware components across research projects. | BP1, FC1, FC2 |
| SN-ST2-03 | Reuse existing software components across research projects. | FC2, FC3 |
| SN-ST2-04 | Adapt the robotic platform to different research requirements. | FC1, FC2, Adaptability\* |
| SN-ST2-05 | Achieve cost-effective development and deployment of multiple robots within the available project budget. | BO2, Cost-Effectiveness\* |
| SN-ST2-06 | Track resource allocation and deployment metrics across active multi-robot experiments. | BO2, OC10 |
| SN-ST2-07 | Deploy and coordinate an initial fleet of at least 10 robotic platforms for multi-agent research activities. | BO2, FC3, FC4 |
| SN-ST2-08 | Require communication and information exchange among robotic units to support multi-robot coordination. | BO2, BP2, FC3, FC4, Section 3.3.2 |

##### ST3 – Engineer

| Need ID | Stakeholder Need | Traceability to Business Analysis |
| ----- | ----- | ----- |
| SN-ST3-01 | Easily integrate new sensor modules into the robotic platform. | BP3, FC5, FC6, OC4 |
| SN-ST3-02 | Easily integrate new actuator modules into the robotic platform. | BP3, FC5, FC6, OC4 |
| SN-ST3-03 | Access relevant robotic system measurements and operational data for research experimentation, behavioural implementation, and performance analysis. | BO1, BO2, FC10, OC7 |
| SN-ST3-04 | Support rapid prototyping and debugging of custom control algorithms on physical hardware. | FC3, OC3, OC5 |

##### ST4 – Operator

| Need ID | Stakeholder Need | Traceability to Business Analysis |
| ----- | ----- | ----- |
| SN-ST4-01 | Easily operate the robotic platform. | Usability\*, OC7, OC8 |
| SN-ST4-02 | Easily maintain the robotic platform. | FC7, OC11 |
| SN-ST4-03 | Ensure safe operation of the robotic platform and its associated equipment. | OC6, OC7, OC11, Operational Safety\* |
| SN-ST4-04 | Replace a depleted battery module with a compatible charged battery module to return the robot to operation without waiting for recharging. | FC8, OC9, OC11 |
| SN-ST4-05 | Receive real-time alerts for critical system faults and low-battery thresholds during operations. | OC8, OC9, Operational Safety\* |
| SN-ST4-06 | Operate the robotic platform in manual and automatic modes, using either individual robots or multiple robots. | OC7, OC8 |
| SN-ST4-07 | Operate robotic platforms with predictable and controllable movement to execute experimental tasks accurately and consistently. | BO2, OC7, SCN-06, SCN-11, SCN-12, SCN-13 |
| SN-ST4-08 | Conduct research experiments with sufficient continuous operating duration without frequent interruptions caused by battery depletion. | OC7, OC9 |

##### ST5 – External Collaborator

| Need ID | Stakeholder Need | Traceability to Business Analysis |
| ----- | ----- | ----- |
| SN-ST5-01 | Easily use the robotic platform when participating in collaborative activities. | FC6, OC4, OC6, OC7, Usability\* |

\*References to trade-space factors indicate supporting business-analysis considerations rather than established system capabilities. Stakeholder concerns that are not explicitly established by the Business Analysis remain stakeholder-derived and require confirmation during stakeholder review.

#### 2.3.3 Prioritize and Down-Select Stakeholder Needs

**Preliminary criteria:** Research relevance, operational importance, stakeholder importance, and long-term value.

* **P1 – High Priority:** A stakeholder need considered essential to achieving the primary research objectives or enabling the intended operation of the robotic platform.
* **P2 – Medium Priority:** A stakeholder need that provides important supporting value but is not considered essential to the initial realization of the platform.

Prioritization has been performed using the criteria above; actual exclusion or down-selection remains pending stakeholder confirmation. All needs are currently marked “Retain”.

| Need ID | Stakeholder Need | Priority | Decision |
| ----- | ----- | :---: | :---: |
| SN-ST1-01 | Achieve the laboratory’s main research goals. | P1 | Retain |
| SN-ST1-02 | Maintain technological readiness to explore new concepts. | P1 | Retain |
| SN-ST1-03 | Support cross-disciplinary research through technology integration. | P2 | Retain |
| SN-ST1-04 | Maintain ownership and control of laboratory robotic hardware. | P1 | Retain |
| SN-ST1-05 | Maintain access to the system’s BoM. | P2 | Retain |
| SN-ST1-06 | Maintain access to source code and software. | P1 | Retain |
| SN-ST1-07 | Maintain access to technical documentation. | P2 | Retain |
| SN-ST1-08 | Ensure research continuity across student cohorts through standardized platform architecture and documentation. | P1 | Retain |
| SN-ST1-09 | Maintain identifiable versions of software and system configurations used in research experiments to support reproducibility. | P1 | Retain |
| SN-ST2-01 | Fulfil the defined research requirements. | P1 | Retain |
| SN-ST2-02 | Reuse existing robotic hardware components across research projects. | P1 | Retain |
| SN-ST2-03 | Reuse existing software components across research projects. | P1 | Retain |
| SN-ST2-04 | Adapt the robotic platform to different research requirements. | P1 | Retain |
| SN-ST2-05 | Achieve cost-effective development and deployment of multiple robots within the available project budget. | P1 | Retain |
| SN-ST2-06 | Track resource allocation and deployment metrics across active multi-robot experiments. | P1 | Retain |
| SN-ST2-07 | Deploy and coordinate an initial fleet of at least 10 robotic platforms for multi-agent research activities. | P1 | Retain |
| SN-ST2-08 | Require communication and information exchange among robotic units to support multi-robot coordination. | P1 | Retain |
| SN-ST3-01 | Easily integrate new sensor modules into the robotic platform. | P1 | Retain |
| SN-ST3-02 | Easily integrate new actuator modules into the robotic platform. | P1 | Retain |
| SN-ST3-03 | Access relevant robotic system measurements and operational data for research experimentation, behavioural implementation, and performance analysis. | P1 | Retain |
| SN-ST3-04 | Support rapid prototyping and debugging of custom control algorithms on physical hardware. | P1 | Retain |
| SN-ST4-01 | Easily operate the robotic platform. | P1 | Retain |
| SN-ST4-02 | Easily maintain the robotic platform. | P1 | Retain |
| SN-ST4-03 | Ensure safe operation of the robotic platform and its associated equipment. | P1 | Retain |
| SN-ST4-04 | Replace a depleted battery module with a compatible charged battery module to return the robot to operation without waiting for recharging. | P1 | Retain |
| SN-ST4-05 | Receive real-time alerts for critical system faults and low-battery thresholds during operations. | P1 | Retain |
| SN-ST4-06 | Operate the robotic platform in manual and automatic modes, using either individual robots or multiple robots. | P1 | Retain |
| SN-ST4-07 | Operate robotic platforms with predictable and controllable movement to execute experimental tasks accurately and consistently. | P1 | Retain |
| SN-ST4-08 | Conduct research experiments with sufficient continuous operating duration without frequent interruptions caused by battery depletion. | P1 | Retain |
| SN-ST5-01 | Easily use the robotic platform when participating in collaborative activities. | P2 | Retain |

#### 2.3.4 Consolidated Stakeholder Needs

The needs below are grouped into higher-level stakeholder expectations for the current system scope. The grouping preserves traceability to the original needs.

| Consolidated Need ID | Consolidated Stakeholder Need | Original Need Traceability |
| ----- | ----- | ----- |
| DSN-01 | The robotic platform needs to support the laboratory’s research objectives in multi-agent robotic systems, including region sweeping, cooperative object transportation, cooperative robot mobility, and multi-agent navigation and localization. | SN-ST1-01, SN-ST2-01 |
| DSN-02 | The robotic platform needs to accommodate new concepts, emerging technologies, and cross-disciplinary research. | SN-ST1-02, SN-ST1-03 |
| DSN-03 | The laboratory needs to retain ownership and control of its robotic platforms and maintain access to their BoM, source code, software, and technical documentation. | SN-ST1-04, SN-ST1-05, SN-ST1-06, SN-ST1-07 |
| DSN-04 | The robotic platform needs to support reuse of existing hardware and software components across research projects. | SN-ST2-02, SN-ST2-03 |
| DSN-05 | The robotic platform needs to be adaptable to different research requirements without requiring substantial redesign. | SN-ST2-04 |
| DSN-06 | Development and deployment of multiple robots need to be cost-effective and remain within the available project budget. | SN-ST2-05 |
| DSN-07 | The robotic platform needs to support straightforward integration of new sensor and actuator modules. | SN-ST3-01, SN-ST3-02 |
| DSN-08 | The robotic platform needs to be easy for the operator to operate and maintain. | SN-ST4-01, SN-ST4-02 |
| DSN-09 | The robotic platform and its associated equipment need to support safe operation. | SN-ST4-03 |
| DSN-10 | The robotic platform needs to be easy for external collaborators to understand and use during collaborative activities. | SN-ST5-01 |
| DSN-11 | The robotic platform needs to provide communication and access to operational measurements and data to support multi-robot coordination, research experimentation, behavioural implementation, and performance analysis. | SN-ST3-03 |
| DSN-12 | The robotic platform needs to support replacement of depleted battery modules with compatible charged modules and return the affected robot to operational service without waiting for recharging. | SN-ST4-04 |
| DSN-13 | The robotic platform needs to support manual and automatic operation in single-robot and multi-robot configurations, including operation by one or multiple operators controlling individual robots or groups of robots as appropriate. | SN-ST4-06 |
| DSN-14 | The robotic platform needs to support the deployment and operation of an initial fleet of at least 10 robots. | SN-ST2-07 |
| DSN-15 | The robotic platform needs to support software version control and configuration management to ensure experiment reproducibility. | SN-ST1-09 |
| DSN-16 | The robotic platform needs to provide a standardized platform architecture and sufficient technical documentation to maintain research continuity across student cohorts and team transitions. | SN-ST1-08 |
| DSN-17 | The robotic platform needs to support tracking of resource allocation and deployment metrics across active multi-robot experiments. | SN-ST2-06 |
| DSN-18 | The robotic platform needs to support rapid prototyping and debugging of custom control algorithms on physical hardware. | SN-ST3-04 |
| DSN-19 | The robotic platform needs to provide real-time alerts for critical system faults and low-battery thresholds during operations. | SN-ST4-05 |
| DSN-20 | The robotic platform needs to incorporate emergency stop capabilities to halt motion immediately upon operator activation or safety trip. | SN-ST4-03 |
| DSN-21 | The robotic platform needs to operate safely in human-shared indoor environments during multi-robot experiments. | SN-ST4-03 |
| DSN-22 | The robotic platform needs to provide controllable and predictable movement to support accurate execution of robotic tasks and research experiments. | SN-ST4-07 |
| DSN-23 | The robotic platform needs to provide sufficient battery-powered operating duration to support continuous execution of research experiments. | SN-ST4-08 |
| DSN-24 | The robotic platform needs to support communication and information exchange among robotic units to enable multi-robot coordination. | SN-ST2-08 |

#### 2.3.5 Define Stakeholder Needs and Rationale

The consolidated stakeholder needs are further described below. The rationale explains why each need matters to the system objectives.

| Consolidated Need ID | Defined Stakeholder Need | Rationale | Original Need Traceability |
| ----- | ----- | ----- | ----- |
| DSN-01 | The robotic platform needs to support the laboratory’s research objectives in multi-agent robotic systems, including region sweeping, cooperative object transportation, cooperative robot mobility, and multi-agent navigation and localization. | The platform serves as a research foundation for investigating multi-agent coordination, robot-to-robot communication, decentralized control, cooperative manipulation and transportation, cooperative mobility, and multi-agent navigation and localization. | SN-ST1-01, SN-ST2-01 |
| DSN-02 | The robotic platform needs to accommodate new concepts, emerging technologies, and cross-disciplinary research. | Research activities may require exploring new technologies and integrating components from different engineering disciplines. | SN-ST1-02, SN-ST1-03 |
| DSN-03 | The laboratory needs to retain ownership and control of its robotic platforms and maintain access to their BoM, source code, software, and technical documentation. | Independent access to system information enables the laboratory to modify, maintain, troubleshoot, reproduce, and further develop its robotic platforms. | SN-ST1-04, SN-ST1-05, SN-ST1-06, SN-ST1-07 |
| DSN-04 | The robotic platform needs to support reuse of existing hardware and software components across research projects. | Reusing components can reduce duplicated development effort, procurement costs, and the time needed to establish new research platforms. | SN-ST2-02, SN-ST2-03 |
| DSN-05 | The robotic platform needs to be adaptable to different research requirements without requiring substantial redesign. | Research projects may require different robot configurations, sensors, actuators, and software capabilities. Adaptability allows the platform to accommodate these variations. | SN-ST2-04 |
| DSN-06 | Development and deployment of multiple robots need to be cost-effective and remain within the available project budget. | Multi-agent research requires multiple robotic platforms. Controlling per-robot and fleet costs is important to maximize the number of robots that can be developed and deployed within the available budget. | SN-ST2-05 |
| DSN-07 | The robotic platform needs to support straightforward integration of new sensor and actuator modules. | Research applications may require different sensing and actuation capabilities. Straightforward integration reduces engineering effort and supports hardware extensibility. | SN-ST3-01, SN-ST3-02 |
| DSN-08 | The robotic platform needs to be easy for the operator to operate and maintain. | Ease of operation and maintenance can reduce the learning effort and operational burden. These are separate concerns and may be treated separately when requirements are derived. | SN-ST4-01, SN-ST4-02 |
| DSN-09 | The robotic platform and its associated equipment need to support safe operation. | Personnel may interact with mobile robots, actuators, electrical systems, batteries, and charging equipment during experiments and maintenance. Safe operation is necessary to protect personnel and equipment. | SN-ST4-03 |
| DSN-10 | The robotic platform needs to be easy for external collaborators to understand and use during collaborative activities. | External collaborators may have different technical backgrounds and levels of familiarity with the platform. Ease of use facilitates collaboration, experimentation, and technology integration. | SN-ST5-01 |
| DSN-11 | The robotic platform needs to provide communication and access to operational measurements and data to support multi-robot coordination, research experimentation, behavioural implementation, and performance analysis. | Operational data enables researchers to investigate robot behaviour, develop and evaluate control algorithms, analyze system performance, and validate experimental results. | SN-ST3-03 |
| DSN-12 | The robotic platform needs to support replacement of depleted battery modules with compatible charged modules and return the affected robot to operational service without waiting for recharging. | Battery replacement allows depleted batteries to be recharged separately while robots return to operation using charged replacement batteries. This reduces interruptions to experimental activities and improves fleet energy availability. | SN-ST4-04 |
| DSN-13 | The robotic platform needs to support manual and automatic operation in single-robot and multi-robot configurations, including operation by one or multiple operators controlling individual robots or groups of robots as appropriate. | Flexible operational modes allow operators to switch between manual control for setup or intervention and automatic control for autonomous execution across different scale deployments. | SN-ST4-06 |
| DSN-14 | The robotic platform needs to support the deployment and operation of an initial fleet of at least 10 robots. | Multi-agent research requires multiple robotic platforms operating within a shared experimental environment. An initial fleet of at least 10 robots establishes the deployment capacity needed to conduct experiments involving multi-robot coordination, collective behaviours, and fleet management. | SN-ST2-07 |
| DSN-15 | The robotic platform needs to support software version control and configuration management to ensure experiment reproducibility. | Managing software and configuration versions is essential to reproduce experimental results, debug issues, and maintain baseline performance across iterations. | SN-ST1-09 |
| DSN-16 | The robotic platform needs to provide a standardized platform architecture and sufficient technical documentation to maintain research continuity across student cohorts and team transitions. | A standardized platform architecture and comprehensive documentation reduce knowledge loss, facilitate component reuse, simplify onboarding of new researchers, and support long-term maintainability and continuity of research activities. | SN-ST1-08 |
| DSN-17 | The robotic platform needs to support tracking of resource allocation and deployment metrics across active multi-robot experiments. | Tracking deployment and resource allocation metrics provides insights into fleet utilization and operational efficiency during multi-robot experiments. | SN-ST2-06 |
| DSN-18 | The robotic platform needs to support rapid prototyping and debugging of custom control algorithms on physical hardware. | Efficient algorithm prototyping and debugging capabilities accelerate development cycles and help validate theoretical algorithms on physical platforms. | SN-ST3-04 |
| DSN-19 | The robotic platform needs to provide real-time alerts for critical system faults and low-battery thresholds during operations. | Timely alerts notify operators of critical faults and power depletion, preventing hardware damage and ensuring operational safety during mission execution. | SN-ST4-05 |
| DSN-20 | The robotic platform needs to incorporate emergency stop capabilities to halt motion immediately upon operator activation or safety trip. | Immediate motion cutoff prevents physical collision, damage to hardware, and hazard to personnel during anomalous robot operation. | SN-ST4-03 |
| DSN-21 | The robotic platform needs to operate safely in human-shared indoor environments during multi-robot experiments. | Robots operating in proximity to human researchers and laboratory personnel require defined safety protocols and speed limits to avoid injury and damage. | SN-ST4-03 |
| DSN-22 | The robotic platform needs to provide controllable and predictable movement to support accurate execution of robotic tasks and research experiments. | Predictable and controllable movement is necessary to execute robotic tasks accurately and consistently. It supports repeatable experimental conditions and enables researchers to evaluate robot behaviour and control algorithms reliably. | SN-ST4-07 |
| DSN-23 | The robotic platform needs to provide sufficient battery-powered operating duration to support continuous execution of research experiments. | Sufficient operational endurance reduces interruptions caused by battery depletion and allows researchers to conduct experiments over the required mission duration. | SN-ST4-08 |
| DSN-24 | The robotic platform needs to support communication and information exchange among robotic units to enable multi-robot coordination. | Communication and information exchange enable robots to coordinate their activities, exchange relevant information, and perform distributed tasks during multi-agent research experiments. | SN-ST2-08 |

#### 2.3.6 Define Representative Scenarios

The scenarios describe how the robotic platform may be developed, integrated, deployed, operated, maintained, and evolved throughout its life cycle. They are based on the preliminary operational concepts OC1–OC12 and life-cycle concepts LC1–LC9 established in the Business Analysis Worksheet.

SCN-06, SCN-07, and SCN-11 to SCN-13 represent the primary multi-agent operational scenarios. These include region sweeping, fleet monitoring and energy management, cooperative object transportation, cooperative robot mobility, and multi-agent navigation and localization. The other scenarios describe supporting activities for developing, integrating, deploying, maintaining, and evolving the reusable robotic platform.

##### 2.3.6.1 Representative Scenario Identification

| Scenario ID | Scenario Name | Scenario Description | Related Operational Concept | Related Life-Cycle Concept |
| ----- | ----- | ----- | ----- | ----- |
| SCN-01 | Research Planning and Requirement Definition | The Lab Advisor and Project Owner define research objectives and identify required robotic platform capabilities. Engineers assess existing capabilities, identify technology gaps, and determine whether modules can be reused or new modules need to be developed. | OC1 – Requirement Definition | LC1 – Concept Development |
| SCN-02 | Robotic Platform Configuration and Development | Engineers configure a robotic platform for a research application by selecting and combining available hardware modules, sensors, actuators, controllers, and communication components. New hardware or software modules may be developed when existing components do not satisfy the research requirements. | OC2 – Platform Configuration; OC3 – Software Development and Integration | LC2 – System Development |
| SCN-03 | Hardware and Software Integration | Engineers integrate hardware modules, embedded systems, sensors, actuators, communication modules, and software components into a functional robotic platform. Integration may involve components developed by different personnel or external collaborators. | OC3 – Software Development and Integration; OC4 – System Integration | LC3 – Integration |
| SCN-04 | System Verification and Validation | The integrated robotic platform is tested to verify that its components and functions operate correctly and that the system satisfies defined requirements. Testing may include module, communication, and system integration testing, as well as experimental validation. | OC5 – System Verification and Validation | LC4 – Verification and Validation |
| SCN-05 | Robotic Platform Deployment | The robotic platform is configured and prepared for use in an experimental environment. Engineers install the platform, configure communication and supporting infrastructure, verify readiness, and make it available for research activities. | OC6 – Deployment | LC5 – Deployment |
| SCN-06 | Multi-Agent Mission Execution | Multiple robotic platforms are deployed to perform multi-agent research tasks, including region sweeping, cooperative object transportation, cooperative robot mobility, and multi-agent navigation and localization. Robots communicate, exchange relevant information, coordinate their activities, and perform distributed task execution. The mission may involve obstacles, restricted areas, and changes in the operating environment. During mission execution, relevant research data, including electrical, motor, motion-related, and robot-state measurements, are acquired, synchronized, recorded, stored, and made accessible for research evaluation, behavioural analysis, and algorithm performance assessment. | OC7 – Mission Execution | LC6 – Operation |
| SCN-07 | Fleet Monitoring and Energy Management | During mission execution, the system monitors robot availability, mission progress, communication status, and battery condition. A robot with insufficient energy may return for charging or battery replacement with a charged battery module, allowing it to return to operation promptly. Shared charging and battery replacement resources may require coordination, energy availability management, and task reassignment. | OC8 – Fleet Monitoring; OC9 – Energy and Charging Management; OC10 – Fleet Deployment and Reassignment | LC6 – Operation |
| SCN-08 | Maintenance and Fault Recovery | A robotic platform experiences a hardware fault, sensor malfunction, communication problem, or software failure. Engineers diagnose the fault, troubleshoot, repair or replace affected components, update software if needed, and verify that the platform can return to operation. | OC11 – Maintenance and Fault Management | LC7 – Maintenance |
| SCN-09 | Platform Reconfiguration and Upgrade | Research requirements change or new technologies become available. Engineers modify the platform configuration, replace or add hardware modules, update software, and integrate new capabilities while retaining reusable components where possible. | OC12 – System Reconfiguration | LC8 – Evolution and Upgrade |
| SCN-10 | System Retirement and Component Recovery | A robotic platform or component becomes obsolete or is no longer required. The laboratory evaluates whether hardware modules, software, documentation, and other resources can be reused before decommissioning the remaining components. | Not explicitly defined in the operational concept | LC9 – Retirement |
| SCN-11 | Cooperative Object Transportation | Multiple robots coordinate their movements, synchronize motion, and distribute physical loads to collaboratively transport a shared object. | OC7 – Mission Execution | LC6 – Operation |
| SCN-12 | Cooperative Robot Mobility | Multiple robots cooperate to assist one another in traversing challenging environments or difficult terrain. Assistance may involve coordinated movement or other forms of inter-robot support to overcome obstacles and terrain that would be difficult for an individual robot to traverse independently. | OC7 – Mission Execution | LC6 – Operation |
| SCN-13 | Multi-Agent Navigation and Localization | Multiple robots perform navigation and localization tasks while exchanging information and coordinating their activities. Information obtained from other robots may be used to improve individual or collective localization accuracy, navigation performance, and spatial awareness across the fleet. | OC7 – Mission Execution | LC6 – Operation |

##### 2.3.6.2 Scenario Coverage and Required Capability Identification

The following are capabilities to consider identifying from the scenarios. Cost-effectiveness and safety are stakeholder concerns and are not yet explicitly developed in this capability list.

| Scenario ID | Required Capabilities to Be Identified |
| ----- | ----- |
| SCN-01 | Research requirement definition, capability assessment, gap identification, and research planning. |
| SCN-02 | Modular hardware configuration, hardware and software development, component reuse, and platform customization. |
| SCN-03 | Standardized interfaces, hardware and software interoperability, communication integration, and system integration. |
| SCN-04 | Component testing, system testing, performance measurement, verification, and validation. |
| SCN-05 | Platform installation, configuration, communication setup, infrastructure preparation, and deployment readiness. |
| SCN-06 | Multi-robot communication, distributed coordination, task allocation, mission execution, obstacle handling, and relevant research data acquisition, synchronization, recording, and retrieval (incorporating FC10 and covering electrical, motor, motion, and system-state measurements across supported application domains). |
| SCN-07 | Fleet monitoring, robot status management, battery monitoring, battery replacement, battery availability management, charging coordination, resource allocation, and task reassignment. |
| SCN-08 | Fault detection, diagnostics, troubleshooting, component replacement, software maintenance, and recovery. |
| SCN-09 | Hardware and software reconfiguration, module replacement, technology integration, and system upgrades. |
| SCN-10 | System decommissioning, component recovery, resource reuse, and technical record retention. |
| SCN-11 | Multi-robot coordination, cooperative manipulation, object handling, motion synchronization, load distribution, and cooperative transportation. |
| SCN-12 | Cooperative mobility, inter-robot assistance, motion coordination, obstacle negotiation, and traversability assessment. |
| SCN-13 | Multi-agent localization, collaborative navigation, information sharing, position estimation, and distributed spatial awareness. |

##### 2.3.6.3 Scenario Coverage Summary

| Life-Cycle Concept | Covered Scenarios |
| ----- | ----- |
| LC1 – Concept Development | SCN-01 |
| LC2 – System Development | SCN-02 |
| LC3 – Integration | SCN-03 |
| LC4 – Verification and Validation | SCN-04 |
| LC5 – Deployment | SCN-05 |
| LC6 – Operation | SCN-06, SCN-07, SCN-11, SCN-12, SCN-13 |
| LC7 – Maintenance | SCN-08 |
| LC8 – Evolution and Upgrade | SCN-09 |
| LC9 – Retirement | SCN-10 |

#### 2.3.7 Stakeholder Requirements

##### 2.3.7.1 Stakeholder Requirements Definition

| Requirement ID | Stakeholder Requirement | Traceability | Priority |
| ----- | ----- | ----- | :---: |
| STR-01 | The robotic platform shall support research activities in multi-agent robotic systems, including region sweeping, cooperative object transportation, cooperative robot mobility, and multi-agent navigation and localization. | DSN-01 | P1 |
| STR-02 | The robotic platform shall allow its capabilities to be extended to accommodate new research concepts, emerging technologies, and cross-disciplinary applications. | DSN-02 | P1 |
| STR-03 | The robotic platform shall provide access to its complete bill of materials (BoM) including component specifications and supplier details. | DSN-03 | P1 |
| STR-04 | The robotic platform shall support the reuse of existing hardware and software components across different research projects. | DSN-04 | P1 |
| STR-05 | The robotic platform shall support modular hardware swap-outs without requiring structural modifications to the chassis. | DSN-05 | P1 |
| STR-06 | The total development and procurement cost of the initial operational system, including at least 10 robotic platforms and all required shared infrastructure and supporting equipment, shall not exceed 100,000 THB. | DSN-06 | P1 |
| STR-07 | The robotic platform shall provide standardized physical and electrical expansion interfaces for attaching additional sensor and actuator modules. Integration of a compatible sensor payload using these interfaces shall be achievable within 4 hours. | DSN-07 | P1 |
| STR-08 | The robotic platform shall provide a graphical user interface (GUI) to configure operational parameters of individual robots and fleet deployments. | DSN-08 | P1 |
| STR-09 | The robotic platform shall incorporate modular component mountings that allow hardware replacement using standard hand tools within 15 minutes. | DSN-08 | P1 |
| STR-10 | The robotic platform and charging equipment shall incorporate electrical overcurrent protection, thermal cutoff switches, and physical safety guards complying with laboratory safety standards. | DSN-09, DSN-21 | P1 |
| STR-11 | The robotic platform shall provide documented Application Programming Interfaces (APIs) and software SDKs for external collaborator integration. | DSN-10 | P2 |
| STR-12 | The robotic platform shall support wireless network communication among robotic units and between robotic units and the operator monitoring system throughout the designated laboratory deployment area during mission execution, with a minimum telemetry sampling frequency of 10 Hz per robot under defined operating conditions. | DSN-24 | P1 |
| STR-13 | The robotic platform shall support manual swap-out of depleted battery packs with charged replacements within 2 minutes without powering down onboard volatile storage. | DSN-12 | P1 |
| STR-14 | The robotic platform shall provide access to electrical bus voltage, total motor current draw (across all drive motors), wheel encoder counts, IMU motion data, and system health status values. | DSN-11 | P1 |
| STR-15 | The robotic platform shall record onboard operational telemetry to non-volatile log files formatted for offline analysis. | DSN-11 | P1 |
| STR-16 | The robotic platform shall broadcast heartbeats and state telemetry to enable central monitoring of individual and fleet operational status. | DSN-08, DSN-17 | P1 |
| STR-17 | The robotic platform shall monitor battery state-of-charge during mission execution and signal low-energy warnings when threshold limits are reached. | DSN-12, DSN-19 | P1 |
| STR-18 | The robotic platform shall perform automated self-diagnostics upon power-up to confirm operational readiness prior to mission deployment. | DSN-08 | P1 |
| STR-19 | The robotic platform shall support switching between manual teleoperation and autonomous control modes via remote operator command. | DSN-13 | P1 |
| STR-20 | The robotic platform architecture shall support simultaneous network connection and coordination of at least 10 active mobile robot units. | DSN-14 | P1 |
| STR-21 | The robotic platform shall support version-tagged software releases and configuration files to ensure experiment reproducibility across test runs. | DSN-15 | P1 |
| STR-22 | The robotic platform shall utilize standardized modular interfaces across mechanical, electrical, and software sub-domains. | DSN-16 | P1 |
| STR-23 | The robotic platform shall record fleet utilization metrics including active run time, idle time, and maintenance state history. | DSN-17 | P1 |
| STR-24 | The robotic platform shall provide runtime execution environments and diagnostic interfaces to support algorithm testing on physical hardware. | DSN-18 | P1 |
| STR-25 | The robotic platform shall emit visual or auditory alert notifications within 500 milliseconds of detecting a critical fault or low-battery threshold. | DSN-19 | P1 |
| STR-26 | The robotic platform source code and software build instructions shall be maintained in a centralized repository under open-access laboratory permissions. | DSN-03 | P1 |
| STR-27 | The robotic platform shall provide and maintain technical documentation covering hardware schematics, assembly guides, software architecture, and system maintenance procedures to support system development, maintenance, and knowledge transfer. | DSN-03, DSN-16 | P1 |
| STR-28 | The robotic platform GUI shall display individual robot status including position, battery level, communication link quality, and current mission state. | DSN-08, DSN-17 | P1 |
| STR-29 | The robotic platform shall incorporate hardware emergency stop buttons and software trip signals that disconnect motor power within 100 milliseconds of activation. | DSN-20 | P1 |
| STR-30 | The robotic platform shall support controlled robot movement with a maximum linear velocity of at least 0.5 m/s and waypoint positioning error not exceeding 10 cm under defined operating conditions. | DSN-22 | P1 |
| STR-31 | The robotic platform shall support continuous operation for at least 30 minutes on a fully charged battery pack under the defined representative operating conditions. | DSN-23 | P1 |
| STR-32 | The system shall allow multiple operators to simultaneously perform wireless manual teleoperation of their respective assigned robots. | DSN-13 | P1 |

### 2.4 System Constraints

| ID | Constraint | Description | Source |
| ----- | ----- | ----- | ----- |
| SC-01 | Organizational Governance | System design, development, and operational maintenance shall adhere to the administrative oversight and reporting frameworks of BRAIN Robotics Laboratory, IST, VISTEC. | Organizational context |
| SC-02 | Development Facility and Equipment Availability | System development, prototyping, and maintenance shall account for the available laboratory facilities and equipment, including bench power supplies, workbenches, computing infrastructure, FDM/SLA 3D printers, laser cutters, soldering stations, crimping tools, and associated assembly equipment. | Laboratory resources |
| SC-03 | Mechanical Fabrication Capabilities | Custom mechanical and structural components shall be designed for manufacturability using the laboratory's available in-house FDM/SLA 3D printers and CNC/laser cutters, including heat-set inserts and conventional fastening methods where appropriate, without requiring specialized external tooling. | Mechanical fabrication resources |
| SC-04 | Electronics Fabrication and Procurement | Custom printed circuit boards (PCBs) shall utilize standard 2-layer or 4-layer specifications compatible with rapid commercial PCB manufacturing services (e.g., JLCPCB), considering the manufacturing capabilities and lead times of the selected provider. | Electronics fabrication resources |
| SC-05 | Electrical Assembly and Integration | Electrical designs shall account for the available laboratory assembly capabilities, including soldering, wire termination, crimping, and electrical interconnection. | Electronics assembly resources |
| SC-06 | Total System Development Budget | The total development and procurement cost of the initial operational system, comprising at least 10 robotic platforms and all infrastructure and supporting equipment required for operation (such as charging stations, localization modules, and communication equipment), shall not exceed 100,000 THB. | Project budget |
| SC-07 | Operational Safety and Risk Assessment | Platform testing, integration, and multi-robot operations shall strictly comply with indoor laboratory safety guidelines (battery handling, RF spectrum usage, and personnel separation) and address electrical, thermal, mechanical, and lithium battery-related hazards identified through project risk assessments. | Laboratory safety & project risk assessment |

### 2.5 Critical Performance Measures

The following critical performance measures (CPMs) define quantifiable criteria for evaluating the robotic platform's performance and effectiveness against stakeholder expectations. Each measure is associated with relevant stakeholder requirements to maintain traceability between stakeholder needs, requirements, and system performance.

The target values establish the performance levels expected of the robotic platform. They provide a basis for evaluating technical achievement and assessing whether the platform meets the intended research and operational objectives.

| ID | Performance Area | Performance Metric | Target Value | Related Stakeholder Requirements |
| ----- | ----- | ----- | ----- | ----- |
| CPM-01 | Fleet Capacity | Maximum number of active robots operational simultaneously | ≥ 10 units | STR-20 |
| CPM-02 | Mobility | Maximum linear velocity and waypoint positioning accuracy | ≥ 0.5 m/s; ≤ 10 cm | STR-30 |
| CPM-03 | Operational Endurance | Continuous operation time per battery charge | ≥ 30 minutes | STR-31 |
| CPM-04 | Battery Maintenance | Time required to replace a depleted battery pack with a charged replacement | ≤ 2 minutes | STR-13 |
| CPM-05 | Data Acquisition and Communication | Telemetry sampling frequency, packet loss, and communication coverage | ≥ 10 Hz; 0% packet loss; coverage throughout the designated 30 m laboratory deployment area | STR-12 |
| CPM-06 | System Integration | Time required to integrate a new sensor payload into the robotic platform | ≤ 4 hours | STR-07 |
| CPM-07 | Maintainability | Time required to replace a hardware module | ≤ 15 minutes | STR-09 |

---

## Appendix A: ISO/IEC/IEEE 15288:2023 Tailored Conformance Assessment

### A.1 Tailoring Context (Clause 4.3 & Annex A)

In accordance with **ISO/IEC/IEEE 15288:2023 Clause 4.3 (Tailored conformance)** and **Annex A (Tailoring process, A.2.3)**, the Stakeholder Needs and Requirements Definition Process (Clause 6.4.2) is tailored for a **university research laboratory robotic prototype** (BRAIN Robotics Laboratory, IST, VISTEC):

* **Project scale & resources (A.2.3 a) 3, 7):** Small academic team operating under a 100,000 THB initial system budget (`SC-06`, `STR-06`) in an indoor research laboratory environment.
* **Critical properties (A.2.3 b):** Human-shared indoor safety and lithium battery handling (`SC-07`, `STR-10`, `STR-29`), multi-agent fleet capacity (`STR-20`), and modular extensibility (`STR-05`, `STR-07`, `STR-22`).
* **Tailoring decisions (A.2.3 d–e):** Formal requirements-management ALM software is replaced by version-controlled Markdown + GitHub Pages (`6.4.2.3 a) 3–4`); system-wide Critical Quality Characteristics (`QC-01`–`QC-11`) are consolidated in the SyRS (Section 4.2) to avoid cross-document duplication while retaining `CPM-01`–`CPM-07` in this worksheet.

### A.2 Process Outcomes Conformance Check (Clause 6.4.2.2)

| Outcome ID | ISO/IEC/IEEE 15288:2023 Clause 6.4.2.2 Outcome | Status | Evidence & Tailoring Notes |
| :---: | ----- | :---: | ----- |
| 6.4.2.2 a) | Stakeholders of the system are identified. | **Conformant** | Sections 2.1–2.2 identify `ST1`–`ST5`, life-cycle involvement, influence, and concerns. |
| 6.4.2.2 b) | Required characteristics, context of use of capabilities, operational concepts, and other life cycle concepts are defined. | **Conformant** | Sections 1.3.1, 2.3.1, and 2.3.6 define `OC1`–`OC12`, `LC1`–`LC9`, operating environments, `UI-01`–`UI-09`, and scenarios `SCN-01`–`SCN-13`. |
| 6.4.2.2 c) | Constraints on a system are identified. | **Conformant** | Section 2.4 defines unified `SC-01`–`SC-07`, synchronized identically with SyRS Section 4.1. |
| 6.4.2.2 d) | Stakeholder needs are defined. | **Conformant** | Sections 2.3.2–2.3.5 elicit raw `SN-*`, prioritize them, and consolidate `DSN-01`–`DSN-24` with rationale. |
| 6.4.2.2 e) | Prioritised stakeholder needs are transformed into stakeholder requirements. | **Conformant** | Section 2.3.7 defines `STR-01`–`STR-32` (`P1`/`P2`), including restored budget requirement `STR-06` (Rev 2.3). |
| 6.4.2.2 f) | Critical performance measures and quality characteristics are defined. | **Tailored Conformant** | `CPM-01`–`CPM-07` are defined in Section 2.5; detailed `QC-01`–`QC-11` are maintained in SyRS Section 4.2 to avoid duplication. *(Review note: verify `CPM-05` 0% wireless packet-loss target during stakeholder review.)* |
| 6.4.2.2 g) | Stakeholder agreement that their needs and expectations are reflected adequately in the requirements is achieved. | **Pending** | Document is currently a **Working Draft**; formal stakeholder review and baseline sign-off (`ST1`–`ST4`) remain pending. |
| 6.4.2.2 h) | Enabling systems or services needed for stakeholder needs and requirements are available. | **Tailored Conformant** | Lightweight Git/Markdown repository and GitHub Pages web/PDF suite serve as enabling tools. |
| 6.4.2.2 i) | Traceability of stakeholder requirements to stakeholders and their needs is established. | **Conformant** | Complete traceability maintained from `BA` → `SN-*` → `DSN-01`–`DSN-24` → `STR-01`–`STR-32` → `CPM-01`–`CPM-07`. |

### A.3 Conformance Summary & Remaining Actions

* **Overall Status:** **Tailored Conformant on Technical Outcomes (a–f, h–i); Pending Outcome (g) Stakeholder Agreement.**

**Remaining actions to baseline:**

1. Conduct stakeholder review with `ST1`–`ST4` to confirm prioritization/down-selection (Section 2.3.3) and approve `STR-01`–`STR-32`.
2. Confirm whether `CPM-05` (`0% packet loss`) should be relaxed to a realistic RF target (e.g., ≥ 99% live telemetry delivery with 100% onboard non-volatile log retention).

---

**End of Stakeholder Needs and Requirements Definition Process Worksheet — Revision 2.3**

