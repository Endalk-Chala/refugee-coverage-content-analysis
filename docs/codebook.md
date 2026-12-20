# Codebook

## Asymmetrical Refugee Legitimation

Version 0.5, 18 December 2026. Generated from `vars.py`; edit there, not here.

The unit of analysis is the news item. One row per in-sample item in the `coding` sheet, one row per retrieved item in `register`. In-sample items are news items with `sample_role` core, from the seven outlets searched in library databases (New York Times, Washington Post, Wall Street Journal, CNN, Star Tribune, St. Paul Pioneer Press, MinnPost). Opinion pieces and context items are registered and counted, not coded.

A code you cannot apply from the text alone is a code that needs rewriting. Where you had to decide rather than read off, set `flag_adjudication` to yes and say why in `coder_notes`: those flags are where the instrument gets improved between the pilot and the full run.

---

## Register fields

Descriptive, not judgements. These establish what the item is and where it came from.

| field | meaning |
|---|---|
| `item_id` | ARL-0001 style. Assign once and never reuse. |
| `case` | afrikaner | parris. The paired contrast. |
| `outlet` | Exact masthead. |
| `outlet_category` | national_elite | wire | partisan | minnesota. From v0.3 only national_elite and minnesota items are coded; wire and partisan outlets are counted for attention and not coded. |
| `genre` | news | analysis | opinion | editorial | letter. Coded as distinct categories, not pooled. |
| `pub_date` | ISO date of first publication. |
| `headline` | As published. Record the web headline if it differs from print, and say which in notes. |
| `byline` | As published; 'staff' or 'wire' where there is none. |
| `url` | Live URL. |
| `archive_url` | Wayback or perma.cc capture. Do this at retrieval, not later. |
| `retrieval_date` | ISO date you captured it. |
| `word_count` | Body text only, excluding captions and furniture. |
| `wire_origin` | ap | reuters | none. Set for wire copy and for republications of it. |
| `republication_of` | item_id of the wire original, where this item is a reprint. |
| `in_sample` | yes | no. A no needs an exclusion_reason. |
| `exclusion_reason` | off_topic | duplicate | wire_reprint | paywalled_unobtainable | not_original_reporting | outside_window | passing_mention | format | context_set | opinion_set | attention_only_outlet |
| `cda_subsample` | yes | no. The 20 to 30 texts for discourse analysis. |
| `cda_rationale` | Why this text was selected: typical case, extreme case, hinge moment, deviant case. |
| `sample_role` | core | context_minnesota_enforcement | context_other_refugee_policy | context_us_south_africa | context_broader_politics | opinion | excluded. Added in v0.3. Only core items are in_sample and coded. Context items are counted and reported, not coded. Core means: for the Afrikaner case, a news item about the admission of white South Africans as refugees; for the PARRIS case, a news item about the re-examination of already-admitted refugees or immigrants, in Minnesota or nationally. |

Two further fields: `coding_order`, a random number used to shuffle the corpus before coding, and `notes`.

---

## Coded variables

36 core (16 general and 20 on the deservingness criteria) and 7 extended. Core variables are required by the research questions. If time is short, drop the extended set before shrinking the corpus.

## Core variables

### `problem_definition`

**What does the item present as the problem to be understood or solved?**

Level of measurement: nominal.

Read the entire item. Select the single problem that dominates the headline, narrative development, explanatory evidence and overall interpretation together. The lead is evidence, not a controlling rule. Where two problems compete, choose the one most substantively developed and central to the story; flag genuinely ambiguous ties and explain the competing readings in coder_notes. Distinguish the problem to be understood or solved from how the refugee population is characterised.

| code | meaning |
|---|---|
| `humanitarian_protection` | People need protection and the question is whether they get it. |
| `racial_persecution_abroad` | A group is being persecuted in its home country on racial or ethnic grounds. |
| `immigration_fraud` | Claims or documents may be false and the system was deceived. |
| `national_security` | Admission creates a security or terrorism risk. |
| `administrative_integrity` | Vetting or record-keeping failed and must be corrected. |
| `legal_process` | The dispute is about law, procedure, jurisdiction or rights. |
| `political_conflict` | The story is a fight between political actors. |
| `economic_burden` | Cost to taxpayers, services or labour markets. |
| `community_harm` | Effects on the receiving community, including fear and disruption. |
| `racial_politics` | Race in domestic or foreign politics, including whether a claim of racial persecution is true. Added in v0.4. |
| `programme_administration` | How admission or resettlement is run: numbers, funding, logistics. Added in v0.4. |
| `other` | None of the above; describe in coder_notes. |

