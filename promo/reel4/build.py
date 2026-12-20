import re
s=open('src.html').read()
def clean(p,cls):
    t=open(p).read()
    t=re.sub(r'<metadata>.*?</metadata>','',t,flags=re.S);t=re.sub(r'<title>.*?</title>','',t)
    return re.sub(r'width="\d+" height="\d+"',f'class="{cls}" aria-hidden="true"',t,count=1)
s=s.replace('%%WORDMARK%%',clean('wordmark.svg','wmk')).replace('%%MMARK%%',clean('/mnt/project-files/brand/logo/mattmabin-m-white.svg','mm'))
open('index.html','w').write(s);print('ok')
