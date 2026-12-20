# Matched-window initial discovery checkpoint — 19 December 2026

This is metadata discovery, not a new corpus, full-text archive, or completed screening. The approved dated amendment fixes post-anchor windows at 7 Feb 2025–6 Feb 2026 and 9 Jan 2026–8 Jan 2027.

## Retrieval observations
- 135 domain-restricted web search routes; 15 domain variants (MSNBC and MS NOW are the same outlet).
- 417 returned title-and-URL records; 275 distinct exact URLs before canonicalization. Results include repeated URLs, off-topic stories, items outside the requested dates, related-policy material, and already registered records. These are not 275 eligible articles.
- Web search result caps, query syntax/date-limit behavior, and unreported database totals mean the search is not exhaustive. The log records actual extracted result counts, not estimated total index hits. Licensed full-text recovery and database/outlet-site census remain necessary.
- Initial searches target extended dates only (Afrikaner 1 Jan–6 Feb 2026; PARRIS 1 Nov–19 Dec 2026), separate contextual terms, and the uncovered Afrikaner run-up period (8–31 Jan 2025). The earlier window is carried forward from the existing register and still needs full-text recovery; its search is not yet fully rerun.
- Priority review list: 19 records including two existing Afrikaner extension audit entries and 17 PARRIS-related leads. Some of the latter fall outside the specified extension or may be reprints or context only. Of 18 pages opened, 11 were reached with extracts and seven could not be reached directly; one additional historical NYT record was carried forward from the older extension audit. Zero articles have been newly approved or collected in complete local copy.

| Query family | Runs | Returned records |
|---|---:|---:|
| original_afrikaner | 15 | 34 |
| original_parris_specific | 15 | 29 |
| original_parris_broad | 15 | 32 |
| related_policy_context | 30 | 50 |
| pre_anchor_context_uncovered | 15 | 35 |
| web_syntax_simplification | 30 | 156 |
| related_policy_december_event | 15 | 81 |

## Notable review leads
- Existing Reuters ARL-U0290 (7 January 2026): directly relevant Afrikaner admission-program development; publisher page reached, complete authorized text still needed. Existing NYT ARL-U0112 (19 January 2026) is another old extension-register entry in the matched window.
- December 18–19, 2026 Somali refugee-status decision: AP original, Reuters, Fox News, Washington Post coverage and MPR AP/local credited version. These are separate related-policy context leads unless substantive PARRIS relevance is established by full-text review. The Washington Post AP-attributed copy cannot be counted as an original independent judgment.
- National refugee detention and status litigation (Reuters November 20, AP December 4–5 region/date to confirm), and Minnesota Metro Surge Truth Council reports warrant contextual screening. MPR/Sahan partner duplicate needs reconciliation. Not evidence of inclusion.

## Public-release notes
- This public directory contains bibliographic metadata and query provenance only; no copyrighted article bodies, snippets, private coding evidence, or individual coder ratings.
- The original discovery run returned 275 distinct exact URLs. For public release, remove tracking parameters (without removing substantive URL parameters) from the discovery and priority registers, and replace PDF results that were parsed as excerpts rather than genuine article titles with a generic PDF marker. This preserves all hit rows and search counts. The public discovery register has 271 distinct URLs after this limited normalization; 20 PDF hit rows are explicitly marked non-article. The private saved checkpoint retains the original search metadata.
- The 95-item historical recovery register and report are included as the baseline for this expansion. The matched-window protocol is [the dated amendment](../../../docs/amendments/2026-12-19_matched_observation_windows.md). The original October decision and v0.5 pilot remain unchanged.

## Files
- discovery_log CSV: exact queries, domains, case/date family, cap, number of extracted results, and limitations.
- discovery_hits CSV: every extracted title/URL search result with its query provenance and date signal (not verified publication date).
- priority_screening CSV: focused follow-up register with source access, date evidence, duplicate flags, and pending eligibility.

## Next steps
1. Continue complete authorized full-text recovery of the existing 95-item register, plus the new matched-window leads.
2. Run the licensed database and outlet-native full-text search; repeat identical criteria for the full matched dates and the separate 30-day context windows. Retain out-of-window and duplicate flags for flow disclosure.
3. Close collection only after 8 Jan 2027, with a 9 Jan run and a 15 Jan indexing-lag check. Freeze and screen before coding.
4. Preserve all prior pilot results. No hypothesis tests were rerun.
