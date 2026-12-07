"""Build a self-contained HTML tool for adjudicating or reviewing two codings.

Two modes:

  adjudicate  Queue of the rows where the two codings differ. For each, take
              either rating or choose another, with a required rationale.
  review      Queue of all rows (filterable: agreed / disagreed / undecided).
              Confirm the current final rating, or change it with a
              required rationale. Prior decisions can be preloaded.

A side is a coding sheet (CSV, or a workbook with a `Coding` sheet, as read
by check_sheet.py) or a column prefix of a merged CSV exported by this tool,
written as `merged.csv#agent1_`. Evidence-pack columns (`pack_*`) are read
from --pack when given. Decisions are kept in the browser, can be backed up
and imported as JSON, and are exported as a merged CSV and as a coding sheet
that check_sheet.py and coverage.py read.

Example (second coder's review of the agents' agreed ratings):

  python make_review_tool.py review \\
      --side "merged.csv#agent1_" "Agent 1" --side "merged.csv#agent2_" "Agent 2" \\
      --prior merged.csv --pack coding-VS.xlsx --coder VS \\
      --title "Second coding: review of agent ratings" --out review.html
"""

import argparse
import csv
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_sheet import RATINGS, read  # noqa: E402

HERE = Path(__file__).resolve().parent
ANALOGUE = {
    "annealing": "analogue_annealing",
    "neutral_atom_analog": "analogue_analog_neutral_atom",
    "photonic": "analogue_photonic",
}
TEMPLATE_COLS = [
    "coder",
    "platform",
    "platform_type",
    "technology",
    "attribute_id",
    "category",
    "attribute",
    "rating",
    "evidence_url",
    "interface_and_version",
    "note",
]
SIDE_FIELDS = {
    "rating": "rating",
    "note": "note",
    "evidence_url": "evidence_url",
    "interface_and_version": "interface",
}
MERGED_FIELDS = {
    "rating": "rating",
    "note": "note",
    "evidence_url": "evidence_url",
    "interface_and_version": "interface",
}


def read_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def load_side(spec):
    path, _, prefix = spec.partition("#")
    if prefix:
        out = {}
        for r in read_csv(path):
            out[(r["platform"], r["attribute_id"])] = {
                "rating": r[prefix + "rating"],
                "note": r.get(prefix + "note", ""),
                "links": r.get(prefix + "evidence_url", ""),
                "interface": r.get(
                    prefix + "interface", r.get(prefix + "interface_and_version", "")
                ),
            }
        return out
    return {
        (r["platform"].strip(), r["attribute_id"].strip()): {
            "rating": (r.get("rating") or "").strip(),
            "note": r.get("note") or "",
            "links": r.get("evidence_url") or "",
            "interface": r.get("interface_and_version") or "",
        }
        for r in read(path)
    }


def load_pack(path):
    if not path:
        return {}
    from openpyxl import load_workbook

    rows = list(load_workbook(path, read_only=True)["Coding"].iter_rows(values_only=True))
    head = [str(h) for h in rows[0]]
    out = {}
    for r in rows[1:]:
        d = dict(zip(head, ["" if v is None else str(v) for v in r]))
        out[(d["platform"], d["attribute_id"])] = {
            k.replace("pack_", "").replace("_", " "): v
            for k, v in d.items()
            if k.startswith("pack_") and k != "pack_sources" and v
        }
    return out


def load_prior(path):
    if not path:
        return {}
    out = {}
    for r in read_csv(path):
        if r.get("review_status") == "decided" and r.get("final_rating"):
            out[(r["platform"], r["attribute_id"])] = {
                "rating": r["final_rating"],
                "choice": r.get("decision_source", ""),
                "reason": r.get("rationale", ""),
                "rule": r.get("rubric_clause", ""),
                "evidence": r.get("decision_evidence_url", ""),
                "updated": r.get("decided_at", ""),
            }
    return out