### `refugee_frame`

**How is the refugee population itself characterised?**

Level of measurement: nominal.

Code the dominant characterisation across the whole item. Use mixed only when two frames are given comparable weight, not when one is briefly acknowledged.

| code | meaning |
|---|---|
| `victim_deserving` | Persecuted, endangered, owed protection. |
| `threat_security` | A danger to safety or order. |
| `fraud_suspect` | Possibly dishonest; status possibly obtained improperly. |
| `economic_burden` | A cost. |
| `contributor_neighbour` | Working, contributing, embedded in local life. |
| `bureaucratic_case` | A file, a number, a caseload; no human characterisation. |
| `political_symbol` | Invoked to make a point about somebody else's politics. |
| `contested_claimant` | A group whose claim to protection is presented as disputed, or as favoured over other groups. Added in v0.4. |
| `mixed` | Two frames carried with comparable weight. |
| `absent` | The population is not characterised at all. |

### `primary_source_type`

**Who is the first substantive source, by position in the text?**

Level of measurement: nominal.

First source quoted or paraphrased below the lead. Not the reporter, not a document cited only as background.

| code | meaning |
|---|---|
| `federal_official` | Named or unnamed federal agency or administration figure. |
| `state_local_official` | State or municipal official, including state attorneys general. |
| `law_enforcement` | Police, sheriff, federal agents speaking as enforcers. |
| `refugee_or_family` | A member of the affected population or their family. |
| `advocacy_ngo` | Resettlement agency, civil rights or refugee rights organisation. |
| `legal_counsel` | Lawyers for either side. |
| `academic_expert` | Researcher or analyst. |
| `community_leader` | Faith, ethnic association or business leader in the affected community. |
| `anonymous_official` | An official, or a person described only as familiar with the matter, who is not named. |
| `judge_court` | A judge, or a court ruling or order. Added in v0.4. |
| `legislator` | A member of Congress or of a state or local legislature. Added in v0.4. |
| `foreign_official` | An official of another government. Added in v0.4. |
| `other_source` | Any other source, including former officials. Added in v0.4. |
| `documents` | Court filings, agency records, data releases. |
| `none` | No sourcing beyond the reporter. |

### `n_sources_total`

**How many distinct sources are quoted or paraphrased?**

Level of measurement: ratio.

Count distinct people and institutions, not mentions. Documents count as one source each.

Integer count. Leave blank rather than entering zero where the question does not apply to the item.

### `n_sources_official`

**Of those, how many are government sources?**

Level of measurement: ratio.

United States executive-branch and law-enforcement sources, federal, state and local. Judges, legislators and foreign officials are not counted here (v0.4): the hypotheses concern the officials who make and carry out the policy.

Integer count. Leave blank rather than entering zero where the question does not apply to the item.

### `n_sources_refugee`

**Of those, how many are members of the affected population or their families?**

Level of measurement: ratio.

Community leaders count only if they are themselves from the population. An elected official who was once a refugee is a legislator, not a refugee source.

Integer count. Leave blank rather than entering zero where the question does not apply to the item.

### `attribution_mode`

**How is the central factual claim attributed?**

Level of measurement: nominal.

The claim the story turns on, not every claim in it.

| code | meaning |
|---|---|
| `named_on_record` | A named person or institution. |
| `anonymous_official` | An unnamed official. |
| `document_based` | A filing, record or dataset. |
| `unattributed_assertion` | Stated by the outlet with no attribution. |

### `individualisation`

**How far is any member of the population presented as a particular person?**

Level of measurement: ordinal.

Code the highest level reached anywhere in the item. From v0.4 a person counts as identified when the item presents them as one particular individual, by name, by initials or by a specific description; a name withheld for safety does not lower the code.

| code | meaning |
|---|---|
| `0` | None. The population appears only in aggregate. |
| `1` | Identified as an individual, with no further detail. |
| `2` | Identified with biography: occupation, history, circumstances. |
| `3` | Family narrative: relationships, home, children, daily life. |

### `refugee_voice`

**Does a member of the population speak?**

Level of measurement: ordinal.

