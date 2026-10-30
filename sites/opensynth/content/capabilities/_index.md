---
title: Capabilities
lead: OpenSynth is two things in one community. A model repository for creating synthetic smart meter data, and a data repository that publishes synthetic and real energy data openly.
blocks:
  - type: compare
    heading: Two repositories
    prosLabel: "What's in it"
    items:
      - title: Model repository
        text: Python code for generating synthetic smart meter data, [on GitHub](https://github.com/OpenSynth-energy/OpenSynth). An organization trains a model on its own smart meter data and shares the synthetic output.
        pros:
          - Generative models for household load profiles
          - Tests for privacy and fidelity before release
          - Tutorials as Jupyter notebooks
      - title: Data repository
        text: Datasets [on Hugging Face](https://huggingface.co/OpenSynth), ready to download and use. Synthetic profiles produced by contributors' models, cleaned public meter data, and real transmission grid topology.
        pros:
          - Synthetic household and large-customer profiles
          - Five-minute snapshots of the French transmission network, 2021 to 2023, with [tutorials on GitHub](https://github.com/OpenSynth-energy/D-GITT)
          - Cleaned public smart meter datasets from four countries

  - type: cards
    heading: Key capabilities
    columns: 2
    from: capabilities
    detail: true

  - type: facts
    heading: What's published
    items:
      - title: Synthetic household profiles
        icon: chart
        points:
          - Faraday 3.1, 4.0, and 5.0 (Centre for Net Zero)
          - 10 million profiles in 4.0 and 5.0
      - title: Synthetic large-customer profiles
        icon: chart
        points:
          - GLASS (TU Delft)
          - 15-minute daily profiles
      - title: Transmission grid
        icon: diagram
        points:
          - D-GITT RTE7000, 2021, 2022, and 2023 (RTE)
          - Reconstructed time series (AI4OPT)
          - 7K Challenge snapshots
      - title: Historical demand
        icon: book
        points:
          - Cleaned public datasets from the UK, the Netherlands, Germany, and Australia (TU Delft)
    link: { label: Browse all datasets, url: "https://huggingface.co/OpenSynth" }

  - type: cards
    heading: Works with other LF Energy projects
    columns: 1
    items:
      - title: PowSyBl
        meta: Grid analysis
        text: D-GITT's grid snapshots are in PowSyBl's XIIDM format, and its tutorials use PyPowSyBl to load them, convert formats, and run power flow and security analysis.
        url: "https://lfenergy.org/projects/powsybl/"

  - type: cta
    heading: Use the data in your own work
    text: Download a dataset from Hugging Face, or open the grid data tutorials in your browser.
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