def build_rows(sides, pack, prior):
    template = read_csv(HERE / "coding-sheet-template.csv")
    attrs = {a["id"]: a for a in read_csv(HERE / "attributes.csv")}
    rows = []
    for t in template:
        key = (t["platform"], t["attribute_id"])
        for spec, side in sides:
            if key not in side:
                sys.exit(f"{spec}: no row for {key}")
            if side[key]["rating"] not in RATINGS:
                sys.exit(f"{spec}: invalid rating {side[key]['rating']!r} for {key}")
        a = attrs[t["attribute_id"]]
        definition = a["definition_gate_model"]
        analogue = a.get(ANALOGUE.get(t["technology"], ""), "")
        if analogue and analogue != "same":
            definition = f"{analogue} (analogue; gate model: {definition})"
        rows.append(
            {
                "id": f"{t['platform']}|{t['attribute_id']}",
                "template": t,
                "platform": t["platform"],
                "attrId": t["attribute_id"],
                "category": t["category"],
                "attribute": t["attribute"],
                "definition": definition,
                "sides": [side[key] for _, side in sides],
                "pack": pack.get(key, {}),
                "prior": prior.get(key),
            }
        )
    return rows


PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITLE__</title>
<style>
*{box-sizing:border-box}body{margin:0;font:14px/1.45 system-ui,sans-serif;color:#1d2430;background:#f5f6f8}
header{display:flex;justify-content:space-between;align-items:center;gap:1rem;padding:.7rem 1rem;background:#fff;border-bottom:1px solid #d8dce3;position:sticky;top:0;z-index:2}
header h1{font-size:1.1rem;margin:0}header p{margin:.1rem 0 0;color:#5a6474;font-size:.85rem}
button,select,input,textarea{font:inherit}button{padding:.35rem .7rem;border:1px solid #9aa4b2;border-radius:4px;background:#fff;cursor:pointer}
button.primary{background:#1f5fbf;color:#fff;border-color:#1f5fbf}button[aria-pressed=true]{background:#e3edfb;border-color:#1f5fbf}
button:disabled{opacity:.5;cursor:default}
main{display:grid;grid-template-columns:300px 1fr;height:calc(100vh - 62px)}
aside{border-right:1px solid #d8dce3;background:#fff;display:flex;flex-direction:column;min-height:0}
.filters{padding:.7rem;display:grid;gap:.4rem;border-bottom:1px solid #e6e9ee}.filters label{display:grid;font-size:.8rem;color:#5a6474}
progress{width:100%}.list{overflow:auto;flex:1}.list button{display:block;width:100%;text-align:left;border:0;border-bottom:1px solid #eef0f3;border-radius:0;padding:.45rem .7rem}
.list button[aria-current=true]{background:#e3edfb}.list span{display:block;font-size:.8rem;color:#5a6474}.list span.done{color:#1d7a3a}
.workspace{overflow:auto;padding:1rem 1.2rem}.meta{color:#5a6474;font-size:.85rem}
.topline{display:flex;justify-content:space-between;align-items:center}.navigation{display:flex;gap:.5rem;align-items:center}
h2{margin:.3rem 0}.definition{color:#3a4454;margin:.2rem 0 .8rem}
.current{margin:.2rem 0 .8rem}.columns{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:.8rem}
.card{background:#fff;border:1px solid #d8dce3;border-radius:6px;padding:.7rem}.card h3{margin:0 0 .3rem;font-size:.95rem}
.pill{display:inline-block;padding:.05rem .5rem;border-radius:10px;font-size:.8rem;background:#e8ebf0;font-weight:600}
.pill.direct{background:#d4edda}.pill.derivable{background:#e2f0d9}.pill.conditional{background:#fff3cd}
.pill.application_only{background:#f8e1d0}.pill.unavailable{background:#f5d0d0}.pill.not_applicable{background:#e2e3e5}
details{margin-top:.4rem}summary{cursor:pointer;color:#1f5fbf}dl{margin:.3rem 0}dt{font-weight:600;font-size:.8rem;margin-top:.3rem}dd{margin:0;white-space:pre-wrap}
ul{margin:.3rem 0;padding-left:1.1rem;word-break:break-all}
.decision{margin-top:1rem;background:#fff;border:1px solid #d8dce3;border-radius:6px;padding:.8rem}.decision h3{margin:0 0 .5rem}
.choices{display:flex;gap:.5rem;flex-wrap:wrap;margin-bottom:.5rem}.fields{display:grid;grid-template-columns:1fr 1fr;gap:.5rem}
label{display:grid;gap:.15rem;font-size:.85rem}textarea{min-height:5rem}.actions{display:flex;gap:.6rem;align-items:center;margin-top:.5rem}
.status{color:#1d7a3a}.rubric pre{white-space:pre-wrap;background:#fff;border:1px solid #d8dce3;padding:.7rem;border-radius:6px}
.empty{color:#5a6474}
</style></head><body>
<header><div><h1>__TITLE__</h1><p id="count"></p></div>
<div class="actions"><button id="exportMerged">Export merged CSV</button><button id="exportSheet">Export coding sheet</button>
<button id="backup">Back up decisions</button><button id="restore">Import decisions</button>
<input id="file" type="file" accept=".json,application/json" hidden></div></header>
<main><aside aria-label="Queue"><div class="filters"><strong id="progressText"></strong><progress id="progress"></progress>
<label>Search<input id="search" type="search" placeholder="Platform, attribute, or ID"></label>
<label>Platform<select id="platform"><option value="">All platforms</option></select></label>
<label id="scopeLabel">Rows<select id="scope"><option value="agreed">Codings agree</option><option value="disagreed">Codings differ</option><option value="">All rows</option></select></label>
<label>Status<select id="status"><option value="">All</option><option value="open">Not yet done</option><option value="closed">Done</option></select></label>
<div class="meta" id="matches"></div></div><div class="list" id="list"></div></aside>
<section class="workspace" aria-label="Detail"><div id="detail"></div>
<details class="rubric"><summary>Full coding rubric</summary><pre id="rubric"></pre></details>
<p id="alert" class="status" role="status" aria-live="polite"></p></section></main>
<script id="data" type="application/json">__DATA__</script>
<script>
'use strict';
const data=JSON.parse(document.getElementById('data').textContent);
const MODE=data.mode, L=data.labels;
const names={direct:'Direct',derivable:'Derivable',conditional:'Conditional',application_only:'Application only',unavailable:'Unavailable',not_applicable:'Not applicable'};
const get=id=>document.getElementById(id);
const agreed=r=>r.sides.every(s=>s.rating===r.sides[0].rating);
const pool=MODE==='adjudicate'?data.rows.filter(r=>!agreed(r)):data.rows;
const byId=new Map(data.rows.map(r=>[r.id,r]));
const key='coding-review:'+data.id+':'+MODE;
function make(t,x,c){const n=document.createElement(t);if(x!==undefined)n.textContent=x;if(c)n.className=c;return n;}
function btn(x,h,type='button'){const b=make('button',x);b.type=type;if(h)b.addEventListener('click',h);return b;}
function baseRating(r){return r.prior?r.prior.rating:(agreed(r)?r.sides[0].rating:'');}
function validate(s){
  if(!s||s.dataset!==data.id||s.mode!==MODE||!Array.isArray(s.decisions))throw Error('This backup belongs to a different dataset or mode.');
  const m=new Map();
  for(const e of s.decisions){
    const r=byId.get(e&&e.id);
    if(!r||!Object.hasOwn(names,e.rating)||typeof e.reason!=='string'||typeof e.rule!=='string'||typeof e.evidence!=='string'||typeof e.updated!=='string'||m.has(e.id))throw Error('The backup contains an invalid decision.');
    if(MODE==='adjudicate'&&!['side0','side1','custom'].includes(e.choice))throw Error('Invalid choice in backup.');
    if(MODE==='review'&&!['confirm','change'].includes(e.choice))throw Error('Invalid action in backup.');
    if(MODE==='review'&&e.choice==='confirm'&&e.rating!==baseRating(r))throw Error('A confirmation does not match the current rating.');
    if((e.choice!=='confirm')&&!e.reason.trim())throw Error('A decision without a rationale.');
    m.set(e.id,e);
  }
  return m;
}
let decisions=new Map(),storage=true;const drafts=new Map();let visible=[],selected=null;
function announce(t){get('alert').textContent=t;}
try{const s=localStorage.getItem(key);if(s)decisions=validate(JSON.parse(s));}
catch{storage=false;announce('Browser storage is unavailable or unreadable. Back up your decisions before closing this page.');}
function snapshot(){return {dataset:data.id,mode:MODE,decisions:[...decisions.values()]};}
function persist(){if(!storage)return false;try{localStorage.setItem(key,JSON.stringify(snapshot()));return true;}catch{storage=false;return false;}}
function done(r){return decisions.has(r.id)||(MODE==='adjudicate'&&!!r.prior);}
function updateQueue(pref=selected){
  const q=get('search').value.toLowerCase().trim(),p=get('platform').value,st=get('status').value,sc=MODE==='review'?get('scope').value:'';
  visible=pool.filter(r=>(!p||r.platform===p)&&(!sc||(sc==='agreed')===agreed(r))&&(!st||(st==='closed')===done(r))
    &&(!q||q.split(/\\s+/).every(w=>[r.platform,r.id,r.attribute,r.category].join(' ').toLowerCase().includes(w))));
  selected=visible.some(r=>r.id===pref)?pref:visible[0]?.id??null;render();
}
function render(){
  const scope=MODE==='review'&&get('scope').value?pool.filter(r=>(get('scope').value==='agreed')===agreed(r)):pool;
  const n=scope.filter(done).length;
  get('progress').max=scope.length;get('progress').value=n;get('progressText').textContent=n+' of '+scope.length+' done';
  get('matches').textContent=visible.length+' matching rows';
  const list=get('list');list.replaceChildren();
  for(const r of visible){
    const b=btn(r.platform+' · '+r.attrId,()=>{selected=r.id;render();get('detailTitle')?.focus();});
    if(r.id===selected)b.setAttribute('aria-current','true');
    const d=decisions.get(r.id);
    const tag=d?(MODE==='review'?(d.choice==='confirm'?' · Confirmed':' · Changed'):' · Decided'):(MODE==='adjudicate'&&r.prior?' · Decided earlier':'');
    b.append(make('span',r.attribute+tag,(d||r.prior)?'done':''));list.append(b);
  }
  list.querySelector('[aria-current=true]')?.scrollIntoView({block:'nearest'});
  renderDetail(byId.get(selected));
}
function sources(links){const ul=make('ul');for(const e of String(links||'').split(/\\s*\\|\\s*/).filter(Boolean)){const li=make('li');const m=e.match(/^https?:\\/\\/\\S+/i);
  if(m){const a=make('a',e);a.href=m[0];a.target='_blank';a.rel='noopener noreferrer';li.append(a);}else li.textContent=e;ul.append(li);}return ul;}
function disclosure(t,c){const d=make('details');d.append(make('summary',t),c);return d;}
function dl(o){const d=make('dl');for(const [k,v] of Object.entries(o))if(v)d.append(make('dt',k),make('dd',v));return d;}
function card(title,s){const c=make('article',undefined,'card');c.append(make('h3',title),make('span',names[s.rating],'pill '+s.rating));
  if(s.note)c.append(make('p',s.note));if(s.links)c.append(disclosure('Evidence links',sources(s.links)));if(s.interface)c.append(disclosure('Interface and version',make('p',s.interface)));return c;}
function renderDetail(r){
  const d=get('detail');d.replaceChildren();
  if(!r){d.append(make('p','No rows match the current filters.','empty'));return;}
  const i=visible.indexOf(r),top=make('div',undefined,'topline'),nav=make('div',undefined,'navigation');
  const prev=btn('Previous',()=>{selected=visible[i-1].id;render();get('detailTitle').focus();}),next=btn('Next',()=>{selected=visible[i+1].id;render();get('detailTitle').focus();});
  prev.disabled=i===0;next.disabled=i===visible.length-1;nav.append(prev,make('span',(i+1)+' / '+visible.length,'meta'),next);
  top.append(make('span',r.platform+' · '+r.category+' · '+r.attrId,'meta'),nav);
  const h=make('h2',r.attribute);h.id='detailTitle';h.tabIndex=-1;
  d.append(top,h,make('p',r.definition,'definition'));
  if(MODE==='review'){const p=make('p',undefined,'current');p.append('Current final rating: ',make('span',names[baseRating(r)],'pill '+baseRating(r)),
    make('span',r.prior?'  (decided earlier'+(r.prior.reason?': '+r.prior.reason:'')+')':'  (both codings agree)','meta'));d.append(p);}
  const cols=make('div',undefined,'columns');r.sides.forEach((s,k)=>cols.append(card(L[k],s)));d.append(cols);
  if(Object.keys(r.pack).length)d.append(disclosure('Evidence pack',dl(r.pack)));
  d.append(MODE==='review'?reviewForm(r):adjudicateForm(r));
}
function fieldSet(prior){
  const rating=make('select'),ph=make('option','Choose a rating');ph.value='';rating.append(ph);
  for(const [v,n] of Object.entries(names)){const o=make('option',n);o.value=v;rating.append(o);}
  const rule=make('input'),reason=make('textarea'),evidence=make('input');
  rule.placeholder='e.g. C-16';evidence.placeholder='https://…';reason.placeholder='Why the rating follows from the evidence and the rubric.';
  rating.value=prior.rating??'';rule.value=prior.rule??'';reason.value=prior.reason??'';evidence.value=prior.evidence??'';
  return {rating,rule,reason,evidence};
}
function label(t,n){const l=make('label',t);l.append(n);return l;}
function save(r,f,choice,needReason){
  if(!f.rating.value){f.rating.setCustomValidity('Choose a rating.');f.rating.reportValidity();return;}
  if(needReason&&!f.reason.value.trim()){f.reason.setCustomValidity('Enter a rationale.');f.reason.reportValidity();return;}
  const src=f.evidence.value.trim();
  if(src&&!/^https?:\\/\\/\\S+$/i.test(src)){f.evidence.setCustomValidity('Use an http or https URL.');f.evidence.reportValidity();return;}
  decisions.set(r.id,{id:r.id,rating:f.rating.value,choice,reason:f.reason.value.trim(),rule:f.rule.value.trim(),evidence:src,updated:new Date().toISOString()});
  drafts.delete(r.id);const ok=persist();
  const advance=MODE==='review'||get('status').value==='open';
  updateQueue(advance?(visible[visible.indexOf(r)+1]?.id??r.id):r.id);
  announce(ok?'Saved '+r.platform+' '+r.attrId+'.':'Recorded for this session only. Back up before closing.');
}
function adjudicateForm(r){
  const panel=make('section',undefined,'decision');panel.append(make('h3','Your decision'));
  const prior=drafts.get(r.id)??decisions.get(r.id)??(r.prior?{...r.prior,choice:r.prior.choice==='first'?'side0':r.prior.choice==='second'?'side1':'custom'}:{});
  const f=fieldSet(prior);let choice=prior.choice??'custom';
  const bs=r.sides.map((s,k)=>btn('Use '+L[k]+' rating',()=>{choice='side'+k;f.rating.value=s.rating;mark();f.reason.focus();}));
  function mark(){bs.forEach((b,k)=>b.setAttribute('aria-pressed',String(choice==='side'+k)));drafts.set(r.id,{rating:f.rating.value,rule:f.rule.value,reason:f.reason.value,evidence:f.evidence.value,choice});}
  f.rating.addEventListener('change',()=>{choice='custom';f.rating.setCustomValidity('');mark();});
  for(const x of [f.rule,f.reason,f.evidence])x.addEventListener('input',()=>{x.setCustomValidity('');mark();});
  bs.forEach((b,k)=>b.setAttribute('aria-pressed',String(choice==='side'+k)));
  const form=make('form'),c=make('div',undefined,'choices'),fl=make('div',undefined,'fields');c.append(...bs);
  fl.append(label('Final rating',f.rating),label('Rubric clause',f.rule));
  const sv=btn('Save decision',null,'submit');sv.className='primary';const row=make('div',undefined,'actions');row.append(sv);
  form.append(c,fl,label('Rationale',f.reason),label('Additional evidence URL (optional)',f.evidence),row);
  form.addEventListener('submit',e=>{e.preventDefault();save(r,f,choice,true);});panel.append(form);return panel;
}
function reviewForm(r){
  const panel=make('section',undefined,'decision');panel.append(make('h3','Your review'));
  const prior=drafts.get(r.id)??decisions.get(r.id)??{};const f=fieldSet({...prior,rating:prior.choice==='change'?prior.rating:''});
  const base=baseRating(r);
  const confirm=btn('Confirm '+names[base],()=>{f.rating.value=base;save(r,f,'confirm',false);});confirm.className='primary';
  const change=btn('Change rating',null,'submit');
  const st=make('p',decisions.has(r.id)?(decisions.get(r.id).choice==='confirm'?'Confirmed.':'Changed to '+names[decisions.get(r.id).rating]+'.'):'','status');
  for(const x of [f.rule,f.reason,f.evidence,f.rating])x.addEventListener('input',()=>{x.setCustomValidity('');drafts.set(r.id,{rating:f.rating.value,rule:f.rule.value,reason:f.reason.value,evidence:f.evidence.value,choice:'change'});});
  const form=make('form'),fl=make('div',undefined,'fields');fl.append(label('New rating',f.rating),label('Rubric clause',f.rule));
  const row=make('div',undefined,'actions');row.append(change,st);
  form.append(fl,label('Rationale (required when changing; optional note when confirming)',f.reason),label('Additional evidence URL (optional)',f.evidence),row);
  form.addEventListener('submit',e=>{e.preventDefault();
    if(f.rating.value===base){f.rating.setCustomValidity('Choose a different rating, or use Confirm.');f.rating.reportValidity();return;}
    save(r,f,'change',true);});
  const c=make('div',undefined,'choices');c.append(confirm);panel.append(c,form);return panel;
}
function download(name,text,type){const u=URL.createObjectURL(new Blob([text],{type}));const a=make('a');a.href=u;a.download=name;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(u),2000);}
function cell(v){const t=String(v??'');return '"'+(/^[\\s\\uFEFF]*[=+@-]|^[\\t\\r\\n]/.test(t)?"'":'')+t.replaceAll('"','""')+'"';}
function csvText(rows){return '\\uFEFF'+rows.map(r=>r.map(cell).join(',')).join('\\r\\n');}
function outcome(r){
  const d=decisions.get(r.id);
  if(MODE==='adjudicate'){
    if(agreed(r))return {status:'agreement',rating:r.sides[0].rating,source:'both'};
    const x=d??(r.prior?{...r.prior}:null);
    if(!x)return {status:'unresolved',rating:''};
    const src=d?(d.choice==='side0'?'first':d.choice==='side1'?'second':'custom'):r.prior.choice;
    return {status:'decided',rating:x.rating,source:src,reason:x.reason,rule:x.rule,evidence:x.evidence,at:x.updated};
  }
  const base=baseRating(r),earlier=r.prior?'decided':'agreement';
  if(!d)return {status:earlier+', not reviewed',rating:base,source:r.prior?r.prior.choice:'both',reason:r.prior?.reason,rule:r.prior?.rule,evidence:r.prior?.evidence,at:r.prior?.updated};
  return {status:earlier+', '+(d.choice==='confirm'?'confirmed':'changed'),rating:d.rating,source:d.choice==='confirm'?(r.prior?r.prior.choice:'both'):'review',
    initial:base,reason:d.reason||(r.prior?.reason??''),rule:d.rule||(r.prior?.rule??''),evidence:d.evidence||(r.prior?.evidence??''),at:d.updated};
}
get('exportMerged').addEventListener('click',()=>{
  const head=['platform','attribute_id','category','attribute','definition','review_status','final_rating','decision_source','initial_final_rating','rationale','rubric_clause','decision_evidence_url','decided_at'];
  L.forEach((l,k)=>{const p='side'+(k+1)+'_';head.push(p+'label',p+'rating',p+'note',p+'interface',p+'evidence_url');});
  const rows=data.rows.map(r=>{const o=outcome(r);const v=[r.platform,r.attrId,r.category,r.attribute,r.definition,o.status,o.rating,o.source,o.initial,o.reason,o.rule,o.evidence,o.at];
    r.sides.forEach((s,k)=>v.push(L[k],s.rating,s.note,s.interface,s.links));return v;});
  download(data.fileStem+'-merged.csv',csvText([head,...rows]),'text/csv;charset=utf-8');announce('Exported '+rows.length+' rows.');
});
get('exportSheet').addEventListener('click',()=>{
  const head=data.templateCols,miss=[];
  const rows=data.rows.map(r=>{const o=outcome(r);if(!o.rating)miss.push(r.id);const t=r.template;
    const links=o.evidence||r.sides.map(s=>s.links).find(Boolean)||'';const iface=r.sides.map(s=>s.interface).find(Boolean)||'';
    const note=(o.reason?o.reason:(r.sides[0].rating===o.rating?r.sides[0].note:r.sides.find(s=>s.rating===o.rating)?.note))||'';
    return head.map(c=>c==='coder'?data.coder:c==='rating'?o.rating:c==='evidence_url'?links:c==='interface_and_version'?iface:c==='note'?note:t[c]);});
  download(data.fileStem+'-coding-sheet.csv',csvText([head,...rows]),'text/csv;charset=utf-8');
  announce('Exported the coding sheet'+(miss.length?'; '+miss.length+' rows still have no rating.':'.'));
});
get('backup').addEventListener('click',()=>download(data.fileStem+'-decisions.json',JSON.stringify(snapshot(),null,2),'application/json'));
get('restore').addEventListener('click',()=>get('file').click());
get('file').addEventListener('change',async e=>{const file=e.target.files[0];if(!file)return;
  try{const imp=validate(JSON.parse(await file.text()));let a=0,k=0;for(const [id,d] of imp){if(decisions.has(id)||drafts.has(id)){k++;continue;}decisions.set(id,d);a++;}
    const ok=persist();updateQueue();announce('Imported '+a+' decisions; kept '+k+' existing decisions or drafts.'+(ok?'':' Back up before closing.'));}
  catch(err){announce('Import failed. '+err.message);}finally{e.target.value='';}});
for(const p of new Set(data.rows.map(r=>r.platform))){const o=make('option',p);o.value=p;get('platform').append(o);}
if(MODE!=='review')get('scopeLabel').hidden=true;else get('scope').value=data.defaultScope;
const nd=data.rows.filter(r=>!agreed(r)).length;
get('count').textContent=(MODE==='review'?'Review':'Adjudication')+' · '+L.join(' vs ')+' · '+data.rows.length+' rows, '+nd+' differ · cutoff '+data.cutoff;
get('rubric').textContent=data.rubric;
for(const id of ['search','platform','status','scope'])get(id).addEventListener(id==='search'?'input':'change',()=>updateQueue());
updateQueue();
</script></body></html>
"""


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("mode", choices=["adjudicate", "review"])
    ap.add_argument(
        "--side",
        nargs=2,
        action="append",
        metavar=("SHEET", "LABEL"),
        required=True,
        help="coding sheet or merged.csv#prefix, and its label (give twice)",
    )
    ap.add_argument("--rubric", default=str(HERE / "rubric.md"))
    ap.add_argument("--pack", help="workbook with pack_* columns in its Coding sheet")
    ap.add_argument("--prior", help="merged CSV whose decided rows are preloaded")
    ap.add_argument("--coder", default="", help="value for the coder column of the exported sheet")
    ap.add_argument(
        "--scope",
        default="agreed",
        choices=["agreed", "disagreed", "all"],
        help="review mode: rows shown first",
    )
    ap.add_argument("--title", default="Coding review")
    ap.add_argument("--cutoff", default="2026-07-19")
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    if len(a.side) != 2:
        ap.error("give --side exactly twice")
    sides = [(spec, load_side(spec)) for spec, _ in a.side]
    rows = build_rows(sides, load_pack(a.pack), load_prior(a.prior))
    payload = {
        "mode": a.mode,
        "labels": [lab for _, lab in a.side],
        "rows": rows,
        "rubric": Path(a.rubric).read_text(encoding="utf-8"),
        "cutoff": a.cutoff,
        "coder": a.coder,
        "templateCols": TEMPLATE_COLS,
        "defaultScope": "" if a.scope == "all" else a.scope,
        "fileStem": Path(a.out).stem,
    }
    digest = hashlib.sha256(
        json.dumps([[r["id"], [s["rating"] for s in r["sides"]]] for r in rows]).encode()
    ).hexdigest()
    payload["id"] = digest[:20]
    blob = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    html = PAGE.replace("__TITLE__", a.title.replace("<", "&lt;")).replace("__DATA__", blob)
    Path(a.out).write_text(html, encoding="utf-8")
    differ = sum(1 for r in rows if len({s["rating"] for s in r["sides"]}) > 1)
    print(
        f"written: {a.out} ({a.mode}; {len(rows)} rows, {differ} differ, "
        f"{sum(1 for r in rows if r['prior'])} prior decisions)"
    )


if __name__ == "__main__":
    main()
