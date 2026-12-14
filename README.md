# Data Center Fabric Automation & Network Assurance

[![Engineering Dashboard](https://img.shields.io/badge/View-Engineering_Dashboard-0284C7?style=for-the-badge&logo=github&logoColor=white)](https://velisala535.github.io/data-center-fabric-automation/fabric-dashboard.html)

[![Data Center Fabric CI](https://github.com/velisala535/data-center-fabric-automation/actions/workflows/fabric-ci.yml/badge.svg)](https://github.com/velisala535/data-center-fabric-automation/actions/workflows/fabric-ci.yml)

![Python](https://img.shields.io/badge/Python-Automation-blue)
![BGP](https://img.shields.io/badge/BGP-ECMP-green)
![Docker](https://img.shields.io/badge/Docker-Containerized-blue)
![Coverage](https://img.shields.io/badge/Validator_Coverage-100%25-brightgreen)

## Overview

An independent, reproducible data center networking
project implementing a redundant spine-leaf architecture,
eBGP routing, ECMP forwarding, automated configuration
generation, network regression testing and application
resilience validation.

## Engineering Results

| Metric | Recorded Result |
|---|---:|
| Virtual infrastructure nodes | 8 |
| Spine routers | 2 |
| Leaf routers | 3 |
| Linux servers | 3 |
| Network links | 9 |
| Unique eBGP sessions | 6 |
| Healthy network validation | 24/24 |
| Expected failures detected | 12/12 |
| Recovery validation | 24/24 |
| Failed path withdrawal | 84 ms |
| ECMP restoration | 79 ms |
| Continuous ICMP delivery | 99/100 |
| Server connectivity | 30/30 |
| HTTP resilience | 20/20 |
| Fresh deployment validation | 24/24 |
| Automatic HTTP startup tests | 2/2 |
| Python software tests | 5/5 |
| Validator statement coverage | 100% |
| Validator branch coverage | 100% |

## Network Architecture

```mermaid
flowchart TD
    S1["Spine 1 - AS 65000"]
    S2["Spine 2 - AS 65000"]
    L1["Leaf 1 - AS 65101"]
    L2["Leaf 2 - AS 65102"]
    L3["Leaf 3 - AS 65103"]

    S1 --- L1
    S1 --- L2
    S1 --- L3
    S2 --- L1
    S2 --- L2
    S2 --- L3

    L1 --- H1["Server 1 - 192.168.1.10"]
    L2 --- H2["Server 2 - 192.168.2.10"]
    L3 --- H3["HTTP Server - 192.168.3.10"]
```

## Technical Capabilities

- Spine-leaf data center infrastructure
- Infrastructure as Code using Containerlab
- Python-based router configuration generation
- eBGP underlay routing
- Equal-cost multipath forwarding
- BGP prefix lists and route maps
- Linux kernel forwarding-table validation
- Link failure and spine isolation testing
- Automated convergence benchmarking
- Continuous ICMP traffic measurement
- Server-to-server connectivity validation
- Application-layer resilience testing
- Custom Docker application image
- Structured JSON network telemetry
- Automated positive and negative regression tests
- Coverage-based software quality gates
- GitHub Actions continuous integration
- HTML engineering dashboard

## Regression Testing

| Scenario | Passed | Failed |
|---|---:|---:|
| Healthy baseline | 24 | 0 |
| Intentional spine isolation | 12 | 12 |
| Network recovery | 24 | 0 |
| Fresh deployment | 24 | 0 |

During spine isolation, six BGP neighbor checks and
six ECMP redundancy checks fail as expected. All six
remote server route checks remain successful.

## Technology Stack

| Domain | Technologies |
|---|---|
| Networking | BGP, ECMP, IPv4, TCP/IP |
| Automation | Python, Bash |
| Infrastructure | Containerlab, Docker, FRRouting |
| Operating Systems | Ubuntu, WSL2, Alpine Linux |
| Configuration | YAML, JSON, FRR |
| Testing | Unittest, Coverage.py |
| DevOps | Git, GitHub Actions, CI |
| Application | BusyBox HTTP server |
| Reporting | HTML, JSON, CLI evidence |

## Engineering Evidence

- [Network topology](topology.clab.yml)
- [Router configurations](configs/)
- [Configuration generator](automation/generate_configs.py)
- [Network validator](automation/validate_fabric.py)
- [Failover benchmark](evidence/failover-benchmark.txt)
- [Continuous traffic results](evidence/continuous-failover-results.txt)
- [Server connectivity](evidence/server-connectivity-baseline.txt)
- [Application resilience](evidence/application-failover.txt)
- [Healthy validation](evidence/healthy-validation.txt)
- [Negative validation](evidence/degraded-validation.txt)
- [Recovery validation](evidence/recovered-validation.txt)
- [Reproducibility results](evidence/reproducibility-results.txt)
- [Software quality gate](evidence/quality-gate-results.txt)
- [Coverage report](evidence/coverage-results.txt)
- [Engineering dashboard](fabric-dashboard.html)
- [CI workflow](.github/workflows/fabric-ci.yml)

Download and open the HTML dashboard locally to view
the captured engineering results.

## Quick Start

### Offline Software Testing

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
bash quality_gate.sh
python automation/generate_dashboard.py
```

### Live Infrastructure Deployment

Prerequisites: Linux, Docker, Containerlab and Python.

```bash
python3 automation/generate_configs.py

sudo docker build -t dc-fabric-app:1.0 application

sudo containerlab deploy -t topology.clab.yml
```

Allow BGP sessions to converge before collecting
fresh network telemetry.

### Application Verification

```bash
sudo docker exec clab-dc-fabric-server1 \
  wget -T 5 -qO- http://192.168.3.10:8080/
```

Expected response:

```text
DATA CENTER FABRIC APPLICATION ONLINE
```

### Remove Lab Infrastructure

```bash
sudo containerlab destroy -t topology.clab.yml
```

## Repository Structure

```text
data-center-fabric-automation/
├── .github/workflows/
├── application/
├── automation/
├── configs/
├── docs/
├── evidence/
├── tests/
├── topology.clab.yml
├── quality_gate.sh
├── requirements-dev.txt
├── fabric-dashboard.html
└── README.md
```

## Scope and Technical Integrity

This is an independent virtual data center engineering
project, not production infrastructure.

Recovery timings represent individual controlled laboratory
observations and include command and polling overhead.

The continuous traffic experiment recorded 1% packet loss.
HTTP resilience was measured after network convergence.

Coverage applies specifically to the Python fabric validator,
not the entire repository.

The GitHub Actions workflow runs offline software tests
using captured network telemetry rather than live routers.

The engineering dashboard is a snapshot report, not a
real-time monitoring system.

## Author

**Jayanth Velisala**

Network Engineering | Data Center Networking |
Network Automation | NetDevOps | Network Reliability

- GitHub: https://github.com/velisala535
- LinkedIn: https://www.linkedin.com/in/jayanth-velisala
