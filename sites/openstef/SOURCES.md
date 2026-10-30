# Sources

Prototype. Copy is adapted from `projects/openstef/openstef.md` in project-ecosystem, source_commit 1a27628 (Messaging and Reference sections only), also recorded as `sourceCommit` in hugo.toml.

- Tagline, Short description, Long description: verbatim.
- Key capabilities and Use cases: as written. Use-case details and evidence follow the overview's Messaging Notes: the docs' use-case table (Introduction to energy forecasting) for transport forecasts, grid losses, and free capacity; Alliander's case study and E.ON's 2026 Summit talk for congestion; the Sigholm case study for district heating.
- Who's involved: every Public: Yes row of the Adoption table (all 5), in the order and with the logo files of the approved flyer.
- Home page image, caption, and alt text: as approved for the flyer (projects/openstef/images/openstef-diagram.png).
- Accent: the flyer's green (#058561).
- Works with other LF Energy projects: Related projects (Power Grid Model, Shapeshifter).
- Resources: Learn more. The FOSDEM 2026 talk carries the YouTube upload date, as in the overview.

Not from the overview (checked 2026-10-30):

- Capabilities detail: OpenSTEF docs (openstef.github.io/openstef): Probabilistic forecasting guide (quantile columns, median as point forecast, calibration), Component splitting (solar, wind, residual), Models (forecasters to presets), Foundation models (no per-target training, works from day one, baseline), Reliability and fallback (frozen meters, missing weather data, fallback forecasters), BEAM (no future data leakage, results by lead time and window), Benchmark results (Liander 2024 dataset), Deployment (three patterns; examples run on the Liander dataset).
- Install and quick start: README (Python 3.12+, 64-bit Windows, macOS, Linux; pip commands; CPU and GPU builds) and examples/tutorials/forecasting_quickstart.py (code trimmed to the training and forecasting steps; arguments unchanged).
- Sigholm spotlight: the Sigholm case study (lfenergy.org, 2025-12-16): hourly workflows, per-facility models, weekly retraining deployed only when verified, first use in district heating, ~20,000 forecasts a week, ~4 seconds a cycle, ~40% of Sweden's district heating production.
- Alliander and E.ON details: Alliander case study ("hundreds of locations"); E.ON per the overview's Messaging Notes (2026 Summit deck).
- Community: OpenSTEF .github (CONTRIBUTING, CODE_OF_CONDUCT, SECURITY, SUPPORT, PROJECT_GOVERNANCE: consensus, TSC, four-weekly community meetings); contributor guide in the docs.
- Logos and colors: lf-energy/artwork, projects/openstef. The home page banner uses `*-icon-on-dark.svg`: the color icon with its navy parts turned white, since they matched the banner's navy and disappeared (2026-10-30). Everywhere else uses the official files.

Not used: the Sigholm platform's product name and procurement scores, TSC member names, and comparisons with other forecasting libraries (Messaging Notes, competitive context).