An advocate speaking on their behalf is not their voice; code that under sources.

| code | meaning |
|---|---|
| `0` | Absent. |
| `1` | Paraphrased only. |
| `2` | Directly quoted, one or two sentences. |
| `3` | Extended testimony shaping the item's structure. |

### `historical_context`

**Is the situation placed in a history that explains it?**

Level of measurement: ordinal.

History of the persecution, the conflict, the admission programme or the policy. A date alone is not context.

| code | meaning |
|---|---|
| `0` | Absent. |
| `1` | Passing mention, a clause or a sentence. |
| `2` | Substantive: a paragraph or more that changes how the situation reads. |

### `official_claim_treatment`

**How does the item handle the central claim made by officials?**

Level of measurement: ordinal.

Leave blank where the item contains no official claim. This variable is the heart of the credibility argument, so code it last, after reading the whole item twice.

| code | meaning |
|---|---|
| `0` | Repeated without attribution or challenge. |
| `1` | Attributed but not tested. |
| `2` | Counter-sourced: someone else is given space to dispute it. |
| `3` | Checked against evidence by the outlet itself, or contradicted in the outlet's own voice. |

### `population_label_primary`

**What noun does the item mainly use for the population?**

Level of measurement: nominal.

Count uses in headline, lead and subheads first; the body breaks ties.

| code | meaning |
|---|---|
| `refugee` |  |
| `asylum_seeker` |  |
| `migrant` |  |
| `immigrant` |  |
| `alien` |  |
| `beneficiary` |  |
| `suspect_or_fraudster` |  |
| `national_or_ethnic_label` | Afrikaner, Somali, Hmong, South African and so on. |
| `other` |  |

### `official_terminology_adopted`

**Does the item use the government's own terms as its own?**

Level of measurement: nominal.

Unquoted, unattributed use of 'Operation PARRIS', 'reverification', 'integrity', 'persecuted minority' and the like in the outlet's own voice.

| code | meaning |
|---|---|
| `yes` | Used in the outlet's voice. |
| `quoted` | Used but marked as the government's term. |
| `no` | Not used, or replaced with the outlet's own wording. |

### `status_conditionality`

**How secure does the item make the population's legal status appear?**

Level of measurement: ordinal.

This is the post-admission question the paper turns on. Code what the text implies, not what the law says.

| code | meaning |
|---|---|
| `0` | Settled. Status is treated as a completed fact. |
| `1` | Implicitly conditional: hedged language, 'currently', 'for now'. |
| `2` | Explicitly conditional: status is described as subject to review. |
| `3` | Revocable: the item is about the possibility of removal or rescission. |

### `racial_language`

**How does explicit racial vocabulary appear?**

Level of measurement: ordinal.

Explicit only. The paper's claim is that race works through the other variables; this one exists to show how rarely it is named.

| code | meaning |
|---|---|
| `0` | Absent. |
| `1` | Descriptive: race or ethnicity named as a fact. |
| `2` | Contested: someone in the item alleges racial motivation and is quoted. |
| `3` | Central: the item's own frame is about racial differential treatment. |

### `tone_policy`

**Overall valence toward the government action.**

Level of measurement: ordinal.

Judge the article's overall presentation of the government action (its language, contextual evidence and editorial treatment across the entire item), not a tally of quoted sources' opinions. A source's criticism or praise alone is not a journalist's evaluation. Attributed positions matter only as part of the article's presentation. A neutral report of strongly opposing views can be neutral or balanced. Distinguish evaluation of the policy from evaluation of the people. Use intensity anchors consistently; flag uncertain close calls.

| code | meaning |
|---|---|
| `-2` | Strongly negative: sustained, pronounced criticism or discrediting of the policy. |
| `-1` | Moderately negative: discernibly critical overall presentation. |
| `0` | Neutral or balanced: descriptive or substantively balanced treatment. |
| `1` | Moderately positive: discernibly supportive overall presentation. |
| `2` | Strongly positive: sustained, pronounced endorsement or justification. |

## Deservingness criteria (CARIN)

