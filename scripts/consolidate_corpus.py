"""Consolidate public source registers without modifying them.
Optional packet_decisions.csv is a metadata-only overlay of investigator-approved
and contextual/opinion inventory decisions. No article text is processed or emitted.
"""
import argparse,csv,collections,hashlib,json,re,unicodedata
from pathlib import Path
from datetime import date
from urllib.parse import urlsplit,parse_qsl,urlencode

def read(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def write(p, rows, fields=None):
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields or list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
def norm(s):
    s=unicodedata.normalize('NFKC',s.lower())
    return ' '.join(re.sub(r'[^\w\s]','',s).split())
def outlet(s):
    return {'mpr news npr wire':'mpr news','msnbc msnow':'msnbc','the new york times':'new york times','the washington post':'washington post','the wall street journal':'wall street journal'}.get(norm(s),norm(s))
def case(s):
    s=s.lower()
    return 'afrikaner' if 'afrikaner' in s else 'parris' if 'parris' in s else ''
def iso(s):
    try:return date.fromisoformat(s[:10]).isoformat()
    except (ValueError,TypeError):return ''
def window(c,d):
    limits={'afrikaner':('2025-02-01','2025-12-31'),'parris':('2025-12-01','2026-10-31')}
    return 'unknown' if c not in limits or not d else 'yes' if limits[c][0]<=d<=limits[c][1] else 'no'
def url(s):
    if not s:return ''
    try:
        p=urlsplit(s);host=p.netloc.lower().removeprefix('www.')
        if not host:return ''
        path=p.path.rstrip('/')
        q=urlencode(sorted((k,v) for k,v in parse_qsl(p.query) if not (k.startswith('utm_') or k in {'fbclid','gclid','taid'})))
        return host+path+('?' + q if q else '')
    except ValueError:return ''
def classify(status,src,inc):
    status=status.lower()
    if src=='retrieval':
        return 'previously_eligible' if inc=='yes' else 'excluded'
    if src=='discovery':return 'discovery_only'
    if status in ('include','core: refugee review'):return 'core_candidate'
    if status=='duplicate version':return 'duplicate_version'
    if status.startswith('reassign'):return 'reassign_review'
    if 'opinion' in status:return 'opinion'
    if status.startswith('context'):return 'context'
    if status.startswith('hand-screen'):return 'manual_review'
    if status.startswith('exclude') or status.startswith('outside'):return 'excluded'
    return 'manual_review'
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);ap.add_argument('--out',type=Path,required=True);ap.add_argument('--decisions',type=Path,required=True);a=ap.parse_args()
    inputs=a.root/'data/output';out=a.out
    overlay={r['item_id']:r for r in read(a.decisions)}; rows=[]
    specs=[('proquest_register_afrikaner.csv','proquest','afrikaner'),('proquest_register_parris.csv','proquest','parris'),('mediacloud_register_afrikaner.csv','mediacloud','afrikaner'),('mediacloud_register_parris.csv','mediacloud','parris'),('retrieval_log.csv','retrieval',''),('search_candidates.csv','discovery','')]
    for file,src,register_case in specs:
        for i,r in enumerate(read(inputs/file),1):
            id=r.get('item_id','');dec=overlay.get(id,{})
            c=case(r.get('case','')) or register_case
            status=r.get('status',r.get('include',r.get('screen','')))
            d=iso(r.get('pub_date',r.get('publish_date',r.get('date_used',r.get('date_raw','')))))
            h=r.get('headline',r.get('title',r.get('headline_recorded','')))
            u=r.get('url',r.get('nyt_url',''))
            cat=classify(status,src,r.get('include',''))
            row=dict(record_id=f'{src.upper()}-{register_case[:1].upper() or "X"}-{i:04d}',source=src,register=file,source_row=i,item_id=id,story_id=r.get('story_id',''),case=c,outlet=r.get('outlet',''),pub_date=d,headline=h,url=u,original_status=status,baseline_class=cat,window=window(c,d),packet_decision=dec.get('packet_decision',''),packet_phase=dec.get('phase',''),packet_has_text=dec.get('has_text',''),effective_class=dec.get('packet_decision','') or cat,proquest_id=r.get('proquest_id',''))
            rows.append(row)
    # Union only high-confidence exact record links: known story ID within a single
    # register; exact canonical URL; same normalized outlet+headline
    # with publication dates <=3 days apart. No fuzzy mergers or cross-case silent override.
    parent=list(range(len(rows)));links=[]
    def find(x):
        while parent[x]!=x:parent[x]=parent[parent[x]];x=parent[x]
        return x
    def merge(i,j,rule):
        if find(i)!=find(j):
            parent[find(j)]=find(i);links.append(dict(record_a=rows[i]['record_id'],record_b=rows[j]['record_id'],rule=rule))
    bystory={};byurl={};bytitle=collections.defaultdict(list)
    for j,r in enumerate(rows):
        if r['story_id']:
            k=(r['register'],r['story_id'])
            if k in bystory:merge(bystory[k],j,'same register story_id')
            else:bystory[k]=j
        u=url(r['url'])
        if u:
            if u in byurl:merge(byurl[u],j,'exact canonical URL')
            else:byurl[u]=j
        k=(outlet(r['outlet']),norm(r['headline']))
        if all(k) and r['pub_date']:
            for i in bytitle[k]:
                s=rows[i]
                if abs((date.fromisoformat(s['pub_date'])-date.fromisoformat(r['pub_date'])).days)<=3:merge(i,j,'exact outlet+headline, date within 3 days')
            bytitle[k].append(j)
    groups=collections.defaultdict(list)
    for i,r in enumerate(rows):groups[find(i)].append(r)
    unified=[];review=[];membership=[];near=[]
    priority={'approved_core':0,'opinion':1,'context':1,'core_candidate':2,'previously_eligible':3,'manual_review':4,'reassign_review':5,'excluded':6,'discovery_only':7,'duplicate_version':8}
    source_rank={'proquest':0,'retrieval':1,'mediacloud':2,'discovery':3}
    for i,g in enumerate(sorted(groups.values(),key=lambda g:min(r['record_id'] for r in g)),1):
        uid=f'ARL-U{i:04d}'
        g.sort(key=lambda r:(priority.get(r['effective_class'],9),source_rank[r['source']],r['record_id']))
        primary=g[0]; classes={r['effective_class'] for r in g if r['effective_class'] not in {'duplicate_version','discovery_only'}}
        cases={r['case'] for r in g if r['case']}; statuses=' | '.join(sorted({r['original_status'] for r in g if r['original_status']}))
        pc={r['packet_decision'] for r in g if r['packet_decision']}; approved=[r for r in g if r['packet_decision']=='approved_core']
        if approved:primary=approved[0]
        elif pc:primary=next(r for r in g if r['packet_decision'])
        conflict= len(cases)>1 or len(pc)>1 or bool(classes & {'context','opinion','excluded'} and classes & {'approved_core','core_candidate','previously_eligible'})
        resolved=primary['effective_class']
        if not approved and not pc and conflict:
            # Reciprocal status labels explicitly reassign a hit to the other case;
            # where a core row in the target case corroborates it, retain that row.
            target={r['case'] for r in g if r['baseline_class']=='core_candidate'}
            reassign=[r for r in g if r['baseline_class']=='reassign_review']
            if len(target)==1 and reassign and all(next(iter(target)) in r['original_status'].lower() for r in reassign) and classes <= {'core_candidate','reassign_review','previously_eligible'}:
                primary=next(r for r in g if r['baseline_class']=='core_candidate');resolved='core_candidate'
            else:resolved='manual_review_conflict'
        elif not approved and not pc and resolved=='opinion' and 'context' in classes:resolved='manual_review_conflict'
        c=primary['case'] or (next(iter(cases)) if len(cases)==1 else '')
        # Never infer date from an undated discovery hit when no source confirms it.
        w=window(c,primary['pub_date'])
        if resolved in ('approved_core','core_candidate','previously_eligible'):
            role='core_in_window' if w=='yes' else 'core_extension' if w=='no' else 'date_review'
        elif resolved=='opinion':role='opinion_in_window' if w=='yes' else 'opinion_extension' if w=='no' else 'opinion_date_review'
        elif resolved=='context':role='context_in_window' if w=='yes' else 'context_extension' if w=='no' else 'context_date_review'
        elif resolved=='manual_review' or resolved=='manual_review_conflict' or resolved=='reassign_review':role='review'
        elif resolved=='discovery_only':role='discovery'
        else:role='excluded'
        u=dict(unified_id=uid,representative_id=primary['record_id'],item_id=primary['item_id'],case=c,outlet=primary['outlet'],pub_date=primary['pub_date'],headline=primary['headline'],url=next((r['url'] for r in g if r['url']),''),source_count=len(g),sources='|'.join(sorted({r['source'] for r in g})),original_statuses=statuses,packet_decision='|'.join(sorted(pc)),packet_phase=primary['packet_phase'],packet_has_text=primary['packet_has_text'],window=w,screening_class=resolved,corpus_role=role,conflict='yes' if conflict else 'no',case_conflict='yes' if len(cases)>1 else 'no')
        unified.append(u)
        if role in ('review','date_review','discovery','opinion_date_review','context_date_review') or conflict:review.append(u)
        for r in g:
            r['unified_id']=uid;r['representative']='yes' if r is primary else 'no';membership.append(r)
    # Flag potentially same-day similar titles without merging; avoid aggressive semantic dedupe.
    byout=collections.defaultdict(list)
    for u in unified:
        if u['pub_date'] and u['headline']:byout[(outlet(u['outlet']),u['pub_date'])].append(u)
    for g in byout.values():
        for i,x in enumerate(g):
            for y in g[i+1:]:
                h1=set(norm(x['headline']).split());h2=set(norm(y['headline']).split())
                sim=len(h1&h2)/len(h1|h2) if h1|h2 else 0
                if sim>=.70:near.append(dict(unified_a=x['unified_id'],unified_b=y['unified_id'],title_similarity=round(sim,3),action='review only; not merged'))
    write(out/'01_source_membership.csv',membership)
    write(out/'02_unified_register.csv',unified)
    write(out/'02_duplicate_links.csv',links)
    write(out/'02_possible_duplicate_review.csv',near,['unified_a','unified_b','title_similarity','action'])
    write(out/'04_screening_queue.csv',review)
    for role,name in [(('core_in_window',),'05_core_window_candidates.csv'),(('core_extension',),'05_core_extension_candidates.csv'),(('opinion_in_window','opinion_extension','opinion_date_review'),'05_opinion_inventory.csv'),(('context_in_window','context_extension','context_date_review'),'05_context_inventory.csv')]:
        write(out/name,[r for r in unified if r['corpus_role'] in role])
    # Preserve approved sample by item ID, even if duplicate or window conflict is found.
    approved_rows=[r for r in membership if r['packet_decision']=='approved_core']
    write(out/'05_approved_packet_register.csv',approved_rows)
    def counts(rs,k):return dict(sorted(collections.Counter(r[k] or 'unknown' for r in rs).items()))
    summ=dict(source_rows=len(rows),source_counts=counts(rows,'source'),unified_groups=len(unified),linked_rows=len(rows)-len(unified),links_by_rule=counts(links,'rule'),roles=counts(unified,'corpus_role'),case_role=[{'case':c,'roles':counts([r for r in unified if r['case']==c],'corpus_role')} for c in ('afrikaner','parris','')],conflicts=sum(r['conflict']=='yes' for r in unified),possible_duplicates=len(near),approved_rows=len(approved_rows),approved_by_case=counts(approved_rows,'case'),approved_window=counts(approved_rows,'window'),review_queue=len(review),overlay_rows=len(overlay),overlay_matched=sum(r['item_id'] in overlay for r in rows))
    (out/'03_audit_summary.json').write_text(json.dumps(summ,indent=2)+'\n',encoding='utf-8');print(json.dumps(summ,indent=2))
if __name__=='__main__':main()
