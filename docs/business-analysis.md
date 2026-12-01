# Business Analysis Process Worksheet

**System:** Mobile Robot Platform for Multi-Agent Robotic System Research  
**Organization:** BRAIN Robotics Laboratory, School of Information Science and Technology (IST), VISTEC  
**Document Status:** Working Draft  
**Revision:** 2.3

---

## 1. Purpose

The purpose of the Business Analysis Process is to identify and define organizational business or mission problems, establish the problem and opportunity space, characterize the solution space, and evaluate alternative solution classes.

The process examines the organization's objectives, existing capabilities, limitations, and capability gaps. It then identifies potential approaches for addressing the problems and selects a preferred solution class based on its expected suitability for the organization's research and development needs.

This worksheet focuses on business analysis and the selection of a preferred solution class. Detailed requirements, system architecture, technology selection, and implementation design are addressed in subsequent system definition and design activities.

## 2. Outcomes

The expected outcomes of this process are:

1. **Problem Space Defined:** Organizational objectives, business or mission problems, existing limitations, and capability gaps are identified and documented.
2. **Opportunity Space Defined:** Opportunities for improving organizational capabilities and addressing the identified problems are established.
3. **Solution Space Characterized:** Preliminary operational and life-cycle concepts are described, and the characteristics of potential solution approaches are identified.
4. **Alternative Solution Classes Identified:** Distinct, feasible approaches for addressing the identified problems are established.
5. **Alternative Solutions Evaluated:** Candidate solution classes are compared using relevant evaluation factors, including their capabilities, limitations, implementation effort, and trade-offs.
6. **Preferred Solution Class Selected:** A preferred approach is selected based on its alignment with organizational needs and its expected ability to support current and future research activities.

## 3. Activities

### 3.1 Review and Identify Problems in the Context of Organizational Business or Mission

Review the organization's business objectives and mission to identify existing problems, limitations, and capability gaps that affect its ability to achieve those objectives.

#### 3.1.1 Organizational Business Objectives

The organization's primary business objectives are:

| ID | Business Objective | Description |
| ----- | ----- | ----- |
| BO1 | Develop Robotic Hardware Platforms | Design and develop robotic hardware platforms to support research activities, experimentation, and experimental validation. |
| BO2 | Explore Multi-Agent Robotic Systems | Conduct research and develop technologies related to multi-agent robotic systems, including distributed coordination, robot-to-robot communication, decentralized control, cooperative object transportation, cooperative robot mobility, and multi-agent navigation and localization. |

#### 3.1.2 Identified Organizational Problems

Based on the organizational objectives, the following problems have been identified:

| ID | Problem Statement | Description |
| ----- | ----- | ----- |
| BP1 | Project-Specific Hardware Architecture | Robotic hardware platforms are typically designed for individual research projects. Consequently, adapting or modifying an existing platform for new tasks or research objectives can require substantial redesign and development effort. |
| BP2 | Complexity of Multi-Agent Robotic Systems | Developing, deploying, and maintaining multi-agent robotic systems involves considerable complexity, particularly in communication, distributed coordination, decentralized control, and system integration. |
| BP3 | Difficulty in Technology Integration | Integrating newly developed technologies, hardware components, and software modules into existing robotic platforms is challenging because of differences in interfaces, architectures, and communication protocols. |

#### 3.1.3 Existing System Limitations and Capability Gaps

The identified problems indicate limitations in the organization's current development and research capabilities.

| Problem ID | Existing System Limitation | Capability Gap |
| ----- | ----- | ----- |
| BP1 | Hardware platforms are designed around individual project requirements, with limited provision for reuse or reconfiguration. | Lack of modularity, reconfigurability, and hardware reusability across projects. |
| BP2 | Multi-agent systems require substantial project-specific effort to develop, deploy, coordinate, monitor, and maintain, as well as to support cooperative robotic applications and acquire research-oriented operational measurements. Fleet-level activities such as battery monitoring, charging coordination, and robot availability management may also require additional project-specific effort. | Lack of reusable and standardized mechanisms for distributed coordination, robot-to-robot communication, fleet deployment, energy management, operational monitoring, cooperative robotic application execution, and research data acquisition. |
| BP3 | New technologies and components require substantial integration effort because their interfaces and architectures may differ. | Lack of standardized interfaces, modular software architecture, and interoperability mechanisms. |

**Summary**

The organization needs to move beyond isolated, project-specific robotic development toward a reusable, modular, and extensible development approach. This approach should support both individual robotic platforms and multi-agent robotic research while making it easier to integrate new technologies and capabilities.

### 3.2 Define the Problem or Opportunity Space

Analyze the identified problems in the context of relevant factors that influence potential solutions. Consider the capabilities required by the organization, the limitations of current approaches, and opportunities to improve development efficiency, system quality, and operational effectiveness.

#### 3.2.1 Problem Analysis

The three identified problems are related. Limitations in hardware reuse can increase integration effort, while the complexity of multi-agent systems creates additional demands on software architecture, communication, coordination, and system management.

##### BP1: Project-Specific Hardware Architecture

**Current Situation**

Robotic hardware platforms are generally developed to satisfy the requirements of individual research projects. Hardware configurations, electrical interfaces, mechanical structures, and embedded software may be tightly coupled to particular applications.

