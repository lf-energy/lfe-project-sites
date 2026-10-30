---
title: Time synchronization
icon: calendar
weight: 60
---

PTP based on the IEC 61850-9-3 power utility profile, and NTP

- PTP as the primary time source, as IEC 61850 requires, with NTP as a fallback
- Guest virtual machines take time from the host's PTP clock, without PCI passthrough
- Events exchanged over Sampled Values, GOOSE, and MMS stay consistently timestamped across physical and virtual devices

[Time synchronization](https://lf-energy.atlassian.net/wiki/spaces/SEAP/pages/420282369)
