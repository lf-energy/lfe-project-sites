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
    items:
      - title: Synthetic demand data
        icon: chart
        text: Household load profiles for chosen household types, such as property type, energy rating, low carbon technologies, or tariff, and 15-minute profiles for large non-household customers
        points:
          - The latest Faraday household dataset holds 10 million synthetic profiles, trained on over 1 billion readings from 1 million UK households
          - Profiles are labelled by property type, energy performance rating, low carbon technologies (heat pumps, EVs, solar PV), tariff type, season, and one of 30 location clusters
          - GLASS adds synthetic daily profiles for large-customer smart meters, 96 values a day at 15-minute resolution
        more: { label: Datasets on Hugging Face, url: "https://huggingface.co/OpenSynth" }
      - title: Model training
        icon: code
        text: Generative models that an organization trains on its own smart meter data to produce synthetic profiles, with optional differential privacy
        points:
          - Train on your own data, then publish the synthetic output instead of the real readings
          - A streaming option trains on datasets too large to fit in memory
          - A command downloads and prepares the public Low Carbon London dataset to train on
        more: { label: Model repository on GitHub, url: "https://github.com/OpenSynth-energy/OpenSynth" }
      - title: Privacy and fidelity testing
        icon: shield
        text: Checks whether synthetic profiles reveal real households, and compares their seasonal peaks and daily and weekly patterns with the real data
        points:
          - Privacy tests check whether an attacker could tell that a real household was in the training data
          - Fidelity tests compare seasonal peaks and daily and weekly patterns between synthetic and real profiles
          - The evaluation approach is published as a research paper
        more: { label: "Read the paper: Defining 'Good'", url: "https://arxiv.org/abs/2407.11785" }
      - title: Transmission grid data
        icon: diagram
        text: Node-breaker snapshots of the French network, about 7,000 nodes from 63 to 400 kV, every five minutes for 2021 to 2023, in PowSyBl's XIIDM format, plus reconstructed load and generation time series
        points:
          - Published by RTE as the D-GITT RTE7000 datasets, one per year
          - "Topology only: injections and power flows are removed for privacy and security"
          - A separate dataset from AI4OPT reconstructs load and generation time series from public sources; its matching is heuristic
        more: { label: Grid data tutorials, url: "https://github.com/OpenSynth-energy/D-GITT" }
      - title: Historical demand data
        icon: book
        text: Cleaned public smart meter datasets from the UK, the Netherlands, Germany, and Australia
        points:
          - Gathered by TU Delft into one consistent format, with an identifier, timestamp, consumption, and resolution for every reading
          - Sources include Low Carbon London, Liander open data, and Open Power System Data
        more: { label: TU Delft electricity consumption dataset, url: "https://huggingface.co/datasets/OpenSynth/TUDelft-Electricity-Consumption-1.0" }
      - title: Open licenses
        icon: link
        text: Code and data that can be reused, including commercially
        points:
          - Code in both GitHub repositories under the Apache License 2.0
          - Every dataset on Hugging Face under the Community Data License Agreement, Permissive 2.0
        more: { label: Get started, url: /get-started/ }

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
---
