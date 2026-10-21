---
title: Capabilities
lead: Run protection, automation, and control applications from several vendors as virtual machines on standard servers, with the determinism and availability a substation needs.
blocks:
  - type: cards
    heading: Works with other LF Energy projects
    columns: 2
    items:
      - title: CoMPAS
        meta: IEC 61850 configuration
        text: CoMPAS produces the IEC 61850 configuration files (SCL); SEAPATH provides the real-time virtualization platform on which the configured PAC applications run.
        url: "https://lfenergy.org/projects/compas/"
  - type: cta
    heading: Try it without substation hardware
    text: Stand up a virtual three-node cluster on a Linux workstation.
    buttons:
      - { label: Get started, url: /get-started/ }
      - { label: Read the docs, url: "https://lf-energy.atlassian.net/wiki/spaces/SEAP/overview" }
---

SEAPATH runs PAC applications, along with HMI, gateway, and monitoring functions, as virtual machines on a cluster of standard servers instead of on dedicated devices.

![SEAPATH architecture: virtual machines run on a hypervisor built from open source components on a real-time Linux kernel, deployed with Ansible.](/images/seapath_architecture.png)

## Real-time virtualization

KVM on a real-time Linux kernel for deterministic performance, with IEC 61850 Sampled Values latency tested on physical hardware.

## High availability

Three-server clusters with automatic virtual machine failover and replicated storage, or active/active redundancy.

If a server fails, its virtual machines automatically move to the surviving servers, so cluster redundancy can replace duplicated devices.

## Multi-vendor application hosting

Virtual machines from different vendors on one cluster, including documented support for ABB SSC600 SW.

Operators run applications from several vendors on a platform they control, and PAC vendors can deliver their functions as software.

## Infrastructure as code

Ansible-based deployment for reproducible rollout across substations, on Debian, Yocto, SUSE Linux Enterprise Server 16, or RHEL 9 / CentOS Stream 9.

## Cybersecurity

Hardening tested against ANSSI BP-028; independent security audit and threat model (2024).

The OSTIF-coordinated audit and threat model by Ada Logics (April–June 2024) included an ISA/IEC 62443 assessment with 14 recommendations. Read the [announcement](https://lfenergy.org/lf-energy-seapath-project-completes-security-audit-and-threat-model/) or the [full report](https://ostif.org/wp-content/uploads/2024/08/SEAPATH-audit-report-23-july-2024.pdf).

## Time synchronization

PTP based on the IEC 61850-9-3 power utility profile, and NTP.
