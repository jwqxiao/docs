import re, json
L=open('draft.txt').read().split('\n')
ess=[('Agent land grab',430,530),('Jev',530,655),('Neolabs',655,750),('Two token economics',750,885),('The Claude Code leak',885,1015),('From stopwatches to systems of action',1015,1130),('OpenClaw',1130,1300),('Our predictions for 2026',1300,1456)]
PUB={'reuters.com':'Reuters','theverge.com':'The Verge','techfundingnews.com':'Tech Funding News','viktor.com':'Viktor','about.fb.com':'Meta','openai.com':'OpenAI','x.ai':'xAI','claude.com':'Anthropic','pbs.org':'PBS NewsHour','anthropic.com':'Anthropic','nasdaq.com':'Nasdaq','andybudd.com':'Andy Budd','lennysnewsletter.com':"Lenny's Newsletter",'review.firstround.com':'First Round Review','leoniscap.com':'Leonis Capital','colossus.com':'Colossus','vercel.com':'Vercel','typesafe.ai':'TypeSafe','firecrawl.dev':'Firecrawl','wired.com':'Wired','techcrunch.com':'TechCrunch','businessinsider.com':'Business Insider','news.crunchbase.com':'Crunchbase News','wsj.com':'The Wall Street Journal','news.sap.com':'SAP','federalreservehistory.org':'Federal Reserve History','latimes.com':'Los Angeles Times','forbes.com':'Forbes','inc.com':'Inc.','thestreet.com':'TheStreet','x.com':'X','finops.org':'FinOps Foundation','finovate.com':'Finovate','cnbc.com':'CNBC','theaiinsider.tech':'The AI Insider','theinformation.com':'The Information','siliconangle.com':'SiliconANGLE','bloomberg.com':'Bloomberg','thetradenews.com':'The TRADE','cbsnews.com':'CBS News','bullseye.ac':'Bullseye','managedhealthcareexecutive.com':'Managed Healthcare Executive','leonisnewsletter.substack.com':'Leonis Capital newsletter','metr.org':'METR','en.wikipedia.org':'Wikipedia','support.claude.com':'Anthropic Help Center','steipete.me':'Peter Steinberger','docs.openclaw.ai':'OpenClaw docs','arxiv.org':'arXiv','platform.claude.com':'Anthropic','sderosiaux.medium.com':'Medium','whatllm.org':'WhatLLM','newsletter.semianalysis.com':'SemiAnalysis','poetiq.ai':'Poetiq','developers.googleblog.com':'Google for Developers','linuxfoundation.org':'Linux Foundation','mlq.ai':'MLQ.ai','mckinsey.com':'McKinsey','sacra.com':'Sacra'}
MON='January February March April May June July August September October November December'.split()
SKIP={'http://companion.ts/'}
out=[]
for name,a,b in ess:
    rows=[];n=0;notes={}
    for i in range(a-1,b-1):
        m=re.match(r'^\\\[(\d+)\\\]\s*(.*)',L[i])
        if m: notes[int(m.group(1))]=re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',m.group(2)).replace('\\','')
    for i in range(a-1,b-1):
        s=L[i]
        if re.match(r'^\\\[\d+\\\]',s): continue
        if 'Diagram from X post' in s: continue
        for m in re.finditer(r'\[([^\]]+)\]\((https?://[^)]+)\)|\\\[(\d+)\\\]',s):
            n+=1
            if m.group(3):
                rows.append(dict(n=n,kind='note',old=int(m.group(3)),anchor='',text=notes.get(int(m.group(3)),'?'),line=i+1)); continue
            url=m.group(2).replace('\\','')
            if url in SKIP: n-=1; continue
            host=re.sub(r'^www\.|^it\.','',url.split('/')[2])
            pub=PUB.get(host,host)
            d=re.search(r'/(20\d\d)/(\d\d)/(\d\d)/',url)
            dm=re.search(r'/(20\d\d)/(\d\d)/',url)
            date=f'{MON[int(d.group(2))-1]} {int(d.group(3))}, {d.group(1)}' if d else (f'{MON[int(dm.group(2))-1]} {dm.group(1)}' if dm else '')
            anchor=re.sub(r'\*\*|\\','',m.group(1))
            rows.append(dict(n=n,kind='link',anchor=anchor,pub=pub,date=date,url=url,line=i+1))
    out.append(dict(essay=name,rows=rows))
json.dump(out,open('links.json','w'),indent=1)
for e in out:
    print('==',e['essay'])
    for r in e['rows']:
        print(r['n'], r['kind'], r.get('old',''), r.get('pub',''), '|', r.get('date',''), '|', r['anchor'][:50], '|', r.get('url','')[8:80] if r['kind']=='link' else r['text'][:60])