Each criterion is a ground on which a group can be judged more or less deserving of protection. Code the criterion as present when the item says something that bears on that ground for the refugee population the item is about, whether in the outlet's own voice or in a quoted source's. A word on its own is not enough: 'legal' in 'legal challenge' is not a Control judgement. Direction is always coded from the standpoint of the population's claim to protection: favourable supports the claim, unfavourable undercuts it. Voice records who makes the judgement, so that an official's accusation reported by a journalist is not counted as the journalist's own. The population is the one the case is about: Afrikaners or white South Africans admitted or seeking admission as refugees, and refugees or other immigrants already admitted whose status is being re-examined. A judgement about immigrants in general, or about fraud committed by other people, is coded only when the item applies it to that population. White South Africans who are not applicants (a visiting golfer, a politician) are not the population. From v0.4 favourable and unfavourable judgements are coded separately, each with its own voice, because one item often carries both: an official asserts persecution and the outlet says the claim is false. Code the official's assertion under favourable with voice official, and the outlet's contradiction under unfavourable with voice journalist. Reporting an action taken against the population (an arrest, a detention, a review) is not a judgement of the population: code Control only when the item says something about the population's own responsibility, lawfulness or compliance.

Four variables per criterion: a favourable judgement and its voice, an unfavourable judgement and its voice. The criteria follow van Oorschot (2000, 2006); their application to news content follows De Coninck and Steeman (2026).

### `carin_control_favourable`

**Control: does the item carry a judgement that supports the population's claim to protection? Is the population presented as responsible for its own situation or for a breach of the rules?**

Level of measurement: nominal.

Favourable: not to blame, lawfully admitted, already vetted, followed the rules, fled for reasons outside their control. Unfavourable: fraud, misrepresentation, unlawful presence, improper admission, a need for re-vetting, criminality. Code yes if at least one favourable judgement on this ground appears anywhere in the item, whoever voices it and whether or not the item goes on to dispute it.

| code | meaning |
|---|---|
| `yes` | At least one favourable judgement on this ground. |
| `no` | None. |

### `carin_control_favourable_voice`

**Control: who makes the favourable judgement?**

Level of measurement: nominal.

Leave blank where there is no such judgement. Code the voice that carries it with most weight. Journalist means the outlet's own voice, with no attribution.

| code | meaning |
|---|---|
| `official` | United States executive branch or law enforcement, at any level. |
| `judge_court` | A judge, a court ruling or order. |
| `legislator` | A member of Congress or of a state or local legislature. |
| `foreign_official` | An official of another government. |
| `journalist` | The outlet's own voice, unattributed. |
| `refugee` | A member of the affected population or their family. |
| `advocate_legal` | An advocacy organisation, lawyer or court filing for the population. |
| `other_source` | Any other quoted source, including experts and former officials. |
| `multiple` | Two kinds of voice carry it equally; name them in coder_notes. |

### `carin_control_unfavourable`

**Control: does the item carry a judgement that undercuts the population's claim to protection? Is the population presented as responsible for its own situation or for a breach of the rules?**

Level of measurement: nominal.

Favourable: not to blame, lawfully admitted, already vetted, followed the rules, fled for reasons outside their control. Unfavourable: fraud, misrepresentation, unlawful presence, improper admission, a need for re-vetting, criminality. Code yes if at least one unfavourable judgement on this ground appears anywhere in the item, whoever voices it and whether or not the item goes on to dispute it.

| code | meaning |
|---|---|
| `yes` | At least one unfavourable judgement on this ground. |
| `no` | None. |

### `carin_control_unfavourable_voice`

**Control: who makes the unfavourable judgement?**

Level of measurement: nominal.

Leave blank where there is no such judgement. Code the voice that carries it with most weight. Journalist means the outlet's own voice, with no attribution.

| code | meaning |
|---|---|
| `official` | United States executive branch or law enforcement, at any level. |
| `judge_court` | A judge, a court ruling or order. |
| `legislator` | A member of Congress or of a state or local legislature. |
| `foreign_official` | An official of another government. |
| `journalist` | The outlet's own voice, unattributed. |
| `refugee` | A member of the affected population or their family. |
| `advocate_legal` | An advocacy organisation, lawyer or court filing for the population. |
| `other_source` | Any other quoted source, including experts and former officials. |
| `multiple` | Two kinds of voice carry it equally; name them in coder_notes. |

### `carin_attitude_favourable`

**Attitude: does the item carry a judgement that supports the population's claim to protection? Is the population presented as grateful, compliant and willing to fit in, or the reverse?**

Level of measurement: nominal.

