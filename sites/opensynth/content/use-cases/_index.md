---
title: Use cases
---

Researchers and grid operators use OpenSynth's data where real customer and operating data can't be shared, from distribution planning to AI training and transmission grid studies.

## What it's used for {block="usecases"}

### Distribution planning

Estimate substation and feeder loads under different heat pump, EV, and solar uptake scenarios for distribution planning

- White paper, 2025: [Synthetic Data for Smart Energy](https://cdn.sanity.io/files/lrxd4jqj/production/5e309155a488a8ef5d4e20660e1699440f197744.pdf)

### Low-voltage state estimation

Supply pseudo-measurements for low-voltage state estimation where grid measurements are sparse

- White paper, 2025: [Synthetic Data for Smart Energy](https://cdn.sanity.io/files/lrxd4jqj/production/5e309155a488a8ef5d4e20660e1699440f197744.pdf)

### Sharing meter data safely

Release a synthetic version of a utility's or supplier's smart meter data for outside research, after testing it for privacy leaks

Centre for Net Zero trained its Faraday model on Octopus Energy smart meter readings and published 10 million synthetic household profiles from it.

- Research paper, 2024: [Faraday: Synthetic Smart Meter Generator for the Smart Grid](https://arxiv.org/abs/2404.04314)
- Research paper, 2024: [Defining 'Good': Evaluation Framework for Synthetic Smart Meter Data](https://arxiv.org/abs/2407.11785)

### AI training

Train and test AI models on realistic demand data before fine-tuning them on an organization's own data

- White paper, 2025: [Synthetic Data for Smart Energy](https://cdn.sanity.io/files/lrxd4jqj/production/5e309155a488a8ef5d4e20660e1699440f197744.pdf)

### Transmission grid research

Develop and benchmark topology optimization, power flow, and injection reconstruction methods on a full-size real transmission network

The D-GITT tutorials load RTE's snapshots with PyPowSyBl and run power flow and security-constrained analysis.

- LF Energy Summit talk, 2025: [OpenSynth Expands with D-GITT & RTE7000](https://lfenergysummiteu2025.sched.com/event/26Iyu/opensynth-expands-with-d-gitt-rte7000-open-transmission-system-data-for-grid-aware-innovation-geethu-joseph-cresym-josep-fanals-batllori-eroots-analytics)

### Using OpenSynth data another way? {closing="true"}

Tell the community about it. Stories from users help others decide where to start.

[Join the mailing list](https://lists.lfenergy.org/g/opensynth-discussion)

## The 7K Challenge, on RTE's real transmission network {block="spotlight" eyebrow="Community challenge" logo="images/orgs/rte.png"}

Building a grid model takes both the topology and the injections. RTE's public network has the topology but not the injections, so power flows can't be run on it as published.

The 7K Challenge, opened at the LF Energy Summit in September 2026, asks participants to reconstruct the injections from public sources, and scores each submission against real measurements. CRESYM and eRoots Analytics launched it, on topology that RTE published through OpenSynth.

- **~7,000**: Nodes in the French transmission network model
- **63 to 400 kV**: Voltage levels covered
- **5 minutes**: Snapshot interval, 2021 to 2023

[Kickoff talk](https://lfenergysummiteu2026.sched.com/event/2PMYr/opensynth-dataset-extension-7k-challenge-pierre-olivier-cayetanot-cresym-josh-cooney-mercadal-eroots-analytics) [Challenge snapshots](https://huggingface.co/datasets/OpenSynth/7K-Challenge-snapshots)

## Who's involved {block="orgs"}

Grid operators, research institutes, and companies that contribute models, data, or code to OpenSynth.

[See contributor activity on LFX Insights](https://insights.linuxfoundation.org/project/opensynth)

## Try it on your own problem {block="cta"}

Download a dataset, or open the grid data tutorials in your browser.

[Get started](/get-started/) [Datasets on Hugging Face](https://huggingface.co/OpenSynth)