**Impact**

* Hardware components cannot be easily reused across different projects.
* Modifications for new research requirements may require substantial engineering effort.
* Development time and cost can increase when starting new projects.
* Maintaining multiple hardware configurations can become difficult.

**Opportunity**

Establish a modular and reusable robotic hardware approach that supports component replacement, platform reconfiguration, and adaptation to different robotic applications.

##### BP2: Complexity of Multi-Agent Robotic Systems

**Current Situation**

Multi-agent robotic systems require multiple robots to communicate, coordinate, exchange information, and execute distributed tasks. Developing these systems involves managing distributed computation, communication constraints, agent coordination, and individual robot behaviors.

**Impact**

* Software development, integration, and debugging become more complex.
* Deploying and managing multiple robots can require substantial effort.
* Communication constraints can affect coordination reliability and system scalability.
* System maintenance becomes more complicated as the number of robots and their interactions increase.
* Monitoring battery status, planning charging schedules, and maintaining sufficient robot availability can become difficult as fleet size increases.
* Supporting diverse cooperative robotic applications (such as region sweeping, cooperative object transportation, cooperative robot mobility, and multi-agent navigation and localization) requires tailored coordination mechanisms, while capturing high-quality operational measurements for research validation can be challenging without dedicated data acquisition capabilities.

**Opportunity**

Establish reusable multi-agent and fleet-management capabilities that provide common mechanisms for robot-to-robot communication, distributed coordination, task allocation, operational monitoring, and system management. These capabilities should also support battery-status monitoring, charging-resource allocation, robot availability management, cooperative robotic applications, and research-oriented operational data acquisition, synchronization, recording, and retrieval. The approach should accommodate different coordination strategies and communication technologies as research needs evolve.

##### BP3: Difficulty in Technology Integration

**Current Situation**

New sensors, actuators, controllers, communication modules, and software components are continually introduced into robotic research projects. Differences in hardware interfaces, software architectures, and communication protocols can make integration into existing platforms challenging.

**Impact**

* Integration requires project-specific engineering effort.
* Existing systems may need substantial modification to accommodate new components.
* New technologies cannot be evaluated easily using existing platforms.
* Development and experimental validation can be delayed by integration work.

**Opportunity**

Establish modular system structures and standardized hardware and software interfaces to facilitate technology integration, interoperability, and component-level validation.

#### 3.2.2 Relevant Trade-Space Factors

The following factors should be considered when characterizing the problem and evaluating potential solution classes. These factors inform the characterization of the solution space. Selected factors are subsequently used as explicit evaluation criteria when comparing alternative solution classes.

| Trade-Space Factor | Description | Related Problem |
| ----- | ----- | ----- |
| Modularity | Ability to replace, modify, or add hardware and software components independently. | BP1, BP3 |
| Reusability | Ability to reuse hardware and software components across different projects. | BP1, BP3 |
| Scalability | Ability to expand system capabilities, including the number of robots, without an impractical increase in development and operational complexity. | BP2 |
| Interoperability | Ability of different hardware and software components to exchange information and operate together. | BP2, BP3 |
| Maintainability | Ability to troubleshoot, update, repair, and maintain the system efficiently. | BP1, BP2, BP3 |
| Adaptability | Ability to modify the system to satisfy changing research or mission requirements. | BP1, BP3 |
| Communication Reliability | Ability to maintain effective information exchange between robots under relevant operating conditions. | BP2 |
| Development Efficiency | Ability to reduce engineering effort, development time, and integration complexity. | BP1, BP2, BP3 |
| Extensibility | Ability to incorporate new technologies and capabilities without redesigning the entire system. | BP1, BP3 |
| Energy Availability | Ability to maintain sufficient charged-battery capacity and energy resources to support planned robot operations. | BP2 |
| Fleet Manageability | Ability to monitor, configure, deploy, and coordinate multiple robots and shared resources as a fleet. | BP2 |
| Operational Effectiveness | Ability of the resulting robotic system to perform its intended research or mission activities reliably and efficiently. | BP1, BP2, BP3 |
| Research Data Accessibility | Ability to record, synchronize, retrieve, and access experimental data and operational measurements for research analysis. | BP2 |
| Operational Safety | Ability to ensure safe operation for humans, robots, and environment during experimental validation and mission execution. | BP1, BP2 |
| Cost-Effectiveness | Ability to optimize development, maintenance, and operational expenses across the platform life-cycle. | BP1, BP2, BP3 |
| Usability | Ease with which researchers can configure, program, deploy, and operate the robotic platforms and multi-agent systems. | BP1, BP2, BP3 |
| Platform Ownership and Information Access | Degree of control over platform design, lower-level software, telemetry, data access, and technological independence. | BP1, BP3 |

#### 3.2.3 Desired Future Capabilities

Based on the identified problems and opportunities, the organization should aim to establish the following capabilities.

