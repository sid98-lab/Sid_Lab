#!/usr/bin/env python3
"""Build portfolio.html from portfolio.src.html.
Puts each project's case study (case-studies/01.html ... 05.html) into the page.
A missing file gets a short placeholder page.
Stories: stories/<key>.html opens from a Lab card with story:<key>.  Usage: python3 build.py"""
import os,json,re
D=os.path.dirname(os.path.abspath(__file__))
T={'01':'Ortho Rev Design System','02':'Ortho Rev Intra-op – Revision GUI','03':'Ortho Rev Management Tool','04':'Quantino X','05':'Health Dashboard – EHR & Mobile App'}
cases={}
for k,t in T.items():
    f=os.path.join(D,'case-studies',k+'.html')
    cases[k]=open(f,encoding='utf-8').read() if os.path.exists(f) else f'<article class="cs"><h2 class="cs-t">{t}</h2><div class="media cs-hero"><span>Case study coming soon</span></div></article>'
src=open(os.path.join(D,'portfolio.src.html'),encoding='utf-8').read()
data=json.dumps(cases,ensure_ascii=False).replace('</','<\\/')
out=re.sub(r'/\*CASES\*/.*?/\*END\*/',lambda m:'/*CASES*/'+data+'/*END*/',src,count=1,flags=re.S)
# stories: every stories/<key>.html becomes STORIES[key]
stories={}
for sub in ('stories','docs'):
    sd=os.path.join(D,sub)
    if os.path.isdir(sd):
        for f in sorted(os.listdir(sd)):
            if f.endswith('.html'):stories[f[:-5]]=open(os.path.join(sd,f),encoding='utf-8').read()
sdata=json.dumps(stories,ensure_ascii=False).replace('</','<\\/')
out=re.sub(r'/\*STORIES\*/.*?/\*END\*/',lambda m:'/*STORIES*/'+sdata+'/*END*/',out,count=1,flags=re.S)
open(os.path.join(D,'..','index.html'),'w',encoding='utf-8').write(out);print('ok')
