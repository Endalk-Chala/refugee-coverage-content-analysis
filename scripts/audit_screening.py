"""Classify outstanding metadata checks and inventory locally available article text.

No article text or coder results are exported. File availability is not proof
of content completeness, except that the existing approved packet was separately
hash-verified with the pinned dispatch validator. Run after consolidate_corpus.py.
"""
import argparse,csv,collections,json
from pathlib import Path
def read(path):
    with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def write(path,rows):
    with path.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
def main():
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--audit',type=Path,required=True);p.add_argument('--private',type=Path,required=True);a=p.parse_args()
    q=read(a.audit/'04_screening_queue.csv');groups=read(a.audit/'02_unified_register.csv');source=read(a.audit/'01_source_membership.csv')
    pq={r['item_id']:r for p in (a.root/'data/output').glob('proquest_register*') for r in read(p)}
    members=collections.defaultdict(list)
    for r in source:members[r['unified_id']].append(r)
    names={p.name for p in a.private.rglob('*.txt') if 'second_coder' not in p.parts}
    id_names=set()
    for n in names:
        tail=n.rsplit('_',1)[-1].removesuffix('.txt')
        if tail in pq:id_names.add(tail)
    result=[]
    for g in groups:
        ids=[r['item_id'] for r in members[g['unified_id']] if r['item_id']]
        any_local=any(i in id_names or (pq.get(i,{}).get('fulltext_file') or '') in names for i in ids)
        availability='approved_packet_verified' if 'approved_core' in g['packet_decision'] and g['packet_has_text']=='yes' and any_local else 'local_filename_match' if any_local else 'historical_retrieval_log_only' if 'retrieval' in g['sources'] else 'not_found_in_supplied_archives'
        result.append(dict(unified_id=g['unified_id'],item_id=g['item_id'],case=g['case'],corpus_role=g['corpus_role'],source_text_availability=availability))
    write(a.audit/'05_text_availability.csv',result)
    avail={r['unified_id']:r['source_text_availability'] for r in result}
    actions=[]
    for g in q:
        role=g['corpus_role'];window=g['window'];uid=g['unified_id']
        if role=='review':
            if window=='no':action='hold_outside_original_window';reason='Confirmed date outside documented window; retain for possible extension only.'
            elif avail[uid] in ('approved_packet_verified','local_filename_match'):action='manual_read_available_text';reason='Full text located by ID or filename; requires relevance and genre check.'
            else:action='retrieve_fulltext_and_screen';reason='Conflicting or incomplete source labels; headline alone cannot establish eligibility.'
        elif role=='discovery':
            action='confirm_case_date_and_text';reason='Unmatched discovery hit; verify metadata and text before inclusion.'
        elif 'approved_core' in g['packet_decision']:
            action='retain_approved_flag_conflict';reason='Prior investigator approval controls the frozen packet; conflict retained for audit.'
        else:
            action='retain_provisional_role_flag_conflict';reason='An existing classification or corroborated reassignment controls provisionally; verify against text before expanded-sample coding.'
        actions.append(dict(unified_id=uid,case=g['case'],corpus_role=role,window=window,availability=avail[uid],action=action,reason=reason))
    write(a.audit/'04_screening_actions.csv',actions)
    s={'actions':dict(collections.Counter(r['action'] for r in actions)),'core_in_window_text_availability':dict(collections.Counter(r['source_text_availability'] for r in result if r['corpus_role']=='core_in_window')),'core_extension_text_availability':dict(collections.Counter(r['source_text_availability'] for r in result if r['corpus_role']=='core_extension')),'packet_verified':sum(r['source_text_availability']=='approved_packet_verified' for r in result)}
    (a.audit/'04_screening_summary.json').write_text(json.dumps(s,indent=2)+'\n');print(json.dumps(s,indent=2))
if __name__=='__main__':main()