| ID | Desired Capability | Description | Addresses |
| ----- | ----- | ----- | ----- |
| FC1 | Modular Robotic Hardware | Hardware architecture that allows components to be replaced, upgraded, and reconfigured. | BP1, BP3 |
| FC2 | Reusable Robotic Platform | Common hardware and software components that can support multiple research projects. | BP1 |
| FC3 | Distributed Multi-Agent Framework | Reusable software capabilities supporting distributed robot coordination and decentralized decision-making. | BP2 |
| FC4 | Scalable Communication Architecture | Communication architecture supporting robot-to-robot information exchange and expansion of the robot network. | BP2 |
| FC5 | Standardized Interfaces | Standardized interfaces between hardware modules, software components, and communication systems. | BP1, BP2, BP3 |
| FC6 | Technology Integration Capability | Modular integration mechanisms and processes that facilitate the integration and validation of new technologies. | BP3 |
| FC7 | System Life-Cycle Management | Processes and supporting tools for system development, integration, deployment, operation, maintenance, and upgrade. | BP1, BP2, BP3 |
| FC8 | Fleet Deployment and Energy Management | Capabilities for preparing and deploying multiple robots, managing charging resources and schedules, monitoring battery status, replacing depleted batteries with charged batteries to support continuous experimental activities, and maintaining sufficient energy availability for planned operations. | BP2 |
| FC9 | Fleet Monitoring and Management | Capabilities for monitoring robot health, mission progress, operational availability, communication status, faults, and shared fleet resources to support coordinated fleet-level operation. | BP2 |
| FC10 | Research Data Acquisition and Management | Capabilities for acquiring, synchronizing, logging, storing, and retrieving operational measurements, sensor telemetry, and system states to support experimental validation and research analysis. | BP2 |

#### 3.2.4 Opportunity Statement

The organization has an opportunity to establish a modular, reusable, and extensible robotic development architecture that integrates robotic hardware, reusable software, multi-agent capabilities, research data acquisition and management, and fleet-level deployment and energy-management functions.

Such an approach is expected to reduce project-specific development effort, simplify the development and maintenance of multi-agent robotic systems, and facilitate the integration of emerging technologies.

Ultimately, this approach should improve research and development efficiency and enable the organization to respond more effectively to evolving research requirements.

### 3.3 Characterize the Solution Space

Characterize how potential solutions could be developed, integrated, deployed, operated, maintained, and evolved. This activity establishes a preliminary understanding of the solution space without committing to specific technologies or detailed implementation designs.

The characterization is intended to show how candidate approaches could address the organizational problems BP1–BP3 and support the desired future capabilities FC1–FC10.

#### 3.3.1 Preliminary Operational Concept (CONOPS)

The preliminary operational concept describes how the organization could develop and use a reusable robotic development capability to support different research projects, including individual robotic platforms and multi-agent robotic systems.

The concept includes both robot-level and fleet-level activities. In addition to controlling individual robots, the organization needs to determine which robots are available for a mission, monitor their condition and energy status, and manage shared resources such as charging stations.

The concept includes the following operational activities:

| ID | Operational Activity | Description |
| ----- | ----- | ----- |
| OC1 | Requirement Definition | Identify research objectives, mission requirements, and the robotic capabilities required for a project. |
| OC2 | Platform Configuration | Select and configure reusable hardware modules and platform components according to project requirements. |
| OC3 | Software Development and Integration | Develop, adapt, or reuse software components, control algorithms, and communication capabilities. |
| OC4 | System Integration | Integrate hardware and software components through defined interfaces. |
| OC5 | System Verification and Validation | Verify component and system functionality and validate whether the integrated platform satisfies project requirements. |
| OC6 | Deployment | Prepare and deploy individual robots or multi-agent robotic systems in the target operating environment. |
| OC7 | Mission Execution | Execute robotic tasks across supported application domains (including region sweeping, cooperative object transportation, cooperative robot mobility, and multi-agent navigation and localization) using appropriate centralized or decentralized control and coordination mechanisms while acquiring and recording relevant operational measurements and system-state data for research evaluation. |
| OC8 | Fleet Monitoring | Monitor robot health, battery status, communication connectivity, mission progress, and operational availability across the fleet. |
| OC9 | Energy and Charging Management | Estimate fleet energy availability, assign robots to available charging resources, manage charging schedules, and identify robots that need charging or battery replacement. |
| OC10 | Fleet Deployment and Reassignment | Select and deploy available robots according to mission requirements, energy status, and resource availability; reassign robots when operational conditions change. |
| OC11 | Maintenance and Fault Management | Diagnose faults, coordinate maintenance, and return robots to service after repair, component replacement, battery replacement, or charging. |
| OC12 | System Reconfiguration | Reconfigure hardware, software, fleet parameters, or deployment plans to support new research objectives or changing mission requirements. |

#### 3.3.2 Operational Scenario

Consider a research project in which multiple robots are required to execute a multi-agent application, such as region sweeping, cooperative object transportation, cooperative robot mobility, or multi-agent navigation and localization.

The organization could use the proposed development approach as follows:

The following sequence uses region sweeping as a representative application. The same general workflow can be adapted to the other cooperative robotic applications according to their specific mission requirements.

