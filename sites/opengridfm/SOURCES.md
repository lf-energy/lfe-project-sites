# Sources

Prototype. Copy is adapted from `projects/opengridfm/opengridfm.md` in project-ecosystem, source_commit 1a27628 (Messaging and Reference sections only), also recorded as `sourceCommit` in hugo.toml.

- Tagline, Short description, Long description: verbatim.
- Key capabilities and Use cases: as written. Use-case evidence links come from Learn more.
- Who's involved: every Public: Yes row of the Adoption table (all 8). Logo files as on the approved slide (Community Logos cache), Artelys and RTE as already used on the PowSyBl and OpenSynth sites. Members checked on lfenergy.org/members, 2026-12-15.
- Framework diagram, alt text, and source: as in the lfenergy.org web page copy (projects/opengridfm/web/), from the Hydro-Québec and Artelys 2026 Summit deck, p2. The web copy notes that reuse should be confirmed with them before publishing.
- Works with other LF Energy projects: Related projects (PowSyBl, Dynaωo).
- Hydro-Québec spotlight (use cases page): Messaging Notes, "Validation on operational data" (IBM blog; GENCO abstract): a full year of SCADA data, 1,200-bus transmission network, research validation not deployment. Six GENCO checkpoints: Messaging Notes, "Pretrained models".
- Resources: Learn more. The IBM blog post is grouped as an article.
- Accent: no flyer yet; the logo blue (#002D9C) is `secondaryText`, the logo orange (#FF9B00) the accent. The home page uses the light banner (style: light), since the color icon's blue would disappear on the dark one.

Not from the overview (checked 2026-12-15):

- Capabilities detail and get started: gridfm-datakit README (Python 3.10 to 3.14, `pip install gridfm-datakit`, `gridfm_datakit setup_pm` for Julia, PowerModels, and Ipopt, the `generate` and `validate` commands, the `powsybl` extra, the interactive interface); gridfm-graphkit README (Python 3.10 to 3.12, CPU install command, `MLFLOW_ALLOW_FILE_STORE`, `train`/`finetune`/`evaluate`/`predict`, Docker and Apptainer images, `--compute_dc_ac_metrics`); gridfm-tutorials README (Colab and Codespaces tutorials); gridfm-graphkit-module-template README (plugin model without forking graphkit); gridfm-paper-genco repository description. Perturbation types from the overview's Messaging Notes.
- Vision page (kept broad on purpose, Alex, 2026-12-15): "A Perspective on Foundation Models for the Electric Power Grid" (arXiv:2407.09434v2, Joule 2024; projects/opengridfm/context/2024-11-12_gridfm.pdf). The opening essay paraphrases sections 1 to 4 (growing complexity and uncertainty, the training-data and transferability barriers, pre-train once and fine-tune with private data, open source collaboration in the conclusion). "Where it could go" condenses Figure 4's eight application areas. "What guides it" draws on the conclusion (open source), section 4 (fine-tuning on each utility's private data), and section 3.3 (trust; power flow results checkable against the physics). "Next" reflects work under way in the 2026 Summit deck (dynamic data, p6), the distribution repositories, and the incubation request's planned application repositories, without naming them.

Not used: GENCO's speed figures; the TAC proposal's expected speed-up; community size figures (they belong to gridfm.org); organizations not marked Public: Yes; repositories with no content yet (gridfm-bench, gridfm-dynamics, gridfm-datascope, gridfm-load-disaggregation).
