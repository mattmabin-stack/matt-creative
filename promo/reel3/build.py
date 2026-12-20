import re
s=open('src.html').read()
wm=open('wordmark.svg').read()
wm=re.sub(r'<title>.*?</title>','',wm)
wm=wm.replace('width="1200" height="195"','class="wm" aria-hidden="true"')
s=s.replace('%%WORDMARK%%',wm).replace('%%WORDMARK2%%',wm)
open('index.html','w').write(s)
print('ok',len(s))