1. Define the mission requirements and the capabilities needed for the region-sweeping task.
2. Configure multiple robotic platforms using reusable hardware modules.
3. Integrate the required sensors, actuators, and embedded controllers.
4. Develop or configure the multi-agent software to support robot-to-robot communication.
5. Configure the coordination and task-allocation mechanisms for the mission.
6. Deploy the robots in the target environment.
7. Execute the region-sweeping mission using the selected coordination approach.
8. Monitor robot performance, communication connectivity, mission progress, and battery status across the fleet.
9. Acquire, synchronize, and record sensor telemetry, state estimates, and operational measurements for research evaluation.
10. When a robot's available energy approaches a defined operational threshold, determine whether it should return to a charging point, pause for charging, or have its battery replaced.
11. Allocate available charging ports or battery-swapping resources according to robot priority, battery condition, and mission requirements.
12. Update fleet availability and reassign mission tasks when a robot becomes unavailable for charging or maintenance.
13. Modify platform configurations, deployment plans, or software algorithms based on experimental results.

For example, a fleet of 10 robots does not necessarily require 10 independent chargers. The organization could use individual chargers, a multi-port charging station, a smaller number of shared chargers with scheduled charging, or a battery-swapping arrangement. The appropriate option depends on battery chemistry and capacity, charging time, mission duration, required fleet availability, electrical infrastructure, and safety constraints.

Each robot should provide relevant battery and health information to the fleet-management capability. Depending on the battery and BMS, this may include state of charge (SoC), voltage, current, temperature, charging state, state of health (SoH), and fault indications. The fleet-level system can use this information to estimate robot availability, identify low-battery conditions, schedule charging, and plan mission assignments.

Following the experiment, suitable hardware and software components can be retained and reused in other research projects. The components or configurations that are not suitable can be modified or replaced without requiring the entire system to be redesigned.

#### 3.3.3 Preliminary Life-Cycle Concepts

The proposed solution should support the following life-cycle stages:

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

#### 3.3.4 Solution Space Characterization

The solution space can be characterized through three complementary capability areas. These areas describe the main technical capabilities that a potential solution may need to provide. They are not mutually exclusive alternatives; a complete solution may combine all three.

| Solution Class | Description | Main Focus |
| ----- | ----- | ----- |
| SLC-1: Modular Robotic Hardware Platform | Reusable and configurable hardware modules that can support different robotic applications. | Hardware modularity and reusability (primarily BP1). |
| SLC-2: Multi-Agent Robotic Framework | Reusable software and communication capabilities that simplify the development, deployment, monitoring, and maintenance of multi-agent systems. This capability area may include fleet-level status reporting, robot availability management, coordination of shared resources such as charging stations, and research-oriented operational data acquisition and management. | Distributed coordination, fleet management, and scalability (primarily BP2). |
| SLC-3: Integrated Robotic Development Ecosystem | An integrated development approach connecting modular hardware, reusable software, standardized interfaces, research data acquisition and management, and fleet-level capabilities to facilitate system integration, technology adoption, deployment, and operation. | System integration and interoperability across BP1, BP2, and BP3. |

#### 3.3.5 Preliminary Solution Characteristics

The three capability areas can be qualitatively characterized as follows. These ratings indicate the expected contribution of each area when considered independently; they are not a comparative evaluation of complete alternative solutions.

| Characteristic | SLC-1: Modular Hardware | SLC-2: Multi-Agent Framework | SLC-3: Integrated Ecosystem |
| ----- | :---: | :---: | :---: |
| Hardware Modularity | High | Low | High |
| Software Reusability | Medium | High | High |
| Multi-Agent Support | Low | High | High |
| Scalability | Medium | High | High |
| Technology Integration | Medium | Medium | High |
| Interoperability | Medium | High | High |
| System Maintainability | High | Medium | High |
| Fleet Monitoring and Management | Low | High | High |
| Deployment and Energy Management | Low | Medium | High |
| Research Data Acquisition and Management | Low | High | High |
| Adaptability | High | High | High |

*Note: These are preliminary qualitative assessments. The actual characteristics will depend on the architecture, interfaces, technologies, and implementation choices selected during subsequent system definition and design.*

#### 3.3.6 Relationship to Organizational Problems

The following matrix indicates the primary relationship between the solution-space capability areas and the organizational problems.

| Organizational Problem | SLC-1: Modular Hardware | SLC-2: Multi-Agent Framework | SLC-3: Integrated Ecosystem |
| ----- | :---: | :---: | :---: |
| BP1: Project-Specific Hardware Architecture | ✓ | — | ✓ |
| BP2: Complexity of Multi-Agent Robotic Systems | — | ✓ | ✓ |
| BP3: Difficulty in Technology Integration | ✓ | ✓ | ✓ |

The integrated ecosystem (SLC-3) is intended to connect the hardware and multi-agent capability areas through common interfaces and integration mechanisms. The three capability areas therefore provide a way to characterize what a solution may need to include; the alternative solution classes in the next activity describe different approaches the organization could adopt.

### 3.4 Evaluate Alternative Solution Classes

Identify and evaluate distinct approaches that the organization could adopt to address the organizational problems. The alternatives should represent meaningfully different organizational or architectural approaches, rather than individual technical components that could be combined within a single solution.

The alternatives are evaluated in terms of their ability to address BP1–BP3, support FC1–FC10, and satisfy the preliminary operational and life-cycle concepts.

#### 3.4.1 Alternative Solution Classes

