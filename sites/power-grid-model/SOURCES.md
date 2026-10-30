# Sources

Prototype. Copy is adapted from `projects/power-grid-model/power-grid-model.md` in project-ecosystem, source_commit 1a27628 (Messaging and Reference sections only), also recorded as `sourceCommit` in hugo.toml.

- Tagline, Short description, Long description: verbatim.
- Key capabilities and Use cases: as written. Use-case evidence follows the overview's Messaging Notes: the 2024 Summit talk for daily operations, the PGM-DS blog post for operational and connection planning, and the DELVI case study for strategic planning.
- Who's involved: every Public: Yes row of the Adoption table (29). 13 logos, in the order and with the files of the approved flyer; the other 16 have no cached logo and are not shown.
- Home page image, caption, and alt text: as approved for the flyer and slide (projects/power-grid-model/slide/pgm-ds-network-overload.png).
- Accent: the flyer's green (#058467).
- Works with other LF Energy projects: Related projects (OpenSTEF, Shapeshifter).
- Resources: Learn more.

Not from the overview (checked 2026-10-30):

- Capabilities detail: docs user manual, calculations.md (power flow methods and their typical uses, state estimation inputs and outputs, IEC 60909 minimum and maximum short circuit currents and typical uses, batch updates, Cartesian product of batches, `threading` option, tap changing strategies); components.md (component list); serialization.md (JSON and msgpack); quickstart.md (row and columnar data, data validator).
- Companion libraries: READMEs of power-grid-model-io (conversions, Vision and pandapower per the overview) and power-grid-model-ds (Grid dataclass, rustworkx graph algorithms, visualization).
- At a glance: PyPI wheels for Linux, Windows, macOS (PyPI JSON, 1.13.217); conda-forge and build guide (README); OpenSSF Best Practices badge (README); MPL-2.0 (GitHub license field); release strategy (.github RELEASE.md); 10 million downloads (LF Energy blog, 2026-08-03).
- Get started: README install commands; quick start code and output verbatim from docs/quickstart.md; self_test from the same page.
- DELVI spotlight: the case study (lfenergy.org/power-grid-model-delvi): uneven adoption, no blanket upgrades, thousands of stochastic simulations at 15-minute steps, low, medium, and high adoption scenarios, load flows to anticipate voltage and capacity problems, cloud and multi-threading.
- Community: .github CONTRIBUTING, CODE_OF_CONDUCT, SECURITY, COMMUNITY (anyone using it may add their company), SUPPORT (Discussions, issues, professional support directory), GOVERNANCE (consensus, TSC), RELEASE.
- Logos and colors: lf-energy/artwork, projects/powergridmodel.

Not used: TSC member names, and download and contribution counts other than the 10 million milestone.
