---
title: OpenSynth
blocks:
  - type: hero
    eyebrow: "An [LF Energy](https://lfenergy.org/) project · Linux Foundation"
    title: Synthetic smart meter data and real grid topology for energy research
    subtitle: Open source data community for synthetic smart meter data, the AI models that create it, and real transmission grid topology, for when customer and operating data can't be shared with researchers.
    image: images/opensynth-icon-color.svg
    style: light
    buttons:
      - { label: Get started, url: /get-started/ }
      - { label: View on GitHub, url: "https://github.com/OpenSynth-energy" }

  - type: intro
    heading: What is OpenSynth?
    text: |
      OpenSynth is an open data community for energy research. Its model repository holds generative AI models that a holder of smart meter data can train on its own data to create synthetic load profiles, with tests that check whether the output exposes real customers. Its data repository publishes the results, such as 10 million synthetic household profiles tagged by property type, energy rating, and low carbon technologies. It also hosts real grid topology published by RTE: five-minute snapshots of the French transmission network from 2021 to 2023, without power flows. It is built for researchers and grid operators who need realistic energy data that can be shared openly.
    wideImage: true
    image:
      src: images/opensynth-figure.png
      alt: Synthetic daily load profiles
      caption: Synthetic daily load profiles

  - type: cards
    heading: Key capabilities
    columns: 3
    from: capabilities
    link: {label: Explore capabilities, url: /capabilities/}

  - type: steps
    heading: What it's used for
    from: use-cases
    link: {label: More on use cases, url: /use-cases/}

  - type: intro
    heading: Start with the data
    text: |
      Every dataset is published on [Hugging Face](https://huggingface.co/OpenSynth), free to download. The grid data comes with Jupyter notebooks that run in the browser through Binder, so you can load a snapshot of the French transmission network and run a power flow without installing anything.
    link: { label: Get started, url: /get-started/ }

  - type: orgs
    heading: Who's involved
    intro: Grid operators, research institutes, and companies that contribute models, data, or code to OpenSynth.
    link: { label: See contributor activity on LFX Insights, url: "https://insights.linuxfoundation.org/project/opensynth" }

  - type: resources
    heading: Papers and talks
    featured: true
    link: { label: All resources, url: /resources/ }

  - type: cta
    heading: Join the OpenSynth community
    text: Follow the mailing list, chat on Slack, or join a community meeting.
    buttons:
      - { label: Get involved, url: /community/ }
      - { label: Mailing list, url: "https://lists.lfenergy.org/g/opensynth-discussion" }
---