The following four alternative solution classes represent different approaches to developing or obtaining the robotic capabilities required by the organization.

| ID | Alternative Solution Class | Description | Problems Addressed |
| ----- | ----- | ----- | ----- |
| ASC1 | Project-Specific Development | Continue developing dedicated robotic hardware and software systems for each research project according to its specific requirements. | BP1, BP2, BP3 |
| ASC2 | Standardized Robotic Platform | Establish a common robotic hardware and software platform that provides predefined capabilities, configurations, and interfaces for different research applications. | BP1, BP2, BP3 |
| ASC3 | Modular and Extensible Robotic Architecture | Establish a modular architecture in which hardware and software components can be independently selected, replaced, extended, and integrated. The architecture includes reusable multi-agent software, extensible communication and coordination mechanisms, research data acquisition and management capabilities, and fleet-level capabilities for deployment, battery monitoring, charging-resource management, and operational-status monitoring. | BP1, BP2, BP3 |
| ASC4 | Commercial Platform Adoption | Adopt existing commercial robotic platforms and development frameworks, customizing or extending them to satisfy research requirements where possible. | BP1, BP2, BP3 |

**Distinction between ASC2 and ASC3**

ASC2 emphasizes a common platform with predefined capabilities and configurations. This can improve consistency and reuse but may constrain projects that require substantially different system configurations.

ASC3 emphasizes modularity and extensibility. It establishes common interfaces and reusable components while allowing projects to select, replace, or extend components and capabilities according to their requirements. ASC3 therefore aims to balance standardization with research flexibility.

#### 3.4.2 Evaluation Factors and Comparative Assessment

The alternative solution classes are evaluated against the following factors:

| Evaluation Factor | Description |
| ----- | ----- |
| Hardware Reusability | Ability to reuse hardware components across different research projects. |
| Software Reusability | Ability to reuse software components, frameworks, and libraries across different applications. |
| Modularity | Ability to replace, modify, or extend system components independently. |
| Scalability | Ability to accommodate increasing system complexity and additional robots. |
| Technology Integration | Ability to integrate new hardware, software, and technologies into existing systems. |
| Multi-Agent Support | Ability to support robot-to-robot communication, distributed coordination, and decentralized control. |
| Fleet Deployment and Energy Management | Ability to deploy multiple robots and manage charging resources, battery status, and fleet energy availability. |
| Fleet Monitoring and Management | Ability to monitor robot health, mission progress, operational availability, communication status, and faults across the fleet. |
| Research Data Acquisition and Management | Ability to acquire, synchronize, record, store, and retrieve operational measurements and telemetry for experimental validation. |
| Development Flexibility | Ability to accommodate different research requirements and application-specific configurations. |
| Initial Development Effort | Engineering effort required to establish and implement the solution. |

**Rating criteria for capability factors**

* **High (H):** Strong expected capability.
* **Medium (M):** Moderate capability, or capability that depends substantially on implementation.
* **Low (L):** Limited expected capability.

For **Initial Development Effort**, the rating describes the amount of effort rather than the strength of a capability:

* **High (H):** High initial engineering effort; less favorable.
* **Medium (M):** Moderate initial engineering effort.
* **Low (L):** Low initial engineering effort; more favorable.

The following table provides a preliminary qualitative comparison:

| Evaluation Factor | ASC1: Project-Specific | ASC2: Standardized Platform | ASC3: Modular Architecture | ASC4: Commercial Platform |
| ----- | :---: | :---: | :---: | :---: |
| Hardware Reusability | L | H | H | H |
| Software Reusability | L | H | H | M |
| Modularity | L | M | H | M |
| Scalability | L | M | H | M |
| Technology Integration | L | M | H | M |
| Multi-Agent Support | M | M | H | M |
| Fleet Deployment and Energy Management | L | M | H | M |
| Fleet Monitoring and Management | L | M | H | M |
| Research Data Acquisition and Management | L | M | H | L |
| Development Flexibility | H | M | H | L |
| Initial Development Effort | L | H | H | L |

*Note: These ratings are preliminary judgments based on the general characteristics of each approach. Actual results will depend on the selected technologies, implementation strategy, available resources, and project requirements. The initial development effort rating concerns the effort required to establish the approach; it does not represent total life-cycle cost or effort.*

#### 3.4.3 Key Characteristics and Trade-Offs

**ASC1: Project-Specific Development**

* **Advantages:** Provides substantial freedom to optimize each robotic system for its specific research requirements. Initial development can be limited to the needs of an individual project.
* **Limitations:** Hardware and software are less likely to be reusable across projects. Similar capabilities may be developed repeatedly, and system architectures may become inconsistent.
* **Trade-off:** Offers high project-level customization and potentially low initial organizational investment, but may lead to duplicated engineering effort and higher cumulative development and maintenance costs.

**ASC2: Standardized Robotic Platform**

* **Advantages:** Provides common hardware and software infrastructure, improves consistency, and reduces duplicated development across projects.
* **Limitations:** Predefined capabilities and configurations may restrict customization when research projects have substantially different requirements.
* **Trade-off:** Improves standardization and reuse at the expense of some application-specific flexibility.

**ASC3: Modular and Extensible Robotic Architecture**