Favourable: gratitude, respect for the law, cooperation with authorities, effort to learn English or to integrate. Unfavourable: ingratitude, refusal, hostility, defiance. Code yes if at least one favourable judgement on this ground appears anywhere in the item, whoever voices it and whether or not the item goes on to dispute it.

| code | meaning |
|---|---|
| `yes` | At least one favourable judgement on this ground. |
| `no` | None. |

### `carin_attitude_favourable_voice`

**Attitude: who makes the favourable judgement?**

Level of measurement: nominal.

Leave blank where there is no such judgement. Attribute favourable attitude to the source that actually expresses or clearly conveys the evaluation. Quoting or paraphrasing a source does not make the evaluation the journalist's own. Choose the source category carrying the most weight; use multiple only when different categories receive comparable prominence, and name those categories in coder_notes. Use official, foreign_official, judge_court, legislator, refugee, advocate_legal, journalist or other_source as defined.

| code | meaning |
|---|---|
| `official` | United States executive branch or law enforcement, at any level. |
| `judge_court` | A judge, a court ruling or order. |
| `legislator` | A member of Congress or of a state or local legislature. |
| `foreign_official` | An official of another government. |
| `journalist` | The outlet's own voice, unattributed. |
| `refugee` | A member of the affected population or their family. |
| `advocate_legal` | An advocacy organisation, lawyer or court filing for the population. |
| `other_source` | Any other quoted source, including experts and former officials. |
| `multiple` | Two kinds of voice carry it equally; name them in coder_notes. |

### `carin_attitude_unfavourable`

**Attitude: does the item carry a judgement that undercuts the population's claim to protection? Is the population presented as grateful, compliant and willing to fit in, or the reverse?**

Level of measurement: nominal.

Favourable: gratitude, respect for the law, cooperation with authorities, effort to learn English or to integrate. Unfavourable: ingratitude, refusal, hostility, defiance. Code yes if at least one unfavourable judgement on this ground appears anywhere in the item, whoever voices it and whether or not the item goes on to dispute it.

| code | meaning |
|---|---|
| `yes` | At least one unfavourable judgement on this ground. |
| `no` | None. |

### `carin_attitude_unfavourable_voice`

**Attitude: who makes the unfavourable judgement?**

Level of measurement: nominal.

Leave blank where there is no such judgement. Code the voice that carries it with most weight. Journalist means the outlet's own voice, with no attribution.

| code | meaning |
|---|---|
| `official` | United States executive branch or law enforcement, at any level. |
| `judge_court` | A judge, a court ruling or order. |
| `legislator` | A member of Congress or of a state or local legislature. |
| `foreign_official` | An official of another government. |
| `journalist` | The outlet's own voice, unattributed. |
| `refugee` | A member of the affected population or their family. |
| `advocate_legal` | An advocacy organisation, lawyer or court filing for the population. |
| `other_source` | Any other quoted source, including experts and former officials. |
| `multiple` | Two kinds of voice carry it equally; name them in coder_notes. |

### `carin_reciprocity_favourable`

**Reciprocity: does the item carry a judgement that supports the population's claim to protection? Is the population presented as contributing in return, or as taking without giving?**

Level of measurement: nominal.

Favourable: work, skills, farming, business ownership, taxes paid, service to the community. Unfavourable: taking without giving, or costs, benefits or misuse of programmes framed as non-contribution or reduced deservingness; economic circumstances alone are insufficient. Code yes if at least one favourable judgement on this ground appears anywhere in the item, whoever voices it and whether or not the item goes on to dispute it.

| code | meaning |
|---|---|
| `yes` | At least one favourable judgement on this ground. |
| `no` | None. |

### `carin_reciprocity_favourable_voice`

**Reciprocity: who makes the favourable judgement?**

Level of measurement: nominal.

Leave blank where there is no such judgement. Code the voice that carries it with most weight. Journalist means the outlet's own voice, with no attribution.

| code | meaning |
|---|---|
| `official` | United States executive branch or law enforcement, at any level. |
| `judge_court` | A judge, a court ruling or order. |
| `legislator` | A member of Congress or of a state or local legislature. |
| `foreign_official` | An official of another government. |
| `journalist` | The outlet's own voice, unattributed. |
| `refugee` | A member of the affected population or their family. |
| `advocate_legal` | An advocacy organisation, lawyer or court filing for the population. |
| `other_source` | Any other quoted source, including experts and former officials. |
| `multiple` | Two kinds of voice carry it equally; name them in coder_notes. |

