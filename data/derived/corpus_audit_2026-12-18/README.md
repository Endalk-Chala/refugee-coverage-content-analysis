# Corpus consolidation checkpoint — 18 December 2026

Source: main commit `d42eca7b955d65f93be24623c8ecd81e8aedb022`. Original registers are unchanged. This directory is metadata only; it contains no article bodies, coder outputs, or coder identities.

## Stages 1–5

1. **Merge.** 1,441 source records: 780 ProQuest-labelled (including explicitly identified NewsBank records), 440 Media Cloud screened-register records, 76 historical retrieval-log records, and 145 discovery hits. Raw Media Cloud exports were *not* counted a second time. The original row identifier, original status, source, and publication metadata are retained in `01_source_membership.csv`. The original publication/edition details remain in the source CSVs.
2. **Deduplicate.** 958 provisional story groups; 483 linked rows (315 explicit same-register story-ID links, 110 exact canonical-URL links, 58 exact normalized outlet/headline links with dates within 3 days). The linkage log records the rules; 8 same-outlet, same-date title-similarity pairs require review and are not merged. This is deterministic conservative linkage, not a guarantee of unique articles; syndication, changed headlines and near duplicates need text-level checks. Cross-case duplicates retain both case records, and explicit reciprocal reassignments are honored when corroborated by a target-case core label.
3. **Date audit.** Strict windows: Afrikaner 1 Feb–31 Dec 2025; PARRIS 1 Dec 2025–31 Oct 2026. The December 13 investigator-approved packet is a separate preserved scope (79 Afrikaner, 22 PARRIS); 18 of those items fall outside earlier windows (16 Afrikaner, 2 PARRIS). Report both the full approved and strict-window sensitivity scopes; do not silently change the historical approval. The packet is all linked to 101 separate story groups.
4. **Screening.** The 295-item approved/context/opinion packet inventory was reconciled by exact source item ID (101 core, 194 context/opinion). 162 groups have a remaining review/verification action. Of these, 15 can be held outside the earlier windows, 4 retain documented approved inclusion despite a conflict, 13 retain a provisional non-review classification but require conflict verification, 67 require full text and a manual relevance/genre decision, and 63 unmatched discovery hits first require verified case/date/text. Do not code headline-only records or count all candidates as eligible.
5. **Separate corpora.** The derived registers split core candidates from context and opinion. They are not a finalized expanded sample. Opinion and contextual material is reserved for a separate study unless an approved analysis plan explicitly extends substantive coding.

| Role | Afrikaner | PARRIS | Total |
|---|---:|---:|---:|
| In-window core candidates | 116 | 62 | 178 |
| Core extension candidates | 26 | 3 | 29 |
| In-window opinion | 34 | 48 | 82 |
| Opinion extension | 21 | 7 | 28 |
| In-window context | 24 | 146 | 170 |
| Context extension | 8 | 18 | 26 |
| Unresolved review | 50 | 32 | 82 |
| Excluded (known case) | 136 | 162 | 298 |
| Unmatched discovery (no verified case) | — | — | 63 |
| Excluded (unverified case) | — | — | 2 |

In the 178 strict-window core-candidate groups, only 83 correspond to the verified approved packet; 68 have a historical retrieval-log indication (the corresponding local text was not located in the supplied archives), and 27 are not matched to locally available text. The 29 extension candidates include 18 verified approved packet stories and 11 without located text. A file-name match is not proof of complete or usable text. The approved packet source hashes were verified separately using the December 13 preparation script and pinned codebook.

## Stage 6: coding boundary

The investigator-approved 101-item packet has 10 training, 50 reliability, and 41 main assignments. In accordance with the dated protocol, pilot training is reviewed before the instrument is frozen and production coding begins. Human and automated coding must remain separately attributable in the investigator's provenance record, while coder-facing packets and output labels remain blinded. Report the type of each coder accurately after unblinding. Training codes do not constitute production results, and no hypothesis is considered tested by this audit.

## Regenerate

```sh
python scripts/consolidate_corpus.py --root . \
  --out data/derived/corpus_audit_2026-12-18 \
  --decisions data/derived/corpus_audit_2026-12-18/packet_decisions.csv
python scripts/audit_screening.py --root . \
  --audit data/derived/corpus_audit_2026-12-18 \
  --private /path/to/extracted/private/archives
```

The second command checks the locally extracted files supplied by the investigator; output depends on which archives are present. `packet_decisions.csv` is a metadata-only overlay of the December 13 packet manifests; it does not include source texts. `03_audit_summary.json` and `04_screening_summary.json` hold the machine-readable counts.

Limitations: source-register publication dates/genres are not independently authenticated; exact links can miss reprints and near-duplicates or conflate a repeated same-title article; wire reprints require verification; all manual-review rows and role/date conflicts should be adjudicated before expanding the frozen packet. The source registers include different query windows and outlet mixes. The audit alone supports no claim about asymmetric legitimation.
