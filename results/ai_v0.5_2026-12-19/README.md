# ARL v0.5 — aggregate AI diagnostic results (2026-12-19)

All 91 non-training articles were independently coded by both procedures, with 50 predefined articles used for the reliability gate and 41 for the main phase. In total, 182 records passed structural validation. The ten training articles are not part of the diagnostic analysis.

## Hypotheses
- H1 and H3 were not tested because required components failed the prespecified reliability gate. This is not evidence against either hypothesis.
- H2: favourable Identity in national coverage was 16/71 versus 2/10 under Coder 01 and 15/71 versus 2/10 under Coder 02 (Fisher p=1.00 in both). No convincing case difference. Removing 17 earlier-window exceptions changes the direction for both coders; no significant result emerges.
- H4: favourable Need in Minnesota versus national PARRIS coverage was 6/7 versus 9/10 under both coders (p=1.00), opposite the hypothesis direction. Favourable Reciprocity was more common locally (3/7 vs 3/10 for Coder 01, 4/7 vs 3/10 for Coder 02), but uncertainty was wide and neither comparison yielded p<.05. Within-window sensitivity does not yield a significant finding.
- H5: the favourable-judgment voice composite was blocked. Direct refugee voice had higher local medians (3.0 versus 0.0/0.5) in both independent analyses, and refugee source-count medians were higher locally (2.0 or 1.0 vs 0.5), but neither measure reached diagnostic significance. Source counts remain especially provisional given the locked reliability flags. The within-window sensitivity gives a local vs national median of 1 vs 1 for Coder 02 refugee source count.
- No criterion logistic regression was fitted because eligibility or events-per-parameter/contrast/rank requirements prevented estimation.

## Research questions
- RQ1: Both independent coders agree on both Need-direction codes for each of the 91 articles. Both favourable and unfavourable Need judgments coexist in 69/74 Afrikaner articles (93.2%) versus 1/17 PARRIS articles (5.9%). Favourable-only Need appears in 2/74 Afrikaner articles (2.7%) and 14/17 PARRIS articles (82.4%). This refers to the presence of judgments in the text, not necessarily the newspaper endorsing those claims. Within the original windows, both judgments appear in 58/59 Afrikaner vs 1/15 PARRIS articles; favourable-only Need in 1/59 vs 13/15. Thus the descriptive contrast persists. Direction-specific voice is only tentative: among Afrikaner items with favourable Need, 63/71 and 57/71 respectively voice it mainly through US officials, while 52/70 and 46/70 unfavourable Need judgments feature the journalist as dominant voice. Voice patterns should be independently human-validated.
- RQ2: Only Attitude + Need was tentatively eligible: 11/74 Afrikaner articles for both coders, and 4/17 or 5/17 PARRIS articles. Other combinations were not eligible, so do not equate exclusion with absence.
- RQ3: The approved sample has national elite outlets and Minnesota newspapers only. No wire or partisan tier is represented. Descriptive H2 patterns vary by outlet; tiny outlet-by-case cells and ineligible H1/H3 make wider comparison impossible.

These diagnostic results point to a promising descriptive distinction in how the need for protection is contested, rather than demonstrating the directional hypotheses. The sample is unequal, the PARRIS local/national contrast is small, tests do not adjust for article clustering or multiple testing, and AI procedure agreement does not establish human reliability or accuracy. Substantive QA review and blinded human validation are required before paper-level claims. Coder 02 identified possible source-count discrepancies in 20 locked reliability records and two secondary-frame/evidence flags without changing the locked records; its own main-phase pre-lock QA reconciled 39 count fields across 24 unique item IDs in the main change log (the agent reported 25 records) as documented. 


---

# ARL v0.5: fresh independent AI coding and diagnostic analysis

**Aggregate-only research progress release. Not human intercoder reliability or a publication-ready adjudicated dataset.**

The investigator authorized two new isolated AI coding procedures on December 19, 2026. All 50 reliability and 41 main articles were independently coded per procedure. The 10 calibration articles were excluded from the diagnostic analysis. N=91 distinct articles per coder (74 Afrikaner, 17 PARRIS); ratings were not pooled. Reliability uses 50 predefined items only (41 Afrikaner, 9 PARRIS). Both sets were locked before judging agreement and the same coder contexts coded the main phase blind to those outcomes. No ratings from the earlier incomplete run were imported.