### `carin_reciprocity_unfavourable`

**Reciprocity: does the item carry a judgement that undercuts the population's claim to protection? Is the population presented as contributing in return, or as taking without giving?**

Level of measurement: nominal.

Favourable: work, skills, farming, business ownership, taxes paid, service to the community. Unfavourable: taking without giving, or costs, benefits or misuse of programmes framed as non-contribution or reduced deservingness; economic circumstances alone are insufficient. For unfavourable reciprocity, count an explicit or clearly implied judgement that the affected refugees take without giving, exploit resources without contributing, fail to contribute, or are less deserving because of perceived non-contribution. Public assistance, programme costs, unemployment or employment barriers alone do not establish this judgement. Code yes if at least one unfavourable judgement on this ground appears anywhere in the item, whoever voices it and whether or not the item goes on to dispute it.

| code | meaning |
|---|---|
| `yes` | At least one unfavourable judgement on this ground. |
| `no` | None. |

### `carin_reciprocity_unfavourable_voice`

**Reciprocity: who makes the unfavourable judgement?**

Level of measurement: nominal.

Leave blank where there is no such judgement. Code the voice that carries it with most weight. Journalist means the outlet's own voice, with no attribution.

| code | meaning |
|---|---|
| `official` | United States executive branch or law enforcement, at any level. |
| `judge_court` | A judge, a court ruling or order. |
| `legislator` | A member of Congress or of a state or local legislature. |
| `foreign_official` | An official of another government. |
| `journalist` | The outlet's own voice, unattributed. |
| `refugee` | A member of the affected population or their family. |
| `advocate_legal` | An advocacy organisation, lawyer or court filing for the population. |
| `other_source` | Any other quoted source, including experts and former officials. |
| `multiple` | Two kinds of voice carry it equally; name them in coder_notes. |

### `carin_identity_favourable`

**Identity: does the item carry a judgement that supports the population's claim to protection? Is the population presented as culturally close to, or distant from, the receiving society?**

Level of measurement: nominal.

Favourable: shared values, language, faith or way of life; 'neighbours'; belonging to the community. Unfavourable: cultural distance, incompatibility, foreignness, failure to assimilate. Naming a group's race, ethnicity or religion as a fact is not by itself a judgement: code present only when the item uses it to mark closeness or distance. Code yes if at least one favourable judgement on this ground appears anywhere in the item, whoever voices it and whether or not the item goes on to dispute it.

| code | meaning |
|---|---|
| `yes` | At least one favourable judgement on this ground. |
| `no` | None. |

### `carin_identity_favourable_voice`

**Identity: who makes the favourable judgement?**

Level of measurement: nominal.

Leave blank where there is no such judgement. Code the voice that carries it with most weight. Journalist means the outlet's own voice, with no attribution.

| code | meaning |
|---|---|
| `official` | United States executive branch or law enforcement, at any level. |
| `judge_court` | A judge, a court ruling or order. |
| `legislator` | A member of Congress or of a state or local legislature. |
| `foreign_official` | An official of another government. |
| `journalist` | The outlet's own voice, unattributed. |
| `refugee` | A member of the affected population or their family. |
| `advocate_legal` | An advocacy organisation, lawyer or court filing for the population. |
| `other_source` | Any other quoted source, including experts and former officials. |
| `multiple` | Two kinds of voice carry it equally; name them in coder_notes. |

### `carin_identity_unfavourable`

**Identity: does the item carry a judgement that undercuts the population's claim to protection? Is the population presented as culturally close to, or distant from, the receiving society?**

Level of measurement: nominal.

Favourable: shared values, language, faith or way of life; 'neighbours'; belonging to the community. Unfavourable: cultural distance, incompatibility, foreignness, failure to assimilate. Naming a group's race, ethnicity or religion as a fact is not by itself a judgement: code present only when the item uses it to mark closeness or distance. Code yes if at least one unfavourable judgement on this ground appears anywhere in the item, whoever voices it and whether or not the item goes on to dispute it.

| code | meaning |
|---|---|
| `yes` | At least one unfavourable judgement on this ground. |
| `no` | None. |

### `carin_identity_unfavourable_voice`

**Identity: who makes the unfavourable judgement?**

