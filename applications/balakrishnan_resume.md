# Balakrishnan Kandasamy

**Email**: [your.email@gmail.com] | **Phone**: [your phone] | **LinkedIn**: [linkedin.com/in/yourprofile]
**Location**: Dublin, Ireland | **Visa**: Require Critical Skills Employment Permit sponsorship

---

## PROFESSIONAL SUMMARY

Staff-level Software Engineer and Technical Architect with 17 years of experience designing and operating large-scale distributed systems for British Telecom's Openreach platform (1,000+ servers, 500 applications). Built and deployed production AI agent systems that autonomously handle 12,300 incidents/month — eliminating human intervention at scale. Deep expertise in cloud migration, Kubernetes infrastructure, AIOps, and multi-agent system design. Currently architecting AWS cloud migrations using AI-assisted tooling. Seeking to apply distributed systems and AI infrastructure expertise at engineering-first product companies.

---

## TECHNICAL SKILLS

**Distributed Systems & Infrastructure**
- Large-scale platform architecture (1,000+ server estates)
- Active-active high availability design, zero-downtime migrations
- Kubernetes (EKS, Karpenter autoscaling, Kyverno policy management)
- Microservices migration from WebLogic monolith
- Multi-region deployment and geographic routing

**Cloud & DevOps**
- AWS: EC2, EKS, S3, CloudFormation, AWS Transform, AWS Migration Hub
- Infrastructure as Code: Terraform, Chef, Ansible
- CI/CD pipeline design and implementation
- Docker, Linux, Windows infrastructure
- OpenShift, on-premises to cloud migrations

**AI & Automation Systems**
- Multi-agent system design and orchestration
- RAG architecture: BM25 keyword search + semantic vector search (Knowledge Fabric)
- AIOps: ServiceNow + Ansible automated incident resolution
- AI agent development: Python, Strands, Claude API
- Dynatrace observability and AIOps integration

**Programming & Tools**
- Python (production AI systems, automation, APIs)
- Java (enterprise backend, Spring)
- DB2 database administration
- Mainframe systems

---

## PROFESSIONAL EXPERIENCE

### Tata Consultancy Services (TCS) — Client: British Telecom / Openreach
**Technical Architect & AI Lead** | 2009 – Present | Dublin, Ireland

*BT Openreach is the UK's largest telecoms infrastructure provider. TCS manages a 500-application estate serving millions of UK customers.*

---

#### AI for IT — Production AI Agent Systems (2023–Present)

Built and deployed multiple production AI agent systems across BT's 500-application estate:

**AIOps Automation Platform**
- Designed and implemented AI-driven incident automation across **41,000 incidents/month** spanning 500 applications
- Automated **15% of all incidents (6,150/month)** via ServiceNow + Ansible workflows — zero human touch
- Prevented a further **15% of incidents (6,150/month)** via proactive remediation scripts before alerts triggered
- Combined impact: **~12,300 incidents/month** handled autonomously — equivalent to 20+ FTE engineers freed

**Knowledge Fabric (AI Context System)**
- Architected a dual-brain knowledge system powering all AI agents:
  - **Coding Brain**: BM25 keyword search over application codebase for code-aware context
  - **Functionality Brain**: Semantic vector search (sentence-transformers) over requirements and design docs
- Knowledge Fabric serves as the context layer for incident recommendation, self-heal, and diagnostics agents

**Java Migration Agent**
- Built autonomous agent that migrates legacy Java applications to modern versions
- Reduces security vulnerabilities with minimum human intervention
- 2 applications successfully migrated in first production deployment (May 2026)

**Application Reliability Engine**
- Suite of AI agents for ITSM: incident recommender, self-heal engine, data quality monitor
- Order tracking and diagnostics agent
- AI-driven vulnerability analytics portal — slice and dice across 500 applications

---

#### AWS Shift2Cloud Program — Technical Architect (2025–Present)
- Technical architect for complex application migrations to AWS using Kiro and AWS Transform
- Designing cloud-native architectures for enterprise-scale BT applications