* **Advantages:** Supports component-level reuse, flexible system configuration, technology integration, and system expansion. Reusable software and communication modules can support multi-agent coordination, fleet monitoring, deployment management, research data acquisition, and energy-management workflows such as charging schedules and battery-status monitoring.
* **Limitations:** Requires careful architectural design, interface definition, compatibility management, and coordination between hardware, software, communication, and fleet-management capabilities. Charging infrastructure and battery-management procedures also require appropriate capacity planning and safety considerations.
* **Trade-off:** Requires greater initial architectural and integration effort in exchange for long-term adaptability, extensibility, fleet-level visibility, and reuse.

**ASC4: Commercial Platform Adoption**

* **Advantages:** Provides access to existing technologies and mature development frameworks, potentially reducing initial development effort and accelerating prototyping.
* **Limitations:** May introduce vendor dependency, licensing costs, customization constraints, and compatibility limitations. Access to lower-level interfaces or internal platform components may also be restricted.
* **Trade-off:** Provides faster access to existing capabilities at the expense of some technological independence and customization flexibility.

#### 3.4.4 Selection of Preferred Alternative Solution

Based on the preliminary comparative assessment and trade-offs, ASC3 is selected as the preferred alternative solution class.

| ID | Alternative Solution Class | Selection | Justification |
| ----- | ----- | ----- | ----- |
| ASC1 | Project-Specific Development | Not Preferred | Maintains a project-oriented development approach, with limited reuse and potential duplication of engineering effort across projects. |
| ASC2 | Standardized Robotic Platform | Not Preferred | Improves consistency and reuse but may constrain flexibility when research projects require substantially different hardware, software, or multi-agent configurations. |
| ASC3 | Modular and Extensible Robotic Architecture | **Preferred** | Provides a balance of reusability, modularity, scalability, technology integration, and flexibility while supporting individual robotic platforms, multi-agent applications, research data acquisition, and fleet-level management. |
| ASC4 | Commercial Platform Adoption | Alternative Option | May reduce initial development effort and accelerate prototyping, but can introduce vendor dependency and limitations in customization and research flexibility. |

#### 3.4.5 Selection Rationale

ASC3 is selected because it provides a flexible architectural approach that can accommodate different robotic hardware and software configurations while retaining common interfaces and reusable components.

The selection is supported by the following considerations:

1. **Hardware and Software Reusability:** Hardware modules and software components can be reused across multiple research projects, reducing duplicated development effort.
2. **Modularity and Extensibility:** Components can be independently selected, replaced, modified, or extended without requiring substantial redesign of the entire system.
3. **Scalability:** The architecture can accommodate additional hardware modules, software capabilities, and multi-agent functionality as research requirements evolve.
4. **Technology Integration:** Standardized interfaces and modular integration mechanisms can facilitate the adoption of new sensors, actuators, controllers, communication modules, and software technologies.
5. **Research Flexibility:** Different robotic applications can be developed by selecting and configuring appropriate components rather than developing entirely new platforms.
6. **Multi-Agent System Support:** Reusable communication, coordination, and system-management capabilities can reduce the effort required to develop and maintain multi-agent robotic systems.
7. **Research Data Acquisition and Management:** Integrated data logging and synchronization tools support systematic acquisition and analysis of experimental measurements across multi-agent operations.
8. **Fleet Deployment and Energy Management:** Fleet-level capabilities can support robot deployment planning, battery-status monitoring, charging-resource allocation, and operational reassignment when robots become unavailable.
9. **Long-Term Maintainability:** Modular components can simplify troubleshooting, maintenance, upgrades, and technology replacement.

The selection is a preliminary business-level decision. It identifies the preferred solution class but does not prescribe a detailed system architecture or specific technologies.

#### 3.4.6 Addressing Organizational Problems

The preferred solution class is expected to address the identified organizational problems as follows:

| Problem ID | Organizational Problem | Proposed Approach | Expected Outcome |
| ----- | ----- | ----- | ----- |
| BP1 | Project-Specific Hardware Architecture | Establish reusable hardware modules and configurable robotic platform architectures. | Reduce hardware redesign and improve component reuse across research projects. |
| BP2 | Complexity of Multi-Agent Robotic Systems | Establish reusable multi-agent software modules, fleet-management capabilities, research data acquisition mechanisms, and support for cooperative robotic applications. | Reduce the complexity and effort required to develop, deploy, coordinate, monitor, and maintain multi-agent systems, manage fleet energy resources, execute cooperative applications, and acquire operational research data. |
| BP3 | Difficulty in Technology Integration | Establish standardized hardware and software interfaces with modular and extensible integration mechanisms. | Simplify technology integration and improve interoperability between system components. |

#### 3.4.7 Implementation Direction

The preferred solution should be explored through four complementary architectural areas:

* **Modular Hardware Architecture:** Provides reusable hardware components, defined interfaces, and configurable robotic platforms.
* **Reusable Software Architecture:** Provides common software modules, hardware abstraction, reusable control components, and communication interfaces.
* **Multi-Agent Architecture:** Provides reusable mechanisms for robot-to-robot communication, distributed coordination, task allocation, decentralized control, and execution of cooperative applications (such as region sweeping, cooperative object transportation, cooperative robot mobility, and multi-agent navigation and localization).
* **Research Data Acquisition and Management Architecture:** Provides mechanisms for synchronizing, logging, storing, and retrieving telemetry and operational measurement data from robots and fleet infrastructure for research evaluation.

