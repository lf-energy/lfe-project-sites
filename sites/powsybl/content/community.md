---
title: Community
lead: PowSyBl is developed in the open by grid operators and companies, under neutral governance at LF Energy, part of the Linux Foundation.
aside:
  - title: Talk with the community
    links:
      - { label: Slack, text: "Questions, help, and day-to-day discussion", url: "https://slack.powsybl.org", icon: chat }
      - { label: Community meetings, text: Upcoming meetings on the LFX calendar, url: "https://zoom-lfx.platform.linuxfoundation.org/meetings/powsybl?view=month", icon: calendar }
      - { label: Wiki, text: Project pages on the LF Energy wiki, url: "https://lf-energy.atlassian.net/wiki/spaces/POW/overview", icon: book }
  - title: Mailing lists
    links:
      - { label: General, text: The main project list, url: "https://lists.lfenergy.org/g/powsybl", icon: mail }
      - { label: Developers, text: For people working on the code, url: "https://lists.lfenergy.org/g/powsybl-dev", icon: mail }
      - { label: Technical Steering Committee, text: "The TSC's list", url: "https://lists.lfenergy.org/g/powsybl-tsc", icon: mail }
  - title: Project facts
    facts:
      - { label: License, value: MPL 2.0 }
      - { label: Governance, value: Technical Steering Committee }
blocks:
  - type: orgs
    heading: Who's involved
    intro: Organizations that run PowSyBl in production or contribute to its code.
    link: { label: See contributor activity on LFX Insights, url: "https://insights.linuxfoundation.org/project/powsybl" }
---

## Contribute

Code, documentation, bug reports, and adopter stories are all welcome.

- Read the [contributing guide](https://github.com/powsybl/.github/blob/main/CONTRIBUTING.md).
- Everyone participating in PowSyBl follows the [code of conduct](https://github.com/powsybl/.github/blob/main/CODE_OF_CONDUCT.md).
- Report vulnerabilities as described in the [security policy](https://github.com/powsybl/.github/blob/main/SECURITY.md).

## Governance

PowSyBl is an [LF Energy](https://lfenergy.org/projects/powsybl/) project, hosted by the Linux Foundation. A Technical Steering Committee guides the project, and has its own mailing list.

## Releases

The core blocks (grid model, diagrams, load flow, dynamic simulation, ENTSO-E components, and remedial action optimization) are released together every two to three months. A release candidate of the core comes about two weeks earlier, so maintainers of the other blocks can test against it. See the [release train](https://powsybl.readthedocs.io/en/latest/releasetrain.html).
