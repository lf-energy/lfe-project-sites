# Sources

Copy is adapted from `projects/powsybl/powsybl.md` in project-ecosystem, source_commit 1a27628 (Messaging and Reference sections only), also recorded as `sourceCommit` in hugo.toml.

- Tagline, Short description, Long description: verbatim (home hero and "What is PowSyBl?").
- Key capabilities: themes and text as written, in the overview's order (Analysis first); the capabilities page adds detail points from the documentation below.
- Use cases: as written; supporting links come from Learn more.
- Who's involved: every Public: Yes row of the Adoption table (six, all with logos), in the order and with the logo files of the PowSyBl flyer: utilities and regional coordination centres first, LF Energy members first within each group, then alphabetical.
- Home page image, caption, and alt text: the network-area crop, caption, and alt text approved for the PowSyBl flyer (projects/powsybl/flyer/). The two-diagram image stays on the capabilities page.
- Accent: secondaryText is #6F2277, the accent approved for the flyer; the coral it replaced read as brown when darkened.
- Works with other LF Energy projects: Related projects, with module names removed. FIDOpower left out (no current integration).
- Resources: Learn more.

From the PowSyBl documentation and repositories (read 2026-10-29):

- Capabilities, "Building blocks" list: powsybl.readthedocs.io landing page (component groups: core, visualization, simulators, European coordination, Python); "plug your own simulator": powsybl-core docs, Simulation.
- Releases (every two to three months; release candidate about two weeks ahead): powsybl.readthedocs.io, Release train.
- Analysis points: powsybl-core docs, Security analysis, Sensitivity analysis (RSC capacity calculation example), Short-circuit analysis, Dynamic security analysis.
- Data exchange points: powsybl-core docs, Grid exchange formats (import/export table).
- Remedial action optimization points: OpenRAO docs, "What is OpenRAO?" (capacity calculation, local and coordinated security analysis, redispatching and countertrading costs, collaboration among TSOs with national specificities).
- Simulation points: powsybl-core docs, Dynamic simulation and Dynamic security analysis; multi-variant simulation from the docs landing page.
- Network diagram points: powsybl-diagram README (network-area and single-line diagrams, voltage level/substation/zone diagrams, automatic or CGMES DL layout, SVG with CSS); Jupyter display from the docs landing page.
- Command line (iTools): powsybl-core docs, iTools (commands include loadflow and convert-network; Windows or Linux terminal). The Julia binding is a proof of concept and is left out.
- Get started page and home code sample: pypowsybl README (install commands, IEEE 14-bus example, PyPI for Linux/Windows/macOS) and powsybl-core README (Java, tutorials link).
- License MPL-2.0: GitHub license field on powsybl-core and pypowsybl.
- Contributing guide, code of conduct, security policy links: powsybl-core and pypowsybl READMEs.

From the TenneT case study (Learn more, 2026-04-02):

- Use cases page, TenneT spotlight: ReFlow runs TenneT Netherlands' grid security analyses on PowSyBl in parallel on CIM/CGMES 3.0 inputs; at least tenfold faster than the previous solution; calculation times from minutes to seconds; first production release five months after project start (October 2025 to March 2026).
- Use case details: RTE maintains PowSyBl and uses it across its grid operations; Baltic RCC and Coreso rely on it for the European Merging Function and coordinated security analysis.

Removed: lifecycle stage and special interest group (Alex, 2026-10-29: stage not shown on the sites).

Logos and colors: lf-energy/artwork, projects/powsybl (icon SVG fills #FFB259, #6F2277, #FD495C).
