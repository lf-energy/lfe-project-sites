---
title: Contingency screening
weight: 40
---

Build models for fast N-1 and N-k contingency screening, with flagged cases passed to a conventional AC solver

Contingency analysis checks what happens if one or more grid components fail. A fast model screens the full set of outages, and only the cases it flags go to a full AC power flow, so operators can check far more cases while the AC solver still confirms every flagged one.

- Blog post, 2026: [A neural solver for the power grid](https://research.ibm.com/blog/gridfm-neural-solver-power-grid)
- Research paper, 2026: [GENCO](https://arxiv.org/abs/2608.09921)