These areas should be connected through clearly defined interfaces and integration mechanisms. Fleet-level functions may be implemented through centralized, distributed, or hybrid management, depending on mission requirements, communication constraints, and the desired level of autonomy. For example, a fleet-management function may collect battery status from each robot, estimate fleet energy availability, assign charging resources, and update robot deployment plans.

The architecture should not assume that every robot requires a dedicated charger. Charging infrastructure may use individual chargers, multi-port charging stations, scheduled shared chargers, or battery swapping. The selection should be made during later system definition based on battery characteristics, charging time, mission duration, required availability, infrastructure capacity, and applicable safety requirements.

Their detailed architecture, technologies, protocols, and implementation methods will be determined during subsequent system definition and design activities.

#### 3.4.8 Conclusion

The Business Analysis Process identified three organizational problems: project-specific hardware architecture (BP1), complexity of multi-agent robotic systems (BP2), and difficulty in technology integration (BP3). These problems indicate a need for greater hardware and software reusability, modularity, interoperability, scalability, and maintainability.

Four alternative solution classes were considered: project-specific development, a standardized robotic platform, a modular and extensible robotic architecture, and commercial platform adoption. Based on the preliminary comparison, the Modular and Extensible Robotic Architecture (ASC3) is selected as the preferred solution class.

ASC3 offers a balance between common interfaces and research flexibility. It provides a basis for reusable hardware and software components, extensible technology integration, multi-agent capabilities, research data acquisition and management, and fleet-level deployment and energy management. This includes monitoring battery status across robots, coordinating charging resources, and maintaining an overview of fleet availability while allowing configurations to be adapted to different research requirements.

This selection establishes the direction for subsequent system definition and design. Detailed stakeholder needs, system requirements, architecture, technologies, interfaces, and implementation methods should be developed and evaluated in those later activities.

## 4. Key Information Items

### 4.1 Operational Concept

The operational concept describes how the proposed modular and extensible robotic architecture will be used to support the organization's research and development activities, including individual robotic platforms and multi-agent robotic systems.

The organization will use the proposed approach to configure, develop, integrate, deploy, and operate robotic platforms according to the requirements of different research projects.

The operational concept includes the following activities:

1. Define research objectives, mission requirements, and required robotic capabilities.
2. Identify suitable existing hardware modules, software components, and robotic platform configurations for the project.
3. Select and configure reusable hardware modules and robotic platform components according to project requirements.
4. Design and develop new hardware or software modules when existing components cannot adequately satisfy the required capabilities or project-specific requirements.
5. Develop, adapt, or reuse software components, control algorithms, and communication capabilities.
6. Integrate newly developed, existing, and acquired hardware and software components through defined interfaces.
7. Verify component functionality and validate the integrated robotic system.
8. Deploy individual robots or multi-agent robotic systems in the target environment.
9. Execute assigned robotic missions using appropriate centralized or decentralized coordination mechanisms.
10. Monitor robot health, battery status, communication connectivity, mission progress, and operational availability.
11. Acquire, synchronize, log, store, and retrieve operational measurements, sensor telemetry, and system states to support research evaluation and experimental validation.
12. Manage fleet energy availability, charging resources, and battery replacement when required.
13. Maintain and reconfigure robotic platforms to support changing research objectives and mission requirements.

The operational concept should accommodate different robotic configurations, communication technologies, coordination strategies, research applications (including region sweeping, cooperative object transportation, cooperative robot mobility, and multi-agent navigation and localization), research data acquisition requirements, and fleet-management approaches according to project requirements.

Newly developed modules should, where practical, follow the established modular architecture and interfaces to facilitate future reuse, integration, and extension across research projects.

### 4.2 Acquisition Concept

The acquisition concept describes how the organization may obtain, develop, reuse, or integrate the hardware, software, technologies, and supporting resources required to establish the proposed robotic development architecture.

Based on the preferred Modular and Extensible Robotic Architecture (ASC3), the organization should consider a combination of internal development, reuse of existing components, and acquisition of external technologies.

The acquisition approach may include:

1. **Internal Development:** Design and develop robotic hardware modules, embedded systems, reusable software components, and multi-agent capabilities according to research requirements.
2. **Component Reuse:** Identify and reuse suitable hardware modules, software components, and existing technologies from previous research projects.
3. **External Technology Acquisition:** Obtain sensors, actuators, controllers, communication modules, batteries, charging equipment, and other components from external suppliers where appropriate.
4. **Commercial Technology Adoption:** Evaluate existing commercial robotic platforms, development frameworks, and software solutions when they provide suitable capabilities.
5. **Integration and Customization:** Adapt and integrate acquired or reused components through standardized interfaces to satisfy project-specific requirements.

Acquisition decisions should consider technical suitability, compatibility, interoperability, modularity, availability, cost, maintainability, and long-term research flexibility.

The specific procurement strategy, suppliers, technologies, and acquisition arrangements will be determined during subsequent system definition and implementation planning.

