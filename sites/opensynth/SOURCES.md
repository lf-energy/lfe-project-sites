# Sources

Prototype. Copy is adapted from `projects/opensynth/opensynth.md` in project-ecosystem, source_commit 1a27628 (Messaging and Reference sections only), also recorded as `sourceCommit` in hugo.toml.

- Tagline, Short description, Long description: verbatim.
- Key capabilities and Use cases: as written. Use-case evidence links come from Learn more and the Messaging Notes (white paper section 4.3 for planning, state estimation, and AI training).
- Who's involved: every Public: Yes row of the Adoption table (all 7), in the order and with the logo files of the approved flyer.
- Home page image, caption, and alt text: as approved for the OpenSynth flyer and slide (projects/opensynth/slide/opensynth-lct-profiles.png).
- Accent: the flyer's navy (#183868).
- Works with other LF Energy projects: Related projects (PowSyBl).
- Resources: Learn more. The white paper has only a month and shows as April 2025.

Not from the overview (checked 2026-10-30):

- Model repository and get started: OpenSynth README (develop branch, the default): Pipenv and pyenv, `make setup`, the Typer app, the Low Carbon London download, notebook folders (energydiff, faraday, fidelity, streaming). License Apache-2.0 from the GitHub license field.
- Grid data tutorials: D-GITT README (tutorial list, Binder links, `pip install jupyter` / `pip install pypowsybl`, Python 3.12 recommended).
- Dataset details: Hugging Face cards. cnz-faraday-5.0 (10 million profiles, over 1 billion readings, 1 million Octopus Energy UK households, labels incl. tariff and 30 location clusters); tud-glass (large-customer daily profiles, 96 values at 15-minute resolution); TUDelft-Electricity-Consumption-1.0 (format, sources incl. Low Carbon London, Liander open data, Open Power System Data); AI4OPT-TS4PS-RTE7000 (reconstruction from public sources, heuristic matching); 7K-Challenge-snapshots; D-GITT-RTE7000-2021 (injections and flows removed). All CDLA-Permissive-2.0. Dataset list from the Hugging Face API.
- 7K Challenge spotlight: kickoff deck, LF Energy Summit 2026 (projects/opensynth/context/2026-09-15_summit-7k-challenge-kickoff.pdf, slides 4 and 6, CC BY): topology plus injections, reconstruct injections, scored against real-life measurements, ~7,000 nodes, 63 to 400 kV, 2021 to 2023 every five minutes. Presenters' organizations from the Summit session title. The deck's slides marked "restricted distribution" (organizations' roles, scoring details) are not used.
- Privacy tests described by what they check (membership inference), per the overview's Messaging Notes.
- Logos and colors: lf-energy/artwork, projects/opensynth. The home page banner uses `*-icon-on-dark.svg`: the color icon with its navy parts turned white, since they matched the banner's navy and disappeared (2026-10-30). Everywhere else uses the official files.

Not used: model names beyond Faraday and GLASS, and the use of OpenSynth data by named organizations that the overview leaves out (Messaging Notes, Adoption decisions).
