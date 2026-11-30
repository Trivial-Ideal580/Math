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

All 21 are genuinely checked by the kernel, but they are not of equal weight.
The table below records what each one actually closes, so the count "21" is not
read as "21 substantive lemmas".

| Declaration | Kind | What it does |
|---|---|---|
| separation_translation | identity | `(a+c)-(b+c) = a-b`, closed by `ring` |
| admissible_translation | identity | translation invariance of `Admissible`, `simp` from the line above |
| energy_translation | identity | translation invariance of `energy`, `simp` from the line above |
| energy_nonneg | one-step | sum of nonnegative terms, one `Finset.sum_nonneg` |
| difference_identity | identity | rearranging four differences, `ring` |
| sign_flip_gap | one-step | `y ≤ -1`, `z ≥ 1` ⟹ `z-y ≥ 2`, `linarith` |
| pair_square_identity | identity | `2(a²+b²) = (a-b)²+(a+b)²`, `ring` |
| pair_gap_lower | substantive | `\|a-b\| ≥ 2` ⟹ `a²+b² ≥ 2`, needs the identity plus a hint `nlinarith` |
| pair_gap_equality | substantive | equality case forces `{a,b} = {1,-1}`, case split |
| shared_square_identity | identity | three-variable identity used below, `ring` |
| shared_gap_lower | substantive | two gaps ≥ 2 ⟹ `a²+b²+c² ≥ 8/3`, hint `nlinarith` |
| shared_gap_witness | identity | the rational witness evaluates to `8/3`, `norm_num` |
| four_identity | identity | rewriting the four-cycle energy, `ring` |
| square_of_unit_separation | one-step | `\|x\| ≥ 1` ⟹ `x² ≥ 1`, `nlinarith` |
| four_antipodal_lower | substantive | antipodal gaps ⟹ four-vertex energy ≥ 2 |
| four_antipodal_witness | identity | `fourEnergy 0 0 1 1 = 2`, `norm_num` |
| four_antipodal_exact | substantive | packages lower bound and witness into the exact statement |
| threshold_integer_step | substantive | integer rounding of a supplied real bound (39553.2944, 39553.2955) |
| energy_two_eq_quadratic | identity | `p = 2` case of `energy`, `simp` + `sq_abs` |
| four_model_identity | identity | `quadraticEnergy` on `Fin 4` equals `fourEnergy`, `ring` |
| four_model_lower | substantive | instantiates the four-vertex bound for `Admissible 2` |

Totals: 7 substantive, 2 one-step, 12 identities and rewrites.

AxiomAudit.lean prints actual dependencies of all these theorems. Only propext,
Classical.choice and Quot.sound occur. The added four_model_lower theorem is
stated directly for the Fin 4 energy model.