### 4.3 Deployment Concept

The deployment concept describes how developed robotic platforms and multi-agent robotic systems will be configured, prepared, integrated, and introduced into their intended research or operational environments.

Deployment may involve individual robotic platforms or multiple robots operating as a coordinated fleet.

The preliminary deployment approach includes:

1. Configure robotic platforms using appropriate hardware modules, software components, and system parameters.
2. Install and integrate required sensors, actuators, embedded controllers, and communication modules.
3. Configure communication networks, robot identification, and coordination mechanisms.
4. Verify system functionality and confirm operational readiness before deployment.
5. Prepare the target operating environment, including necessary infrastructure, communication facilities, and charging resources.
6. Deploy robots according to mission requirements, operational constraints, and resource availability.
7. Monitor robot availability, battery status, communication connectivity, and mission progress during operation.
8. Reassign robots or modify deployment configurations when operational conditions change.

For multi-agent operations, deployment planning should consider the number of available robots, mission requirements, communication coverage, energy availability, and shared infrastructure.

Charging infrastructure may use individual chargers, multi-port charging stations, scheduled shared chargers, or battery-swapping arrangements, depending on operational requirements and resource availability.

The specific deployment procedures, infrastructure configuration, and operational arrangements will be defined during subsequent system definition and deployment planning.

---

## Appendix A: ISO/IEC/IEEE 15288:2023 Tailored Conformance Assessment

### A.1 Tailoring Context (Clause 4.3 & Annex A)

In accordance with **ISO/IEC/IEEE 15288:2023 Clause 4.3 (Tailored conformance)** and **Annex A (Tailoring process, A.2.3)**, the Business or Mission Analysis Process (Clause 6.4.1) is tailored for a **university research laboratory robotic prototype** (BRAIN Robotics Laboratory, IST, VISTEC) based on the following circumstances:

* **Project scale & budget (A.2.3 a) 3, 7):** Academic R&D prototype with a 100,000 THB initial system budget and a small cross-functional lab team (Advisor, Project Owner, Engineers, Operators).
* **Critical properties (A.2.3 b):** Modularity/reusability across student cohorts (`FC1`–`FC2`), multi-agent research capability (`BO2`), and indoor laboratory safety.
* **Tailoring decisions (A.2.3 d–e):** Alternative solution classes (`ASC1`–`ASC4`) are evaluated qualitatively rather than via formal enterprise cost-benefit modeling; formal organizational portfolio-management gates and enabling-system acquisition procedures are simplified to lightweight lab governance and Git/Markdown documentation tooling.

### A.2 Process Outcomes Conformance Check (Clause 6.4.1.2)

| Outcome ID | ISO/IEC/IEEE 15288:2023 Clause 6.4.1.2 Outcome | Status | Evidence & Tailoring Notes |
| :---: | ----- | :---: | ----- |
| 6.4.1.2 a) | The problem or opportunity space is defined. | **Conformant** | Sections 3.1–3.2 define `BO1`–`BO2`, `BP1`–`BP3`, capability gaps, `FC1`–`FC10`, and the Opportunity Statement (Section 3.2.4). |
| 6.4.1.2 b) | The solution space is characterized. | **Conformant** | Sections 3.3.4–3.3.6 characterize `SLC-1`–`SLC-3`, qualitative attributes, and problem mappings. |
| 6.4.1.2 c) | Preliminary operational concepts and other concepts in the life cycle stages are defined. | **Conformant** | Sections 3.3.1–3.3.3 & Section 4 define `OC1`–`OC12`, operational scenario, `LC1`–`LC9`, Operational, Acquisition, and Deployment Concepts. |
| 6.4.1.2 d) | Alternative solution classes are analysed. | **Tailored Conformant** | Sections 3.4.1–3.4.3 compare `ASC1`–`ASC4` across 11 factors with trade-offs. Tailored from formal quantitative modeling (6.4.1.3 d) Note 16) to qualitative expert assessment appropriate for lab R&D. |
| 6.4.1.2 e) | The preferred alternative solution class(es) are selected. | **Conformant** | Sections 3.4.4–3.4.5 select `ASC3` (Modular and Extensible Robotic Architecture) with explicit rationale. |
| 6.4.1.2 f) | Enabling systems or services needed for business or mission analysis are available. | **Tailored Conformant** | Standard laboratory computing and Git/Markdown documentation tooling are used without formal enabling-system acquisition plans (6.4.1.3 a) 3–4). |
| 6.4.1.2 g) | Traceability of strategic problems and opportunities and the preferred alternative solution classes is established. | **Conformant** | Sections 3.2.2–3.2.3, 3.3.6, and 3.4.6 maintain traceability across `BO` → `BP` → `FC` → `SLC` → `ASC3`. |

### A.3 Conformance Summary & Remaining Actions

* **Overall Status:** **Tailored Conformant (Working Draft)** to ISO/IEC/IEEE 15288:2023 Clause 6.4.1.
* **Remaining action to baseline:** Obtain formal review and sign-off from the Lab Advisor (`ST1`) and Project Owner (`ST2`) to transition from Working Draft to Baselined (Clause 6.4.1.3 e) 3).

---

**End of Business Analysis Process Worksheet — Revision 2.3**

