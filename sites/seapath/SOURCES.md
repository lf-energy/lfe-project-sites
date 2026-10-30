# Sources

Prototype. Copy is adapted from `projects/seapath/seapath.md` in project-ecosystem, source_commit 22c57af (Messaging and Reference sections only), also recorded as `sourceCommit` in hugo.toml.

- Tagline, Short description, Long description: verbatim.
- Key capabilities and Use cases: as written, including the overview's audience groups (For grid operators, For vendors) as two sections on the use-cases page; the capabilities and use-cases pages add sentences from the Long description and links from Learn more.
- Who's involved: every Public: Yes row of the Adoption table (all 20). Utilities first, then the rest; LF Energy members first in each group (lfenergy.org/members, 2026-10-29), then alphabetical. 14 logos from the Community Logos cache and the slide folder; Amprion, Avangrid, Welotec, SCLE, SDEL and Siemens Energy have no logo yet and are not shown (organizations appear only with a logo); add them when their logos are fetched.
- Home page image, caption and alt text: the crop, caption and alt text approved for the SEAPATH flyer (projects/seapath/flyer/, 2026-10-28). The full substation diagram stays on the capabilities page.
- Works with other LF Energy projects: Related projects (CoMPAS).
- Resources: Learn more. Two case studies have only a year in the overview and show the year alone.

Not from the overview (checked against primary sources, 2026-10-20):

- Get started page: READMEs of seapath/virtual-cluster, build_debian_iso, ansible, and yocto-bsp; repo list of the seapath GitHub org.
- License Apache-2.0: GitHub license field on ansible, meta-seapath, build_debian_iso, virtual-cluster, yocto-bsp.
- Contributing guide, code of conduct, security policy, governance, adopters list: seapath/.github.
- "Grid operators, PAC vendors, hardware makers, and Linux distributions": categories in seapath/.github ADOPTERS.md.
- Logos and colors: lf-energy/artwork, projects/seapath (knockout-white used on dark backgrounds).

From the SEAPATH wiki (lf-energy.atlassian.net/wiki/spaces/SEAP, read 2026-10-29; page ID and last edit):

- Capabilities, architecture list: Virtual machines on SEAPATH (534347782, 2025-12-02), High availability cluster (100302902, 2025-11-25), Hypervisor network (467632142, 2025-12-02), architecture diagram.
- Capabilities, detail points: Real-time on SEAPATH (519110660, 2025-11-20); Hypervisor network (467632142); High availability cluster (100302902); Cluster redundancy (538509387, 2025-12-03); Cluster fail-over (538968142, 2026-03-16); ABB SSC600 SW (145522874); Virtual machines on SEAPATH (534347782); Containers on SEAPATH (437354585, 2026-06-11); Using a graphical interface (31821263, 2025-10-01, Cockpit); Supervision (512294934); Cybersecurity (551288856, 2025-12-05); Time synchronization on SEAPATH (420282369, 2025-11-25).
- Standalone or cluster: Standalone or cluster setup (554860559, 2025-12-08).
- What it runs on, server requirements: Hardware requirements (421756954, 2025-12-08). Operating systems are the overview's list.
- Use cases, details and RTE spotlight: RTE R#SPACE (215351298, 2026-02-27) and RTE VIP'R (363003906, 2026-06-26). The R#SPACE page gives RTE's 2030 target as both "100 bays" and "100 substations", so the site leaves the number out. VIP'R's lab test is described there as planned by the end of 2026, with field testing in 2027 if successful.
- Vendor use cases, details and evidence: ABB - SSC600 SW (145522874), SEAPATH benchmark (211615748), Hardware requirements (421756954); the 2024 vIED talk is in the overview's Learn more.
- Use case 3 detail: Cluster redundancy (538509387).
- Use case 2 detail: Containers on SEAPATH and Virtual machines on SEAPATH (Ansible deployment).

Not used: the wiki's comparison with other hypervisor platforms (neutrality), contact names and emails on the Initiatives page, and its list of operators evaluating SEAPATH (two of them have no logo, and statuses date quickly).