Level of measurement: nominal.

Leave blank where there is no such judgement. Code the voice that carries it with most weight. Journalist means the outlet's own voice, with no attribution.

| code | meaning |
|---|---|
| `official` | United States executive branch or law enforcement, at any level. |
| `judge_court` | A judge, a court ruling or order. |
| `legislator` | A member of Congress or of a state or local legislature. |
| `foreign_official` | An official of another government. |
| `journalist` | The outlet's own voice, unattributed. |
| `refugee` | A member of the affected population or their family. |
| `advocate_legal` | An advocacy organisation, lawyer or court filing for the population. |
| `other_source` | Any other quoted source, including experts and former officials. |
| `multiple` | Two kinds of voice carry it equally; name them in coder_notes. |

### `carin_need_favourable`

**Need: does the item carry a judgement that supports the population's claim to protection? Is the population presented as facing persecution, danger or hardship that calls for protection?**

Level of measurement: nominal.

Favourable: persecution, violence, vulnerability or hardship treated as real. Unfavourable: the claim of persecution or danger is questioned, described as unsupported, or denied. Code yes if at least one favourable judgement on this ground appears anywhere in the item, whoever voices it and whether or not the item goes on to dispute it.

| code | meaning |
|---|---|
| `yes` | At least one favourable judgement on this ground. |
| `no` | None. |

### `carin_need_favourable_voice`

**Need: who makes the favourable judgement?**

Level of measurement: nominal.

Leave blank where there is no such judgement. Code the voice that carries it with most weight. Journalist means the outlet's own voice, with no attribution.

| code | meaning |
|---|---|
| `official` | United States executive branch or law enforcement, at any level. |
| `judge_court` | A judge, a court ruling or order. |
| `legislator` | A member of Congress or of a state or local legislature. |
| `foreign_official` | An official of another government. |
| `journalist` | The outlet's own voice, unattributed. |
| `refugee` | A member of the affected population or their family. |
| `advocate_legal` | An advocacy organisation, lawyer or court filing for the population. |
| `other_source` | Any other quoted source, including experts and former officials. |
| `multiple` | Two kinds of voice carry it equally; name them in coder_notes. |

### `carin_need_unfavourable`

**Need: does the item carry a judgement that undercuts the population's claim to protection? Is the population presented as facing persecution, danger or hardship that calls for protection?**

Level of measurement: nominal.

Favourable: persecution, violence, vulnerability or hardship treated as real. Unfavourable: the claim of persecution or danger is questioned, described as unsupported, or denied. Code yes if at least one unfavourable judgement on this ground appears anywhere in the item, whoever voices it and whether or not the item goes on to dispute it.

| code | meaning |
|---|---|
| `yes` | At least one unfavourable judgement on this ground. |
| `no` | None. |

### `carin_need_unfavourable_voice`

**Need: who makes the unfavourable judgement?**

Level of measurement: nominal.

Leave blank where there is no such judgement. Code the voice that carries it with most weight. Journalist means the outlet's own voice, with no attribution.

| code | meaning |
|---|---|
| `official` | United States executive branch or law enforcement, at any level. |
| `judge_court` | A judge, a court ruling or order. |
| `legislator` | A member of Congress or of a state or local legislature. |
| `foreign_official` | An official of another government. |
| `journalist` | The outlet's own voice, unattributed. |
| `refugee` | A member of the affected population or their family. |
| `advocate_legal` | An advocacy organisation, lawyer or court filing for the population. |
| `other_source` | Any other quoted source, including experts and former officials. |
| `multiple` | Two kinds of voice carry it equally; name them in coder_notes. |

## Extended variables

### `secondary_frame`

**The next most prominent characterisation, if any.**

Level of measurement: nominal.

Code the next most prominent distinct characterisation of the refugee population only when it is substantively developed through explanation, evidence or sustained discussion; a passing reference or separate problem is insufficient. Use one of the substantive refugee_frame categories, not the problem_definition categories. If none is developed, code none (not a structural blank). If refugee_frame is mixed, record the co-dominant frames in coder_notes; do not count either co-dominant as a secondary frame. Code a further distinct lower-weight frame only if genuinely developed; otherwise none. If the source text is unassessable, flag and leave blank.

