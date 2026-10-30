---
title: Get started
lead: Try SEAPATH as a virtual cluster on a Linux workstation, then install it on servers and configure it with Ansible. SEAPATH is licensed under the Apache License 2.0.
aside:
  - title: Resources
    links:
      - { label: SEAPATH wiki, text: "Installation, configuration, and advanced setups", url: "https://lf-energy.atlassian.net/wiki/spaces/SEAP/overview", icon: book }
      - { label: Virtual cluster, text: A three-node SEAPATH cluster on QEMU/KVM, url: "https://github.com/seapath/virtual-cluster", icon: diagram }
      - { label: Pre-built Debian images, text: Release images for physical hardware, url: "https://github.com/seapath/build_debian_iso/releases", icon: code }
      - { label: Ansible playbooks, text: Configure the network and the cluster, url: "https://github.com/seapath/ansible", icon: code }
      - { label: Ask the community, text: Questions about getting set up, url: "https://lists.lfenergy.org/g/SEAPATH", icon: mail }
  - title: Server requirements
    facts:
      - { label: Architecture, value: x86-64 }
      - { label: Virtualization, value: Intel VT-x or AMD-V }
      - { label: IOMMU, value: Required }
      - { label: Firmware, value: UEFI }
      - { label: Cluster, value: "Three machines, two disks each" }
---

## Try it without substation hardware

The [virtual cluster](https://github.com/seapath/virtual-cluster) project builds a fully virtual three-node SEAPATH cluster on QEMU/KVM, for local development and testing without physical hardware. It uses Terraform to create the virtual machines and SEAPATH's Ansible playbooks to set them up. Its README lists the host prerequisites (libvirt, Terraform, Open vSwitch) and the quick-start steps.

## Install on servers

Deploying SEAPATH takes three steps.

1. **Get an image.** Download a pre-built Debian image from the [releases page](https://github.com/seapath/build_debian_iso/releases), or build your own. Images can be built for Debian, Yocto, SUSE Linux Enterprise Server, or CentOS Stream; each has its own build repository in the [SEAPATH GitHub organization](https://github.com/seapath).
2. **Install it.** Use the self-installing ISO on UEFI servers, or the SEAPATH installer for an interactive installation. Each machine takes a role: standalone, cluster node, or observer.
3. **Configure with Ansible.** The [Ansible playbooks](https://github.com/seapath/ansible) set up networking and the high-availability cluster on each machine, so the same configuration can be rolled out across substations.

For advanced setups, see the [SEAPATH wiki](https://lf-energy.atlassian.net/wiki/spaces/SEAP/overview).