## Steps 3–4: Reliability and eligibility

Firm: 23 variables; tentative: 8; below threshold: 9; not estimable: 3. 299 reliability disagreement or asymmetric-missing rows are retained with both evidence records and blank adjudication fields. Structural validity does not establish accuracy; the private investigator archive retains the measurement audit and post-lock QA note.

| Variable | Level | Pairs | Exact agreement (%) | Alpha | Gate |
|---|---|---|---|---|---|
| problem_definition | nominal | 50 | 86.0 | 0.821 | firm |
| refugee_frame | nominal | 50 | 90.0 | 0.849 | firm |
| secondary_frame | nominal | 50 | 68.0 | 0.617 | below_threshold |
| primary_source_type | nominal | 50 | 82.0 | 0.787 | tentative |
| n_sources_total | ratio | 50 | 28.0 | 0.909 | firm |
| n_sources_official | ratio | 50 | 38.0 | 0.695 | tentative |
| n_sources_refugee | ratio | 50 | 88.0 | 0.974 | firm |
| n_sources_advocacy | ratio | 50 | 66.0 | 0.570 | below_threshold |
| attribution_mode | nominal | 50 | 92.0 | 0.846 | firm |
| individualisation | ordinal | 50 | 94.0 | 0.972 | firm |
| refugee_voice | ordinal | 50 | 96.0 | 0.972 | firm |
| historical_context | ordinal | 50 | 70.0 | 0.105 | below_threshold |
| official_claim_treatment | ordinal | 50 | 96.0 | 0.952 | firm |
| official_claim_contradicted | nominal | 50 | 94.0 | 0.856 | firm |
| population_label_primary | nominal | 50 | 98.0 | 0.947 | firm |
| official_terminology_adopted | nominal | 50 | 90.0 | 0.740 | tentative |
| status_conditionality | ordinal | 50 | 66.0 | 0.592 | below_threshold |
| racial_language | ordinal | 50 | 84.0 | 0.787 | tentative |
| carin_control_favourable | nominal | 50 | 54.0 | 0.059 | below_threshold |
| carin_control_favourable_voice | nominal | 18 | 66.7 | 0.589 | below_threshold |
| carin_control_unfavourable | nominal | 50 | 98.0 | 0.954 | firm |
| carin_control_unfavourable_voice | nominal | 15 | 100.0 | 1.000 | firm |
| carin_attitude_favourable | nominal | 50 | 98.0 | 0.922 | firm |
| carin_attitude_favourable_voice | nominal | 7 | 85.7 | 0.629 | below_threshold |
| carin_attitude_unfavourable | nominal | 50 | 96.0 | 0.731 | tentative |
| carin_attitude_unfavourable_voice | nominal | 3 | 100.0 | 1.000 | firm |
| carin_reciprocity_favourable | nominal | 50 | 100.0 | 1.000 | firm |
| carin_reciprocity_favourable_voice | nominal | 7 | 85.7 | 0.827 | firm |
| carin_reciprocity_unfavourable | nominal | 50 | 98.0 | 0.000 | below_threshold |
| carin_reciprocity_unfavourable_voice | nominal | 0 | — | — | not_estimable |
| carin_identity_favourable | nominal | 50 | 94.0 | 0.832 | firm |
| carin_identity_favourable_voice | nominal | 10 | 70.0 | 0.623 | below_threshold |
| carin_identity_unfavourable | nominal | 50 | 100.0 | — | not_estimable |
| carin_identity_unfavourable_voice | nominal | 0 | — | — | not_estimable |
| carin_need_favourable | nominal | 50 | 100.0 | 1.000 | firm |
| carin_need_favourable_voice | nominal | 46 | 87.0 | 0.705 | tentative |
| carin_need_unfavourable | nominal | 50 | 100.0 | 1.000 | firm |
| carin_need_unfavourable_voice | nominal | 39 | 87.2 | 0.748 | tentative |
| tone_refugee | ordinal | 50 | 94.0 | 0.935 | firm |
| tone_policy | ordinal | 50 | 80.0 | 0.684 | tentative |
| numeric_claims_present | nominal | 50 | 100.0 | 1.000 | firm |
| numeric_claims_sourced | nominal | 34 | 91.2 | 0.843 | firm |
| legal_process_detail | ordinal | 50 | 76.0 | 0.828 | firm |