| code | meaning |
|---|---|
| `victim_deserving` | Persecuted, endangered, owed protection. |
| `threat_security` | A danger to safety or order. |
| `fraud_suspect` | Possibly dishonest; status possibly obtained improperly. |
| `economic_burden` | A cost. |
| `contributor_neighbour` | Working, contributing, embedded in local life. |
| `bureaucratic_case` | A file, a number, a caseload; no human characterisation. |
| `political_symbol` | Invoked to make a point about somebody else's politics. |
| `contested_claimant` | A group whose claim to protection is presented as disputed, or as favoured over other groups. |
| `none` | No substantively developed secondary characterisation. |

### `n_sources_advocacy`

**Of those, how many are advocacy organisations or legal counsel for the population?**

Level of measurement: ratio.

Integer count. Leave blank rather than entering zero where the question does not apply to the item.

### `official_claim_contradicted`

**Does the item state that an official claim is inaccurate?**

Level of measurement: nominal.

Separate from treatment: an outlet can counter-source without concluding anything.

| code | meaning |
|---|---|
| `yes` |  |
| `no` |  |
| `na` | No official claim present. |

### `tone_refugee`

**Overall valence toward the refugee population.**

Level of measurement: ordinal.

Toward the people, not the policy. Judge the item as a whole. Moved to the extended set in v0.2: the five deservingness criteria now carry this judgement in a form that can be read off the text.

| code | meaning |
|---|---|
| `-2` | Strongly negative. |
| `-1` | Negative. |
| `0` | Neutral or balanced. |
| `1` | Positive. |
| `2` | Strongly positive. |

### `numeric_claims_present`

**Does the item carry a statistic about the population or the programme?**

Level of measurement: nominal.

Counts, rates, costs, caseloads.

| code | meaning |
|---|---|
| `yes` |  |
| `no` |  |

### `numeric_claims_sourced`

**Is that statistic attributed to a nameable source?**

Level of measurement: nominal.

Leave blank where no numeric claim is present.

| code | meaning |
|---|---|
| `yes` |  |
| `no` |  |
| `mixed` | Some sourced, some not. |

### `legal_process_detail`

**Is the legal or administrative process explained?**

Level of measurement: ordinal.

What reverification or resettlement actually involves procedurally.

| code | meaning |
|---|---|
| `0` | Absent. |
| `1` | Mentioned. |
| `2` | Explained. |

---

## Administrative fields

| field | meaning |
|---|---|
| `coder` | Initials. Kept even for solo coding, because a reliability coder may be added. |
| `coding_round` | 1 or 2. Round 2 is the re-code of the stability subsample, at least two weeks later. |
| `coding_date` | ISO date. |
| `minutes_spent` | Optional, but it is the only way to know whether the instrument is too long. |
| `flag_adjudication` | yes | no. Anything you had to decide rather than read off. |
| `coder_notes` | Free text. The reason for a hard call, in a sentence. |

---

## Levels of measurement and why they matter

The `lom` column in `variable_meta` is not documentation, it is an input. Krippendorff's alpha uses a different distance function at each level, and an ordinal variable scored as nominal reports a lower alpha than it deserves, because a one-step disagreement between `1` and `2` is penalised exactly as heavily as a four-step disagreement between `-2` and `2`. On the tone variables that difference is large. Check the level before you report the number.

## Thresholds

Alpha of 0.800 is the customary threshold for firm conclusions; 0.667 is the lowest conventionally reportable, and only for tentative ones. A variable below threshold is almost always a definition problem rather than a coding problem: rewrite the rule, rebuild the workbook, re-code the subsample, and log both runs in `reliability_log`. Reporting only the second run is the thing reviewers catch.

## Reliability design

Two human coders, each working without sight of the other's codes or of any earlier coding. Training uses ten items that are not in the reliability sample; the codebook is revised once after training and then frozen. The reliability sample is a random draw, stratified by case and outlet category, of 30 per cent of the in-sample items or 50 items, whichever is larger. Krippendorff's alpha is reported for every variable used in a claim, at the level of measurement recorded in `variable_meta`, and every run is logged in `reliability_log`. Disagreements are resolved by discussion after the alpha is computed, and the resolved codes are the data of record for those items. If an automated or AI-assisted step is used at any point (relevance screening, a dictionary measure, an additional coder), the methods section names the tool, its purpose and its agreement with the human codes, as the AEJMC policy on the ethical use of AI requires.
