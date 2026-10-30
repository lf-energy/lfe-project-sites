---
title: Use cases
lead: Researchers and grid operators use OpenSynth's data where real customer and operating data can't be shared, from distribution planning to AI training and transmission grid studies.
blocks:
  - type: usecases
    heading: What it's used for
    items:
      - title: Distribution planning
        text: Estimate substation and feeder loads under different heat pump, EV, and solar uptake scenarios for distribution planning
        evidence:
          - { type: White paper, year: 2025, title: "Synthetic Data for Smart Energy", url: "https://cdn.sanity.io/files/lrxd4jqj/production/5e309155a488a8ef5d4e20660e1699440f197744.pdf" }
      - title: Low-voltage state estimation
        text: Supply pseudo-measurements for low-voltage state estimation where grid measurements are sparse
        evidence:
          - { type: White paper, year: 2025, title: "Synthetic Data for Smart Energy", url: "https://cdn.sanity.io/files/lrxd4jqj/production/5e309155a488a8ef5d4e20660e1699440f197744.pdf" }
      - title: Sharing meter data safely
        text: Release a synthetic version of a utility's or supplier's smart meter data for outside research, after testing it for privacy leaks
        detail: Centre for Net Zero trained its Faraday model on Octopus Energy smart meter readings and published 10 million synthetic household profiles from it.
        evidence:
          - { type: Research paper, year: 2024, title: "Faraday: Synthetic Smart Meter Generator for the Smart Grid", url: "https://arxiv.org/abs/2404.04314" }
          - { type: Research paper, year: 2024, title: "Defining 'Good': Evaluation Framework for Synthetic Smart Meter Data", url: "https://arxiv.org/abs/2407.11785" }
      - title: AI training
        text: Train and test AI models on realistic demand data before fine-tuning them on an organization's own data
        evidence:
          - { type: White paper, year: 2025, title: "Synthetic Data for Smart Energy", url: "https://cdn.sanity.io/files/lrxd4jqj/production/5e309155a488a8ef5d4e20660e1699440f197744.pdf" }
      - title: Transmission grid research
        text: Develop and benchmark topology optimization, power flow, and injection reconstruction methods on a full-size real transmission network
        detail: The D-GITT tutorials load RTE's snapshots with PyPowSyBl and run power flow and security-constrained analysis.
        evidence:
          - { type: LF Energy Summit talk, year: 2025, title: "OpenSynth Expands with D-GITT & RTE7000", url: "https://lfenergysummiteu2025.sched.com/event/26Iyu/opensynth-expands-with-d-gitt-rte7000-open-transmission-system-data-for-grid-aware-innovation-geethu-joseph-cresym-josep-fanals-batllori-eroots-analytics" }
    closing:
      title: Using OpenSynth data another way?
      text: Tell the community about it. Stories from users help others decide where to start.
      link: { label: Join the mailing list, url: "https://lists.lfenergy.org/g/opensynth-discussion" }

  - type: spotlight
    eyebrow: Community challenge
    heading: The 7K Challenge, on RTE's real transmission network
    logo: images/orgs/rte.png
    text: |
      Building a grid model takes both the topology and the injections. RTE's public network has the topology but not the injections, so power flows can't be run on it as published.

      The 7K Challenge, opened at the LF Energy Summit in September 2026, asks participants to reconstruct the injections from public sources, and scores each submission against real measurements. CRESYM and eRoots Analytics launched it, on topology that RTE published through OpenSynth.
    facts:
      - { value: "~7,000", label: "Nodes in the French transmission network model" }
      - { value: 63 to 400 kV, label: Voltage levels covered }
      - { value: 5 minutes, label: "Snapshot interval, 2021 to 2023" }
    links:
      - { label: Kickoff talk, url: "https://lfenergysummiteu2026.sched.com/event/2PMYr/opensynth-dataset-extension-7k-challenge-pierre-olivier-cayetanot-cresym-josh-cooney-mercadal-eroots-analytics" }
      - { label: Challenge snapshots, url: "https://huggingface.co/datasets/OpenSynth/7K-Challenge-snapshots" }

  - type: orgs
    heading: Who's involved
    intro: Grid operators, research institutes, and companies that contribute models, data, or code to OpenSynth.
    link: { label: See contributor activity on LFX Insights, url: "https://insights.linuxfoundation.org/project/opensynth" }

  - type: cta
    heading: Try it on your own problem
    text: Download a dataset, or open the grid data tutorials in your browser.
    buttons:
      - { label: Get started, url: /get-started/ }
      - { label: Datasets on Hugging Face, url: "https://huggingface.co/OpenSynth" }
---
