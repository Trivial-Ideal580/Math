# Proposition coverage

The Chinese and English manuscripts have 30 numbered results. Every paper-level result remains outside a complete Lean formalization. The table records narrower checked components explicitly. Specifications are proposition definitions, not theorem assumptions introduced as axioms.

| Result | Label | Audit status | Lean declarations | Scope |
|---|---|---|---|---|
| 2.1 | thm:half | partial local audit + specification | AntipodalSpecification; four_antipodal_exact; four_model_lower; pair_gap_lower; pair_gap_equality | The four-vertex p=2 case and local gap/equality are proved. The general statement is an unproved Prop definition. |
| 2.2 | thm:bounds | partial local audit | pair_gap_lower; shared_gap_lower; shared_gap_witness | Checks local quadratic inequalities, not the complete grid/gap theorem for all p. |
| 2.3 | cor:long | paper proof only | — | No full Lean proof. |
| 3.1 | thm:integer | specification only | IntegralSpecification | The strict-concavity integrality assertion is defined as a Prop. It is not proved in Lean. |
| 3.2 | thm:active | paper proof only | — | No full Lean proof. |
| 3.3 | 3.3 | paper proof only | — | No full Lean proof. |
| 4.1 | prop:s1 | paper proof only | — | No full Lean proof. |
| 4.2 | prop:p0 | paper proof only | — | No full Lean proof. |
| 4.3 | prop:pinf | paper proof only | — | No full Lean proof. |
| 4.4 | prop:binary | paper proof only | — | No full Lean proof. |
| 4.5 | prop:phases | paper proof only | — | No full Lean proof. |
| 5.1 | thm:triple | paper proof only | — | No full Lean proof. |
| 5.2 | cor:reentrant | paper proof only | — | No full Lean proof. |
| 5.3 | thm:threshold | Python certificate + partial Lean audit + specification | ThresholdSpecification; threshold_integer_step | Lean checks integer rounding of a supplied real bound only. The numerical certificate runs in Python; its connection to the analytic phase theorem is the paper proof. |
| 5.4 | 5.4 | paper proof only | — | No full Lean proof. |
| 6.1 | thm:gammale | paper proof only | — | No full Lean proof. |
| 6.2 | thm:gammagt | paper proof only | — | No full Lean proof. |
| 7.1 | prop:nonaligned | paper proof only | — | No full Lean proof. |
| 7.2 | thm:oneside | paper proof only | — | No full Lean proof. |
| 7.3 | thm:localconcave | paper proof only | — | No full Lean proof. |
| 7.4 | thm:defect | paper proof only | — | No full Lean proof. |
| 7.5 | prop:oddhalf | specification only | OddHalfSpecification | Defined as a Prop, without a Lean proof. |
| 7.6 | cor:strictfail | paper proof only | — | No full Lean proof. |
| 7.7 | thm:escape | paper proof only | — | No full Lean proof. |
| 7.8 | cor:allgrids | paper proof only | — | No full Lean proof. |
| 7.9 | cor:sharpescape | paper proof only | — | No full Lean proof. |
| 8.1 | thm:stair | paper proof only | — | No full Lean proof. |
| 8.2 | 8.2 | paper proof only | — | No full Lean proof. |
| 8.3 | thm:blockdp | paper proof only | — | No full Lean proof. |
| 8.4 | thm:poly | paper proof only | — | No full Lean proof. |

## Kernel-checked declarations

- separation_translation
- admissible_translation
- energy_translation
- energy_nonneg
- difference_identity
- sign_flip_gap
- pair_square_identity
- pair_gap_lower
- pair_gap_equality
- shared_square_identity
- shared_gap_lower
- shared_gap_witness
- four_identity
- square_of_unit_separation
- four_antipodal_lower
- four_antipodal_witness
- four_antipodal_exact
- threshold_integer_step
- energy_two_eq_quadratic
- four_model_identity
- four_model_lower

AxiomAudit.lean prints actual dependencies of all these theorems. Only propext, Classical.choice and Quot.sound occur. The added four_model_lower theorem is stated directly for the Fin 4 energy model.
