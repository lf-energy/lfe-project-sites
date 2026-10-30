# Sources

Prototype. Copy is adapted from `projects/geisa/geisa.md` in project-ecosystem, source_commit 1afea8f (Messaging and Reference sections only), also recorded as `sourceCommit` in hugo.toml.

- Tagline, Short description, Long description: verbatim.
- Key capabilities and Use cases: as written. Use-case evidence: the wiki use case pages the overview's Messaging Notes name (Industry Working Group, saved in projects/geisa/context/wiki-2026-10-01/). The use-cases page says these are target use cases, not deployments, since the overview's maturity is R&D and the specification is pre-1.0.
- Who's involved: every Public: Yes row of the Adoption table (13; Span is Public: No), in the order and with the logo files of the approved flyer.
- Home page image, caption, and alt text: as approved for the flyer and slide (projects/geisa/slide/geisa-pillars.png).
- Accent: the flyer's green (#308259).
- Resources: Learn more. The 2024 press release is typed as News.

Not from the overview (checked 2026-10-30):

- Project website (geisa.lfenergy.org): the three pillars and their benefits (single head-end for several platforms, platform vendors not locked out, one interface for software vendors, Linux environment reuses existing libraries, virtual environment gives more hardware isolation), and the "Why GEISA?" lists for utilities and vendors (compare block on the capabilities page, trimmed to four each).
- Specification site (spec.geisa-energy.org): release 0.9.0, Draft Release, published 2026-07-17; development draft rebuilt from main; HTML and PDF.
- Specification README: reStructuredText and Sphinx, `schemas/` (Protocol Buffer definitions, JSON Schemas, profiles, examples), Community Specification License for the spec and Apache 2.0 for schemas, fork and pull request.
- Conformance README: three suites, `launch_conformance_tests.sh` with `--ip` or `--serial`, per-suite skip options, report generation, container support. License Apache-2.0.
- Community README and CONTRIBUTING: scope, not normative, Apache 2.0 default; folder list (applications, example implementations for ADM and API, platforms).
- Wiki: AMI2.0 Use Case Roadmap (961019905) for the roadmap lists; use case pages for details (Primary Fault Detection 1016954881, Waveform Capture 1007026223, Unauthorized Generation 1004929029, DER Communications 1045004289); Onboarding (66617382) for the meeting structure, Microsoft Teams, self-registration, and "your company does not have to join LF Energy"; Introduction (TSC).
- Logos and colors: lf-energy/artwork, projects/geisa.

Not used: meeting times (they change; linked instead), TSC member names, the product release roadmap's version targets, and the "For regulators and policymakers" list from the website.