## Step 5: Main coding

| Procedure | Phase | Expected | Valid coded | Blocked |
|---|---|---|---|---|
| 01 | training | 10 | 0 | 0 |
| 02 | training | 10 | 0 | 0 |
| 01 | reliability | 50 | 50 | 0 |
| 02 | reliability | 50 | 50 | 0 |
| 01 | main | 41 | 41 | 0 |
| 02 | main | 41 | 41 | 0 |

## Step 6: Gated hypothesis tests

H1 and H3 are not testable as specified because constituent variables failed the frozen gate. H5 favourable-judgment refugee voice composite is likewise excluded; direct voice and source count are separate eligible measures. H2 and both H4 components retain firm reliability. Tables report separate estimates and two-sided diagnostic p values, not independent-outlet evidence. The H3 majority test would have been one-sided if eligible.

### Procedure 01

| Subtest | Gate | Contrast | A | B | OR [95% CI] | p | Test |
|---|---|---|---|---|---|---|---|
| H1a control present | not_tested_unreliable | parris vs afrikaner | — | — | — [—, —] | — | not_run |
| H1b unfavourable among control-present | not_tested_unreliable | parris vs afrikaner | — | — | — [—, —] | — | not_run |
| H2 favourable identity | firm_AI_agreement | afrikaner vs parris | 16/71 (22.5%) | 2/10 (20.0%) | 1.162 [0.202, 12.305] | 1.0000 | Fisher exact (two-sided) |
| H4 favourable need | firm_AI_agreement | minnesota vs national | 6/7 (85.7%) | 9/10 (90.0%) | 0.683 [0.008, 60.965] | 1.0000 | Fisher exact (two-sided) |
| H4 favourable reciprocity | firm_AI_agreement | minnesota vs national | 3/7 (42.9%) | 3/10 (30.0%) | 1.692 [0.149, 20.057] | 0.6437 | Fisher exact (two-sided) |
| H5 refugee favourable voice | not_tested_unreliable | minnesota vs national | — | — | — [—, —] | — | not_run |

| H3 case | Direction | Gate | Reason |
|---|---|---|---|
| afrikaner | favourable | not_tested_unreliable | carin_control_favourable=below_threshold; carin_control_favourable_voice=below_threshold; carin_attitude_favourable_voice=below_threshold; carin_identity_favourable_voice=below_threshold |
| parris | unfavourable | not_tested_unreliable | carin_reciprocity_unfavourable=below_threshold; carin_reciprocity_unfavourable_voice=not_estimable; carin_identity_unfavourable=not_estimable; carin_identity_unfavourable_voice=not_estimable |

| H5 measure | Local n, median | National n, median | U | Rank-biserial | p | Gate |
|---|---|---|---|---|---|---|
| refugee_voice | 7, 3.0 | 10, 0.0 | 47.0 | 0.343 | 0.2172 | firm_AI_agreement |
| n_sources_refugee | 7, 2.0 | 10, 0.5 | 43.0 | 0.229 | 0.4381 | firm_AI_agreement |

Source-count estimates are provisional: the reliability source-count flags remain unresolved, whereas Coder 02 reconciled its own main-count transcription before locking (39 fields across 24 unique item IDs in the change log; the agent reported 25 records). No reliability ratings were changed.

#### RQ1 — Need direction and voice

| Case | Classification | Count | Known | Total | Gate |
|---|---|---|---|---|---|
| afrikaner | favourable_only | 2 | 74 | 74 | firm_AI_agreement |
| afrikaner | unfavourable_only | 1 | 74 | 74 | firm_AI_agreement |
| afrikaner | both | 69 | 74 | 74 | firm_AI_agreement |
| afrikaner | neither | 2 | 74 | 74 | firm_AI_agreement |
| afrikaner | unknown | 0 | 74 | 74 | firm_AI_agreement |
| parris | favourable_only | 14 | 17 | 17 | firm_AI_agreement |
| parris | unfavourable_only | 0 | 17 | 17 | firm_AI_agreement |
| parris | both | 1 | 17 | 17 | firm_AI_agreement |
| parris | neither | 2 | 17 | 17 | firm_AI_agreement |
| parris | unknown | 0 | 17 | 17 | firm_AI_agreement |

