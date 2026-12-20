# ARL: matched observation-window amendment
**Investigator:** Endalkachew H. Chala  
**Date:** 19 December 2026  
**Status:** Approved in the research conversation as a post-pilot expansion design, before extended-window discovery and analysis. Not an original preregistration. The pre-existing frozen v0.5 analysis is retained unchanged.

## Substantive rationale

The cases are temporally evolving rather than single, isolated media events. The original collection period captured the announcements and portions of their implementation. Operation PARRIS continued through administrative measures, detention, court proceedings, refugee-status reviews and related controversies. The December 18, 2026 State Department determination concerning Somali refugees without lawful permanent residence illustrates the continuing policy environment. The White House described the action as facilitating removal proceedings for more than 4,440 Somali nationals who currently held refugee status. It is a prospective removal measure, not evidence that these individuals have already been deported. This nationwide measure is related context; it must not automatically be equated with Minnesota's Operation PARRIS.

The principal purpose of the expansion is to improve completeness and temporal comparability, capture later stages of the two policies, and enable a more representative assessment of how news coverage constructs and contests refugee legitimacy over time. It is not to rescue any hypothesis by enlarging the sample until a statistically significant result is obtained. The timing of this amendment (after the pilot) must be disclosed.

Sources:
- White House fact sheet, 18 December 2026: https://www.whitehouse.gov/fact-sheets/2026/12/fact-sheet-trump-administration-terminates-refugee-status-for-somali-nationals/
- Reuters report, 18–19 December 2026: https://www.reuters.com/legal/government/rubio-lays-groundwork-to-deport-somali-refugees-us-2026-12-19/
- Repository's original decision, 31 October 2026: https://github.com/Endalk-Chala/refugee-coverage-content-analysis/blob/main/docs/search_protocol.md (anchor definitions and fixed original windows).
- Prior retrieval documentation: https://github.com/Endalk-Chala/refugee-coverage-content-analysis/blob/main/docs/retrieval.md

## Fixed, event-relative observation periods

Publication dates below are inclusive, using original publisher's stated publication date where available; capture the original date and any later updates as distinct metadata. Each matched main period is exactly 365 days. The endpoints will not change after screening or analysis.

| Case | Anchor | Original frozen pilot window | New core matched window | New core dates after original window |
|---|---|---|---|---|
| Afrikaner admissions | 7 February 2025 executive order | 1 February–31 December 2025 | **7 February 2025–6 February 2026** | 1 January–6 February 2026 |
| Operation PARRIS | 9 January 2026 formal announcement | 1 December 2025–31 October 2026 | **9 January 2026–8 January 2027** | 1 November 2026–8 January 2027 |

The PARRIS matched window remains open at the date of this amendment. Retrieve available articles through 19 December 2026 now, repeat the same search after the 8 January 2027 endpoint (starting 9 January, with a second indexing-lag check on 15 January), and document the final retrieval census. The Afrikaner extension can be searched immediately. The prior windows included unequal numbers of pre-anchor days; the matched core comparison begins at the formally defined anchor for each case. Do not silently discard previous observations: keep the original-window analysis as a separately labeled sensitivity and historical record.

### Separately bounded contextual collection

To represent policy run-up on equivalent terms, use the 30 calendar days immediately before each anchor, separately from the 365-day post-anchor core:

- Afrikaner: 8 January–6 February 2025.
- PARRIS: 10 December 2025–8 January 2026.

Retain previously collected items outside these 30-day periods in the historical register. The run-up period is a newly specified design choice for context, not part of the principal matched post-anchor analysis.

Within each core or run-up window, articles that focus on related refugee or immigration enforcement, but do not substantively cover the defined case, may be registered in a separate **related-policy context** stratum. Opinion, letters, pure transcripts, aggregations, and reprints are tagged separately as called for by the established genre and originality rules. They do not enter the primary news-reporting denominator unless the investigator prospectively approves an explicit alternative analysis. A December 18 determination concerning Somali refugees is a context candidate; it enters the PARRIS core only if full-text examination demonstrates substantive coverage of Operation PARRIS or the re-examination of the case population, rather than merely shared ethnicity, national refugee status, or Minnesota geography.

## Source universe and retrieval

The established outlet tiers govern the primary sample: NYT, Washington Post, CNN; AP and Reuters; Fox News and MSNBC/MS NOW; MPR News, Star Tribune, Sahan Journal, MinnPost; retain the previously investigator-approved Pioneer Press. NPR and WSJ were found in historical retrieval but their status in the primary outlet specification is unresolved; search them to recover already registered material and report them separately until an investigator decision on scope/tier is documented, prior to coding. The same source universe and rules apply to both cases.

