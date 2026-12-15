---
title: Get started
---

Try SEAPATH as a virtual cluster on a Linux workstation, then install it on servers and configure it with Ansible. SEAPATH is licensed under the Apache License 2.0.

## Try it without substation hardware

The [virtual cluster](https://github.com/seapath/virtual-cluster) project builds a fully virtual three-node SEAPATH cluster on QEMU/KVM, for local development and testing without physical hardware. It uses Terraform to create the virtual machines and SEAPATH's Ansible playbooks to set them up. Its README lists the host prerequisites (libvirt, Terraform, Open vSwitch) and the quick-start steps.

## Install on servers

Deploying SEAPATH takes three steps.

1. **Get an image.** Download a pre-built Debian image from the [releases page](https://github.com/seapath/build_debian_iso/releases), or build your own. Images can be built for Debian, Yocto, SUSE Linux Enterprise Server, or CentOS Stream; each has its own build repository in the [SEAPATH GitHub organization](https://github.com/seapath).
2. **Install it.** Use the self-installing ISO on UEFI servers, or the SEAPATH installer for an interactive installation. Each machine takes a role: standalone, cluster node, or observer.
3. **Configure with Ansible.** The [Ansible playbooks](https://github.com/seapath/ansible) set up networking and the high-availability cluster on each machine, so the same configuration can be rolled out across substations.

For advanced setups, see the [SEAPATH wiki](https://lf-energy.atlassian.net/wiki/spaces/SEAP/overview).

## Resources {block="aside"}

- [SEAPATH wiki](https://lf-energy.atlassian.net/wiki/spaces/SEAP/overview) Installation, configuration, and advanced setups {icon="book"}
- [Virtual cluster](https://github.com/seapath/virtual-cluster) A three-node SEAPATH cluster on QEMU/KVM {icon="diagram"}
- [Pre-built Debian images](https://github.com/seapath/build_debian_iso/releases) Release images for physical hardware {icon="code"}
- [Ansible playbooks](https://github.com/seapath/ansible) Configure the network and the cluster {icon="code"}
- [Ask the community](https://lists.lfenergy.org/g/SEAPATH) Questions about getting set up {icon="mail"}

## Server requirements {block="aside"}

- **Architecture**: x86-64
- **Virtualization**: Intel VT-x or AMD-V
- **IOMMU**: Required
- **Firmware**: UEFI
- **Cluster**: Three machines, two disks each