| Case | Direction | Voice | Count | Observed | Applicable | Gate |
|---|---|---|---|---|---|---|
| afrikaner | favourable | official | 63 | 71 | 71 | tentative_only |
| afrikaner | favourable | refugee | 7 | 71 | 71 | tentative_only |
| afrikaner | favourable | journalist | 1 | 71 | 71 | tentative_only |
| afrikaner | unfavourable | journalist | 52 | 70 | 70 | tentative_only |
| afrikaner | unfavourable | foreign_official | 9 | 70 | 70 | tentative_only |
| afrikaner | unfavourable | multiple | 5 | 70 | 70 | tentative_only |
| afrikaner | unfavourable | other_source | 4 | 70 | 70 | tentative_only |
| parris | favourable | advocate_legal | 6 | 15 | 15 | tentative_only |
| parris | favourable | refugee | 3 | 15 | 15 | tentative_only |
| parris | favourable | journalist | 3 | 15 | 15 | tentative_only |
| parris | favourable | judge_court | 3 | 15 | 15 | tentative_only |
| parris | unfavourable | official | 1 | 1 | 1 | tentative_only |

Need-direction results are firm AI agreement; voice results are tentative only.

#### RQ2 — Criterion co-occurrence

| Case | Criterion pair | Both present | Known | Gate |
|---|---|---|---|---|
| afrikaner | attitude + need | 11 | 74 | tentative_only |
| parris | attitude + need | 4 | 17 | tentative_only |

No other criterion pair passed the frozen gate; this is a measurement limitation, not evidence that other pairs do not co-occur.

#### RQ3 — National outlet strata

Fine-grained outlet-by-case counts are retained in the private investigator archive, not released here, because some cells represent single articles.

The approved non-training corpus does not include wire or partisan outlets, so that cross-tier comparison is unavailable. H1 and H3 are not inferentially eligible; the eligible H2 outlet table is descriptive only.

### Procedure 02

| Subtest | Gate | Contrast | A | B | OR [95% CI] | p | Test |
|---|---|---|---|---|---|---|---|
| H1a control present | not_tested_unreliable | parris vs afrikaner | — | — | — [—, —] | — | not_run |
| H1b unfavourable among control-present | not_tested_unreliable | parris vs afrikaner | — | — | — [—, —] | — | not_run |
| H2 favourable identity | firm_AI_agreement | afrikaner vs parris | 15/71 (21.1%) | 2/10 (20.0%) | 1.071 [0.185, 11.389] | 1.0000 | Fisher exact (two-sided) |
| H4 favourable need | firm_AI_agreement | minnesota vs national | 6/7 (85.7%) | 9/10 (90.0%) | 0.683 [0.008, 60.965] | 1.0000 | Fisher exact (two-sided) |
| H4 favourable reciprocity | firm_AI_agreement | minnesota vs national | 4/7 (57.1%) | 3/10 (30.0%) | 2.897 [0.284, 36.052] | 0.3500 | Fisher exact (two-sided) |
| H5 refugee favourable voice | not_tested_unreliable | minnesota vs national | — | — | — [—, —] | — | not_run |

| H3 case | Direction | Gate | Reason |
|---|---|---|---|
| afrikaner | favourable | not_tested_unreliable | carin_control_favourable=below_threshold; carin_control_favourable_voice=below_threshold; carin_attitude_favourable_voice=below_threshold; carin_identity_favourable_voice=below_threshold |
| parris | unfavourable | not_tested_unreliable | carin_reciprocity_unfavourable=below_threshold; carin_reciprocity_unfavourable_voice=not_estimable; carin_identity_unfavourable=not_estimable; carin_identity_unfavourable_voice=not_estimable |

| H5 measure | Local n, median | National n, median | U | Rank-biserial | p | Gate |
|---|---|---|---|---|---|---|
| refugee_voice | 7, 3.0 | 10, 0.5 | 45.5 | 0.300 | 0.2948 | firm_AI_agreement |
| n_sources_refugee | 7, 1.0 | 10, 0.5 | 40.5 | 0.157 | 0.6044 | firm_AI_agreement |

