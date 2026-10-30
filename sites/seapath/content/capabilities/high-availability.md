---
title: High availability
icon: diagram
weight: 20
---

Three-server clusters with automatic virtual machine failover and replicated storage, or active/active redundancy

- Three hypervisors, or two hypervisors and a lower-cost observer machine
- If a server fails, its virtual machines restart on another node, with their disks already replicated there
- Live migration moves a running virtual machine to another node with a few seconds of downtime
- Active/passive (one instance, restarted elsewhere) or active/active (instances running in parallel)

[High availability cluster](https://lf-energy.atlassian.net/wiki/spaces/SEAP/pages/100302902)
