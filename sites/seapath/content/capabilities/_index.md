---
title: Capabilities
---

Run protection, automation, and control applications from several vendors as virtual machines on standard servers, with the determinism and availability a substation needs.

## Built from proven open source components {block="intro" wideImage="true"}

SEAPATH runs vPAC applications, along with HMI, gateway, and monitoring functions, as virtual machines on a cluster of standard servers instead of on dedicated devices. Its stack is assembled from established open source projects and configured for real time and high availability:

- QEMU and KVM run the virtual machines; libvirt controls them
- A real-time Linux kernel (PREEMPT_RT) underneath
- Pacemaker and Corosync manage the cluster; Ceph replicates storage across it
- Open vSwitch connects virtual machines to the substation networks
- Ansible deploys and configures the whole platform

![SEAPATH architecture: virtual machines run on a hypervisor built from libvirt, QEMU, KVM, Pacemaker, Corosync, Ceph, and Open vSwitch on a real-time Linux kernel, deployed with Ansible.](images/seapath_architecture.png "The SEAPATH hypervisor stack")

## Key capabilities {block="cards" columns="2"}

### Real-time virtualization {icon="simulation"}

KVM on a real-time Linux kernel for deterministic performance, with IEC 61850 Sampled Values latency tested on physical hardware

- Real-time kernel on the hypervisor and in each real-time virtual machine
- CPU cores set aside for virtual machines, with system processes and interrupts kept off them
- Time-critical traffic (Sampled Values, GOOSE) reaches a virtual machine directly through a physical network card; other traffic goes through virtual bridges
- Critical and non-critical applications on the same platform

[Real time on SEAPATH](https://lf-energy.atlassian.net/wiki/spaces/SEAP/pages/519110660)

### High availability {icon="diagram"}

Three-server clusters with automatic virtual machine failover and replicated storage, or active/active redundancy

- Three hypervisors, or two hypervisors and a lower-cost observer machine
- If a server fails, its virtual machines restart on another node, with their disks already replicated there
- Live migration moves a running virtual machine to another node with a few seconds of downtime
- Active/passive (one instance, restarted elsewhere) or active/active (instances running in parallel)

[High availability cluster](https://lf-energy.atlassian.net/wiki/spaces/SEAP/pages/100302902)

### Multi-vendor application hosting {icon="users"}

Virtual machines from different vendors on one cluster, including documented support for ABB SSC600 SW

- Deployment guide and Ansible template for ABB SSC600 SW
- The vm_manager tool and an Ansible module deploy and manage virtual machines, standalone or clustered
- Containers with Podman alongside virtual machines, since SEAPATH 2.0

[Deploy your application](https://lf-energy.atlassian.net/wiki/spaces/SEAP/pages/515506200)

### Infrastructure as code {icon="code"}

Ansible-based deployment for reproducible rollout across substations, on Debian, Yocto, SUSE Linux Enterprise Server 16, or RHEL 9 / CentOS Stream 9

- Ansible playbooks set up networking, the cluster, and virtual machines on each machine
- Pre-built Debian images, or build your own
- Supervision through SNMP, log management, and the Cockpit web interface

[Ansible usage](https://lf-energy.atlassian.net/wiki/spaces/SEAP/pages/434995204)

### Cybersecurity {icon="shield"}

Hardening tested against ANSSI BP-028; independent security audit and threat model (2024)

- Status of each ANSSI-BP-028 recommendation published in the wiki
- Disk encryption, secrets protection, process isolation, privilege management, and encrypted connections
- [Audit and threat model](https://lfenergy.org/lf-energy-seapath-project-completes-security-audit-and-threat-model/) by Ada Logics, coordinated by OSTIF, with an ISA/IEC 62443 assessment

[Cybersecurity on SEAPATH](https://lf-energy.atlassian.net/wiki/spaces/SEAP/pages/551288856)

### Time synchronization {icon="calendar"}

PTP based on the IEC 61850-9-3 power utility profile, and NTP

- PTP as the primary time source, as IEC 61850 requires, with NTP as a fallback
- Guest virtual machines take time from the host's PTP clock, without PCI passthrough
- Events exchanged over Sampled Values, GOOSE, and MMS stay consistently timestamped across physical and virtual devices

[Time synchronization](https://lf-energy.atlassian.net/wiki/spaces/SEAP/pages/420282369)

## Standalone or cluster {block="compare"}

SEAPATH runs on a single server or on a three-machine cluster. The choice depends on how much availability the applications need.

[Standalone or cluster setup](https://lf-energy.atlassian.net/wiki/spaces/SEAP/pages/554860559)

### Standalone

One hypervisor. A virtual machine restarts automatically if it fails, but a server failure stops everything on it.

#### Benefits

- Lower cost, one machine
- Simpler to set up

#### Trade-offs

- No redundancy if the server fails

### Cluster

Three machines, either three hypervisors or two hypervisors and an observer.

#### Benefits

- Virtual machines restart on another machine if a hypervisor fails
- One server can be shut down for maintenance while its virtual machines run on the others

#### Trade-offs

- Three machines, at least two of them hypervisors
- More cabling and configuration

## What it runs on {block="facts"}

[Hardware requirements](https://lf-energy.atlassian.net/wiki/spaces/SEAP/pages/421756954)

### Hardware {icon="diagram"}

- x86-64 servers with hardware virtualization (Intel VT-x or AMD-V), IOMMU, and UEFI
- IEC 61850-certified servers recommended for production; standard servers or desktops for testing
- For a cluster: three identical servers, two disks each

### Operating systems {icon="code"}

- Debian
- Yocto
- SUSE Linux Enterprise Server 16
- RHEL 9 / CentOS Stream 9

### Standards {icon="book"}

- IEC 61850 (Sampled Values, GOOSE, MMS)
- IEC 61850-9-3 PTP power utility profile
- ANSSI-BP-028 hardening guidelines
- ISA/IEC 62443 assessment in the 2024 security audit

## Go further {block="cards" columns="3"}

### CoMPAS {meta="Works with SEAPATH" url="https://lfenergy.org/projects/compas/"}

CoMPAS produces the IEC 61850 configuration files (SCL); SEAPATH provides the real-time virtualization platform on which the configured PAC applications run.

### SEAPATH wiki {meta="Documentation" url="https://lf-energy.atlassian.net/wiki/spaces/SEAP/overview"}

Installation, configuration, real time, the cluster, and advanced setups.

### Security audit report {meta="2024" url="https://ostif.org/wp-content/uploads/2024/08/SEAPATH-audit-report-23-july-2024.pdf"}

The full audit and threat model report.

## Try it without substation hardware {block="cta"}

Stand up a virtual three-node cluster on a Linux workstation.

[Get started](/get-started/) [Read the docs](https://lf-energy.atlassian.net/wiki/spaces/SEAP/overview)