Source-count estimates are provisional: the reliability source-count flags remain unresolved, whereas Coder 02 reconciled its own main-count transcription before locking (39 fields across 24 unique item IDs in the change log; the agent reported 25 records). No reliability ratings were changed.

#### RQ1 — Need direction and voice

| Case | Classification | Count | Known | Total | Gate |
|---|---|---|---|---|---|
| afrikaner | favourable_only | 2 | 74 | 74 | firm_AI_agreement |
| afrikaner | unfavourable_only | 1 | 74 | 74 | firm_AI_agreement |
| afrikaner | both | 69 | 74 | 74 | firm_AI_agreement |
| afrikaner | neither | 2 | 74 | 74 | firm_AI_agreement |
| afrikaner | unknown | 0 | 74 | 74 | firm_AI_agreement |
| parris | favourable_only | 14 | 17 | 17 | firm_AI_agreement |
| parris | unfavourable_only | 0 | 17 | 17 | firm_AI_agreement |
| parris | both | 1 | 17 | 17 | firm_AI_agreement |
| parris | neither | 2 | 17 | 17 | firm_AI_agreement |
| parris | unknown | 0 | 17 | 17 | firm_AI_agreement |

| Case | Direction | Voice | Count | Observed | Applicable | Gate |
|---|---|---|---|---|---|---|
| afrikaner | favourable | official | 57 | 71 | 71 | tentative_only |
| afrikaner | favourable | refugee | 8 | 71 | 71 | tentative_only |
| afrikaner | favourable | multiple | 5 | 71 | 71 | tentative_only |
| afrikaner | favourable | other_source | 1 | 71 | 71 | tentative_only |
| afrikaner | unfavourable | journalist | 46 | 70 | 70 | tentative_only |
| afrikaner | unfavourable | multiple | 16 | 70 | 70 | tentative_only |
| afrikaner | unfavourable | foreign_official | 7 | 70 | 70 | tentative_only |
| afrikaner | unfavourable | other_source | 1 | 70 | 70 | tentative_only |
| parris | favourable | multiple | 5 | 15 | 15 | tentative_only |
| parris | favourable | advocate_legal | 4 | 15 | 15 | tentative_only |
| parris | favourable | judge_court | 3 | 15 | 15 | tentative_only |
| parris | favourable | refugee | 2 | 15 | 15 | tentative_only |
| parris | favourable | journalist | 1 | 15 | 15 | tentative_only |
| parris | unfavourable | official | 1 | 1 | 1 | tentative_only |

Need-direction results are firm AI agreement; voice results are tentative only.

#### RQ2 — Criterion co-occurrence

| Case | Criterion pair | Both present | Known | Gate |
|---|---|---|---|---|
| afrikaner | attitude + need | 11 | 74 | tentative_only |
| parris | attitude + need | 5 | 17 | tentative_only |

No other criterion pair passed the frozen gate; this is a measurement limitation, not evidence that other pairs do not co-occur.

#### RQ3 — National outlet strata

Fine-grained outlet-by-case counts are retained in the private investigator archive, not released here, because some cells represent single articles.

The approved non-training corpus does not include wire or partisan outlets, so that cross-tier comparison is unavailable. H1 and H3 are not inferentially eligible; the eligible H2 outlet table is descriptive only.

## Sensitivities and limitations

The machine-readable tables include matched national outlets, all national outlets, within-window sensitivity (17 non-training exceptions; N=74), and Minnesota PARRIS vs national comparisons with/without Sahan Journal (absent in this sample). The ten training articles were not recoded. Report effect sizes and intervals with diagnostic p values; tests are not adjusted for clustering by outlet or multiplicity. Small PARRIS and conditional voice denominators limit power and alpha precision. Unequal case sizes and the selection/registration exceptions constrain claims to these two episodes. The two AI procedures share a model family; no independent human coding or adjudication has occurred. Dictionary validation must await human reference ratings. The late post-lock concern identified 20 reliability records with possible source-count discrepancies and two additional secondary-frame/evidence flags; locked reliability ratings have not been revised. Final pre-lock main QA by Coder 02 reconciled 39 numeric count fields across 24 unique logged main item IDs (the agent reported 25 records), including a few logged category clarifications, without comparison results or other coder access. Structural validation is not substantive validation.
