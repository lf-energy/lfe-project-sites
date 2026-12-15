---
title: OpenSynth
---

<!--
The home page, top to bottom. Each "## Heading {block=...}" is one section of the page; move a
section by moving its text. See EDITING.md for the kinds of section and their settings.
The banner shows the tagline and description from hugo.toml, and the text under the first
heading after it is the project's long description: these come from the project's overview at
LF Energy, so change them with LF Energy rather than here.
-->

## Banner {block="hero" eyebrow="An [LF Energy](https://lfenergy.org/) project · Linux Foundation" style="light" image="images/opensynth-icon-color.svg"}

[Get started](/get-started/) [View on GitHub](https://github.com/OpenSynth-energy)

## What is OpenSynth? {block="intro" wideImage="true"}

OpenSynth is an open data community for energy research. Its model repository holds generative AI models that a holder of smart meter data can train on its own data to create synthetic load profiles, with tests that check whether the output exposes real customers. Its data repository publishes the results, such as 10 million synthetic household profiles tagged by property type, energy rating, and low carbon technologies. It also hosts real grid topology published by RTE: five-minute snapshots of the French transmission network from 2021 to 2023, without power flows. It is built for researchers and grid operators who need realistic energy data that can be shared openly.

![Synthetic daily load profiles](images/opensynth-figure.png "Synthetic daily load profiles")

## Key capabilities {block="cards" columns="3"}

[Explore capabilities](/capabilities/)

### Synthetic demand data {icon="chart" url="/capabilities/#synthetic-demand-data"}

### Model training {icon="code" url="/capabilities/#model-training"}

### Privacy and fidelity testing {icon="shield" url="/capabilities/#privacy-and-fidelity-testing"}

### Transmission grid data {icon="diagram" url="/capabilities/#transmission-grid-data"}

### Historical demand data {icon="book" url="/capabilities/#historical-demand-data"}

### Open licenses {icon="link" url="/capabilities/#open-licenses"}

## What it's used for {block="steps"}

1. [Distribution planning](/use-cases/#distribution-planning)
2. [Low-voltage state estimation](/use-cases/#low-voltage-state-estimation)
3. [Sharing meter data safely](/use-cases/#sharing-meter-data-safely)
4. [AI training](/use-cases/#ai-training)
5. [Transmission grid research](/use-cases/#transmission-grid-research)

[More on use cases](/use-cases/)

## Start with the data {block="intro"}

Every dataset is published on [Hugging Face](https://huggingface.co/OpenSynth), free to download. The grid data comes with Jupyter notebooks that run in the browser through Binder, so you can load a snapshot of the French transmission network and run a power flow without installing anything.

[Get started](/get-started/)

## Who's involved {block="orgs"}

Grid operators, research institutes, and companies that contribute models, data, or code to OpenSynth.

[See contributor activity on LFX Insights](https://insights.linuxfoundation.org/project/opensynth)

## Papers and talks {block="resources" featured="true"}

[All resources](/resources/)

## Join the OpenSynth community {block="cta"}

Follow the mailing list, chat on Slack, or join a community meeting.

[Get involved](/community/) [Mailing list](https://lists.lfenergy.org/g/opensynth-discussion)
