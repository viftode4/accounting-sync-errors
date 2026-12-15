"""Generate the standalone Xero example from the offline worksheet."""
from pathlib import Path
src=Path('batch.html').read_text()
def replace(old,new):
 global src
 assert src.count(old)==1,old
 src=src.replace(old,new)
replace('Group sync errors · IfToDo','Xero payment check · IfToDo')
replace('<h1>Group sync errors</h1>', '''<h1>Did the right invoice get paid?</h1>
<p>Two invoices each show 90 paid and zero due. The bank shows 180. Swap the payment references and every total still agrees.</p>
<article>
<h2>Compare payment links</h2>
<p>Use two lists for the same organisation, currency and cutoff. Paste two columns from a spreadsheet, payment reference first and invoice reference second. Use the same aliases on both sides. One invoice per payment only.</p>
<label for="left">Expected links</label><textarea rows="2" id="left" spellcheck="false" autocomplete="off"></textarea>
<label for="right">Recorded links</label><textarea rows="2" id="right" spellcheck="false" autocomplete="off"></textarea>
<nav><button id="compare">Compare links</button><button id="swap">Try swapped payments</button><button id="wipe">Clear links</button></nav>
<p id="outcome" role="status"></p>
<div id="nextcheck" hidden>
<p>Compare the customer’s payment instructions with the invoice in the export and the ledger. Check which link changed before recording another receipt.</p>
<p><a target="_blank" rel="noopener noreferrer" href="https://challenge.iftodo.ai/xero-link-review.html">See a sample finding and the optional €49 review for one sale</a></p>
</div>
<small>Checks references only. Split payments, amounts, dates and credits need separate review. A difference alone cannot tell you which record to change.</small>
</article>
<h2>Which Xero update failed?</h2>''')
replace('<option>Xero</option>','<option selected>Xero</option>')
replace('href="sync-errors.html" download="sync-errors.html"','href="https://github.com/viftode4/accounting-sync-errors/releases/download/v1.2.1/xero-links.html"')
replace("const sample=rows.filter", """if(source.value==='Xero'){
  field.value=['This document cannot be edited as it has a payment or credit note allocated to it','Payment amount exceeds the amount outstanding on this document','Invoice not of valid status for modification'].join('\\n')
  group()
  return
 }
 const sample=rows.filter""")
replace('</script>',r"""const left=get('left'),right=get('right'),outcome=get('outcome')
function list(text){
 const m=new Map()
 for(const line of text.split(/\r?\n/)){
  if(!line.trim())continue
  const pair=line.split('\t').map(s=>s.trim())
  if(pair.length!==2||pair.some(s=>!s)||m.has(pair[0]))return null
  m.set(...pair)
 }
 return m.size?m:null
}
const nextcheck=get('nextcheck')
function resetLinks(){outcome.textContent='';nextcheck.hidden=true}
function compare(){
 resetLinks()
 const a=list(left.value),b=list(right.value)
 if(!a||!b){outcome.textContent='Use two tab-separated columns in each box. Include each payment once and omit headers.';return}
 const changed=[],missing=[],extra=[]
 for(const [id,invoice] of a){
  if(!b.has(id))missing.push(id)
  else if(b.get(id)!==invoice)changed.push(id+' expected '+invoice+', recorded '+b.get(id))
 }
 for(const id of b.keys())if(!a.has(id))extra.push(id)
 nextcheck.hidden=!(changed.length||missing.length||extra.length)
 const summary=['Changed '+changed.length,'Missing '+missing.length,'Extra '+extra.length]
 outcome.textContent=summary.join(' · ')+'. '+[...changed,...missing.map(s=>'Missing '+s),...extra.map(s=>'Extra '+s)].slice(0,20).join('. ')+(changed.length+missing.length+extra.length>20?' (first 20 shown)':'')
}
function demo(){
 left.value='P1\tINV-A\nP2\tINV-B'
 right.value='P1\tINV-B\nP2\tINV-A'
 compare()
 nextcheck.hidden=true
}
get('compare').onclick=compare
get('swap').onclick=()=>{if(!(left.value||right.value)||confirm('Replace both lists with the example?'))demo()}
get('wipe').onclick=()=>{left.value=right.value='';resetLinks();left.focus()}
left.oninput=right.oninput=resetLinks
outcome.style.overflowWrap='anywhere'
if(!left.value&&!right.value)demo()
</script>""")
nav=next(l for l in src.splitlines() if l.startswith('<p id="online"'))
replace(nav,'')
replace('<article>',nav+'\n<small>Use aliases only. Everything you paste stays in this tab. Guide links open online.</small>\n<article>')
replace('<article>',Path('candidates.html').read_text()+'<article id="direct">')
Path('xero-links.html').write_text(src)
