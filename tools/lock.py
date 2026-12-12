#!/usr/bin/env python3
"""Encrypt case studies into portfolio.html.
Usage: python3 lock.py "your password"
Put each project's HTML in case-studies/01.html … 05.html (optional; placeholders are used if missing).
Reads portfolio.src.html (with the /*VAULT*/{}/*END*/ marker) and writes portfolio.html."""
import sys,os,json,base64,re
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
pw=sys.argv[1].encode(); IT=250000
T={'01':'Ortho Rev Design System','02':'Ortho Rev Intra-op – Revision GUI','03':'Ortho Rev Management Tool','04':'Quantino X GUI Revamp','05':'Health Dashboard – EHR & Mobile App'}
b=lambda x:base64.b64encode(x).decode()
vault={}
for k,t in T.items():
    f=f'case-studies/{k}.html'
    html=open(f).read() if os.path.exists(f) else f'<h2>{t}</h2><p class="sub">Case study</p><h3>Problem</h3><p>To be added.</p><h3>Role</h3><p>To be added.</p><h3>Key decisions</h3><p>To be added.</p><h3>Outcome</h3><p>To be added.</p><p class="sub">Add case-studies/{k}.html and run lock.py to replace this page.</p>'
    salt,nonce=os.urandom(16),os.urandom(12)
    key=PBKDF2HMAC(hashes.SHA256(),32,salt,IT).derive(pw)
    vault[k]={'s':b(salt),'n':b(nonce),'i':IT,'c':b(AESGCM(key).encrypt(nonce,html.encode(),None))}
s=open(os.path.join(os.path.dirname(__file__),'portfolio.src.html')).read()
s=re.sub(r'/\*VAULT\*/.*?/\*END\*/','/*VAULT*/'+json.dumps(vault)+'/*END*/',s,count=1,flags=re.S)
open(os.path.join(os.path.dirname(__file__),'..','index.html'),'w').write(s);print('ok')
