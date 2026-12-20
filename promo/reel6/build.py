import re
s=open('src.html').read()
L='/mnt/project-files/brand/logo/'
def clean(p,cls):
    t=open(p).read()
    t=re.sub(r'<metadata>.*?</metadata>','',t,flags=re.S);t=re.sub(r'<title>.*?</title>','',t)
    return re.sub(r'width="\d+" height="\d+"',f'class="{cls}" aria-hidden="true"',t,count=1)
s=(s.replace('%%WORDMARK%%',clean('wordmark.svg','wmk')).replace('%%MMARK%%',clean(L+'mattmabin-m-white.svg','m1'))
    .replace('%%BADGE%%',clean(L+'mattmabin-badge-navy.svg','badge')).replace('%%MWHITE%%',clean(L+'mattmabin-m-white.svg','mm')))
open('index.html','w').write(s);print('ok')
