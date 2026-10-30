---
title: Get started
lead: Read the specification, run the conformance tests on your own hardware, or try the community's example applications. The specification is under the Community Specification License; schemas, tests, and community code are under the Apache License 2.0.
aside:
  - title: Resources
    links:
      - { label: Specification, text: "Releases and the development draft, in HTML and PDF", url: "https://spec.geisa-energy.org/", icon: book }
      - { label: Specification on GitHub, text: Source and machine-readable schemas, url: "https://github.com/geisa/specification", icon: code }
      - { label: Conformance tests, text: Test framework for implementations, url: "https://github.com/geisa/conformance", icon: analysis }
      - { label: Community repository, text: "Example applications, implementations, and platforms", url: "https://github.com/geisa/community", icon: diagram }
      - { label: Wiki, text: "Meeting notes, use cases, and roadmap", url: "https://lf-energy.atlassian.net/wiki/spaces/GEISA/overview", icon: book }
  - title: At a glance
    facts:
      - { label: Latest release, value: "0.9.0 (draft), July 2026" }
      - { label: Specification license, value: Community Specification }
      - { label: Code license, value: Apache 2.0 }
---

## Read the specification

The [published specification](https://spec.geisa-energy.org/) has the current release, 0.9.0, a draft published in July 2026, and a development draft rebuilt from the main branch with the latest changes. Both come in HTML and PDF. The [specification repository](https://github.com/geisa/specification) holds the source, written in reStructuredText and built with Sphinx, and the machine-readable definitions in `schemas/`: Protocol Buffer definitions, JSON Schemas, profiles, and examples.

## Test an implementation

The [conformance framework](https://github.com/geisa/conformance) checks a device against the specification. It has three suites: application and device management, API, and the Linux execution environment. One script runs them against a board over SSH or a serial connection and writes a report.

```bash
git clone https://github.com/geisa/conformance.git
cd conformance
./launch_conformance_tests.sh --ip <board_ip>
```

Each suite can be skipped with an option such as `--no-gapi-tests`. The README lists what the host and the board need for each suite, and how to run the tests in a container.

## Try the example applications

The [community repository](https://github.com/geisa/community) collects software that helps others implement, evaluate, or use GEISA: example applications, example implementations of the management and API parts, and platform builds. It doesn't define the specification or decide conformance.

## Comment on the specification

Fork the specification repository and open a pull request with additions or corrections, or bring questions to the [technical working group](/community/).