Rerun the original three search strings from the original protocol, adapting only their syntax to each platform. Apply the new fixed dates to each search, including the missing extension periods and previously registered candidates. Record each source, exact query, date limits, search date, reported count or count unavailable, pagination/truncation, all observed results, duplicates, and reasons for exclusions. Search licensed full-text databases and outlet sites; use domain-restricted web search as a complementary discovery route, not a complete census. Database coverage, paywalls, and indexing lag are documented, not improvised around. Separately run equivalent, case-specific related-policy search terms (e.g., refugee-status termination/removal, re-examination, litigation) for every outlet; use only as a contextual discovery stream and apply identical core-inclusion rule. Do not add criteria on the basis of pilot statistical results.

Original query strings (from repository protocol):

Afrikaner:
```
(Afrikaner OR "South African" OR "white South African")
AND (refugee OR resettle* OR asylum OR "humanitarian relief" OR admission)
AND NOT (sport* OR cricket OR rugby OR wine)
```

PARRIS specific:
```
("Operation PARRIS" OR PARRIS OR "reverification" OR "re-verification"
 OR "revetting" OR "re-vetting")
AND (refugee OR Minnesota OR USCIS OR "Homeland Security")
```

PARRIS broader:
```
(refugee OR refugees) AND (Minnesota OR Minneapolis OR "St. Paul" OR "Twin Cities")
AND (fraud OR investigat* OR arrest* OR detain* OR deport* OR "status review")
```

Related-policy context discovery (separate query families, amend syntax only):
- Afrikaner: (Afrikaner OR "white South African") AND (refugee OR resettlement OR "refugee status") AND (admission OR review OR termination OR removal OR litigation OR policy).
- PARRIS: (refugee OR refugees) AND (Minnesota OR Somali OR PARRIS) AND ("refugee status" OR "green card" OR re-screening OR re-examination OR termination OR detention OR removal OR litigation).

## Recovery and screening (no automatic inclusion)

1. Preserve the existing 95-row recovery queue, 87 candidate rows with a reachable publisher/attributed alternate page, and eight unresolved records; these are access observations, not 95 confirmed eligible articles. Work on their full texts in parallel with discovery for the new dates. The original audit's candidate counts are historical and are not the new sample denominator.
2. Merge new metadata by normalized canonical URL, publisher story ID, byline/title/date and text similarity only after reviewing the original and updated editions; retain discovery provenance and all source rows. Never treat syndicated copies as independent editorial observations. Resolve pre-existing case/role and date conflicts.
3. Independently obtain complete authorized article text (publisher access or licensed export), verify original date, source, language, genre and substantive case relevance, and record every exclusion, missing text or duplicate. Archive privately under stable IDs, retaining source URL, capture date and hash. No coding of headline-only/snippet-only records or republications as separate originals.
4. Label each registered item as matched main, matched pre-anchor context, related-policy context, previously approved historical-only/sensitivity record, excluded, or pending. Mark cross-case overlaps and adjudicate rather than silently double-counting. Preserve v0.5 ratings and provenance.
5. Freeze the final corpus after the 8 January cutoff and indexing-lag check, with flow counts by case, date, outlet, genre and reason. Set the version and date of freeze. Document any acquisition shortfalls. No forced outlet parity or target N.

## Analysis implications

- No revised hypothesis test until the expanded corpus is locked and the eligibility and inter-coder reliability plan is sealed prospectively. The pilot findings and constraints, including poor agreement on key measures, remain visible; adding articles cannot fix measurement unreliability.
- Use independent human coding, randomized item order, blinded ratings, a prospectively selected stratified reliability subsample, and a documented adjudication plan. If revisions to the codebook are necessary, version them separately and do not combine incompatible ratings.
- Preserve H1–H5 as originally formulated; describe their renewed tests as post-pilot follow-up, not a purely first-look confirmation. Any new temporal hypothesis is exploratory unless prospectively specified and evaluated on genuinely held-out data. Report estimates and uncertainty regardless of direction or significance.
- In the matched core, describe monthly coverage in anchor-relative bins (twelve calendar-month intervals beginning at the anchor). Examine framing conditional on case, phase and outlet tier if sparse cells and reliability permit; do not infer policy effects from coverage alone.
- Report original-window results as a sensitivity/historical comparison and matched post-anchor results as the revised core. Contextual coverage (including the 30-day run-up and separately tagged related enforcement stories) is supplementary; it is never pooled into the core without a separately documented change.