---

#### Openreach Portal — Platform Modernisation (2018–2023)

*Openreach Portal: 1,000-server estate, gateway to multiple tools, serving engineers across the UK*

**Kubernetes Platform Architect & Lead DevOps**
- Designed and built Kubernetes platform (EKS + Karpenter + Kyverno) from scratch
- Migrated all major services from **5 WebLogic domains → 1 Kubernetes cluster**
- **Decommissioned 600 servers** — significant infrastructure cost reduction
- Karpenter for intelligent bin-packing and autoscaling; Kyverno for policy enforcement

**Active-Active Migration Architect**
- Led migration from active-passive to **active-active architecture** across all layers
- Eliminated entire category of hardware-related service outages
- Result: zero hardware-caused incidents post-migration (previously ~10/month)

**AWS Migration Architect**
- Architected migration of 1,000-server Openreach estate to AWS
- Designed multi-region topology, network architecture, and migration sequencing

**CMS Migration — Adobe Experience Manager**
- Lead DevOps for migration from legacy CMS to Adobe Experience Manager
- Set up Chef automation and entire AEM ecosystem in on-premises environment

---

#### AIOps SRE Lead — TCS BT Portfolio (2021–2023)
- SRE lead across all 500 applications TCS supports for BT
- Implemented Dynatrace observability platform across the estate
- Designed AIOps workflows integrating Dynatrace → ServiceNow → Ansible
- Drove modernisation strategy: from reactive incident management to proactive AI-driven operations

---

#### Fraud Management System — Infrastructure Lead (2015–2018)
- Built infrastructure for fraud management platform across Windows, Linux, and Docker
- Designed multi-platform deployment strategy for high-security financial systems

---

#### Openreach L2 Support Platform — Tech Lead (2012–2015)
- Led onsite coordination with BT customer for L2 support platform
- Managed team operations and technical direction on return from onsite

---

#### BT DB2 Database Administrator (2009–2012)
- Database administration for DB2 systems supporting BT operations
- Performance tuning, capacity planning, incident resolution

---

### IIT Kanpur — Research Assistant
**Research Assistant** | 2008–2009 | Kanpur, India

- RFID-based warehouse particle tracking system simulation (MATLAB)
- Designed simulation to evaluate accuracy of RFID positioning under real warehouse conditions
- Early IoT/sensor systems research: modelling signal interference, positional accuracy

---

## EDUCATION

**Bachelor of Engineering — Electronics & Communication Engineering**
Anna University, Chennai | 2008

---

## KEY PROJECTS

### AIagentCoding — Multi-Agent SDLC System (2025–Present)
*Personal project demonstrating agent system architecture*
- Built full software development lifecycle automation using AI agents
- Architecture: AgentDaemon (persistent workers) + FileMessageBus + BrainServer
- BrainServer: dual knowledge base — BM25 (coding) + semantic embeddings (requirements)
- Agents: Designer → Planner → Coder → Reviewer with conversation loops and DAG-based parallel execution
- Aider-style SEARCH/REPLACE diff editing with fuzzy matching fallback
- **Direct parallel to production Knowledge Fabric built for BT**

---

## IMPACT SUMMARY

| Achievement | Scale |
|---|---|
| Incidents automated per month | 6,150 (15% of 41K) |
| Incidents prevented per month | 6,150 (15% of 41K) |
| Total incidents handled without human touch | ~12,300/month |
| Servers decommissioned | 600 |
| WebLogic domains replaced | 5 → 1 Kubernetes cluster |
| Applications under AIOps coverage | 500 |
| Openreach estate size | 1,000 servers |

---

## CERTIFICATIONS & TOOLS

- AWS (active migration work — Shift2Cloud program)
- Kubernetes, Karpenter, Kyverno
- Dynatrace, ServiceNow, Ansible
- Chef, Terraform, Docker
- Adobe Experience Manager
