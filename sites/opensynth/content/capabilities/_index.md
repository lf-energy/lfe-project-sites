---
title: Capabilities
---

OpenSynth is two things in one community. A model repository for creating synthetic smart meter data, and a data repository that publishes synthetic and real energy data openly.

## Two repositories {block="compare"}

### Model repository

Python code for generating synthetic smart meter data, [on GitHub](https://github.com/OpenSynth-energy/OpenSynth). An organization trains a model on its own smart meter data and shares the synthetic output.

#### What's in it

- Generative models for household load profiles
- Tests for privacy and fidelity before release
- Tutorials as Jupyter notebooks

### Data repository

Datasets [on Hugging Face](https://huggingface.co/OpenSynth), ready to download and use. Synthetic profiles produced by contributors' models, cleaned public meter data, and real transmission grid topology.

#### What's in it

- Synthetic household and large-customer profiles
- Five-minute snapshots of the French transmission network, 2021 to 2023, with [tutorials on GitHub](https://github.com/OpenSynth-energy/D-GITT)
- Cleaned public smart meter datasets from four countries

## Key capabilities {block="cards" columns="2"}

### Synthetic demand data {icon="chart"}

Household load profiles for chosen household types, such as property type, energy rating, low carbon technologies, or tariff, and 15-minute profiles for large non-household customers

- The latest Faraday household dataset holds 10 million synthetic profiles, trained on over 1 billion readings from 1 million UK households
- Profiles are labelled by property type, energy performance rating, low carbon technologies (heat pumps, EVs, solar PV), tariff type, season, and one of 30 location clusters
- GLASS adds synthetic daily profiles for large-customer smart meters, 96 values a day at 15-minute resolution

[Datasets on Hugging Face](https://huggingface.co/OpenSynth)

### Model training {icon="code"}

Generative models that an organization trains on its own smart meter data to produce synthetic profiles, with optional differential privacy

- Train on your own data, then publish the synthetic output instead of the real readings
- A streaming option trains on datasets too large to fit in memory
- A command downloads and prepares the public Low Carbon London dataset to train on

[Model repository on GitHub](https://github.com/OpenSynth-energy/OpenSynth)

### Privacy and fidelity testing {icon="shield"}

Checks whether synthetic profiles reveal real households, and compares their seasonal peaks and daily and weekly patterns with the real data

- Privacy tests check whether an attacker could tell that a real household was in the training data
- Fidelity tests compare seasonal peaks and daily and weekly patterns between synthetic and real profiles
- The evaluation approach is published as a research paper

[Read the paper: Defining 'Good'](https://arxiv.org/abs/2407.11785)

### Transmission grid data {icon="diagram"}

Node-breaker snapshots of the French network, about 7,000 nodes from 63 to 400 kV, every five minutes for 2021 to 2023, in PowSyBl's XIIDM format, plus reconstructed load and generation time series

- Published by RTE as the D-GITT RTE7000 datasets, one per year
- Topology only: injections and power flows are removed for privacy and security
- A separate dataset from AI4OPT reconstructs load and generation time series from public sources; its matching is heuristic

[Grid data tutorials](https://github.com/OpenSynth-energy/D-GITT)

### Historical demand data {icon="book"}

Cleaned public smart meter datasets from the UK, the Netherlands, Germany, and Australia

- Gathered by TU Delft into one consistent format, with an identifier, timestamp, consumption, and resolution for every reading
- Sources include Low Carbon London, Liander open data, and Open Power System Data

[TU Delft electricity consumption dataset](https://huggingface.co/datasets/OpenSynth/TUDelft-Electricity-Consumption-1.0)

### Open licenses {icon="link"}

Code under the Apache License 2.0; every dataset on Hugging Face under the Community Data License Agreement, Permissive 2.0

[Get started](/get-started/)

## What's published {block="facts"}

[Browse all datasets](https://huggingface.co/OpenSynth)

### Synthetic household profiles {icon="chart"}

- Faraday 3.1, 4.0, and 5.0 (Centre for Net Zero)
- 10 million profiles in 4.0 and 5.0

### Synthetic large-customer profiles {icon="chart"}

- GLASS (TU Delft)
- 15-minute daily profiles

### Transmission grid {icon="diagram"}

- D-GITT RTE7000, 2021, 2022, and 2023 (RTE)
- Reconstructed time series (AI4OPT)
- 7K Challenge snapshots

### Historical demand {icon="book"}

- Cleaned public datasets from the UK, the Netherlands, Germany, and Australia (TU Delft)

## Works with other LF Energy projects {block="cards" columns="1"}

### PowSyBl {meta="Grid analysis" url="https://lfenergy.org/projects/powsybl/"}

D-GITT's grid snapshots are in PowSyBl's XIIDM format, and its tutorials use PyPowSyBl to load them, convert formats, and run power flow and security analysis.

## Use the data in your own work {block="cta"}

Download a dataset from Hugging Face, or open the grid data tutorials in your browser.

[Get started](/get-started/) [Datasets on Hugging Face](https://huggingface.co/OpenSynth)
