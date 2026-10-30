---
title: Real-time virtualization
icon: simulation
weight: 10
---

KVM on a real-time Linux kernel for deterministic performance, with IEC 61850 Sampled Values latency tested on physical hardware

- Real-time kernel on the hypervisor and in each real-time virtual machine
- CPU cores set aside for virtual machines, with system processes and interrupts kept off them
- Time-critical traffic (Sampled Values, GOOSE) reaches a virtual machine directly through a physical network card; other traffic goes through virtual bridges
- Critical and non-critical applications on the same platform

[Real time on SEAPATH](https://lf-energy.atlassian.net/wiki/spaces/SEAP/pages/519110660)
