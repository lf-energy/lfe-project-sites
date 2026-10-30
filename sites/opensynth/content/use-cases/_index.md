---
title: Use cases
lead: Researchers and grid operators use OpenSynth's data where real customer and operating data can't be shared, from distribution planning to AI training and transmission grid studies.
blocks:
  - type: usecases
    heading: What it's used for
    from: use-cases
    closing:
      title: Using OpenSynth data another way?
      text: Tell the community about it. Stories from users help others decide where to start.
      link: {label: Join the mailing list, url: 'https://lists.lfenergy.org/g/opensynth-discussion'}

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
# The files in this folder are the items on this page and the home page; they have no pages of their own.
cascade:
  build:
    render: never
    list: local
  target:
    kind: page
---
