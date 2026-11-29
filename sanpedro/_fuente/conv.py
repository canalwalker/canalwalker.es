import re,html,json,sys
def load(f):
    b=open(f,'rb').read()
    try: return b.decode('utf-8')
    except: return b.decode('latin-1')
def blocks(f):
    s=load(f); body=re.search(r'(?is)<body.*?>(.*)</body>',s).group(1)
    body=re.sub(r'(?is)<(script|style).*?</\1>','',body)
    # marca de énfasis fuerte
    body=re.sub(r'(?i)<br\s*/?>\s*(<br\s*/?>\s*)+','\n\n',body)
    body=re.sub(r'(?i)</?(p|h\d|td|tr|div|center|table|tbody|li)\b[^>]*>','\n\n',body)
    body=re.sub(r'(?i)<br\s*/?>','\n',body)
    body=re.sub(r'(?i)<(/?)(i|em)\b[^>]*>',r'<\1i>',body)
    body=re.sub(r'(?i)<(?!/?i>)[^>]+>','',body)
    t=html.unescape(body).replace('\xa0',' ')
    out=[]
    for p in re.split(r'\n\s*\n',t):
        p=re.sub(r'[ \t]+',' ',p).strip(); p=re.sub(r'\s*\n\s*',' ',p)
        p=re.sub(r'<i>\s*</i>','',p).strip()
        if p and re.sub(r'<[^>]+>','',p).strip(): out.append(p)
    return out
if __name__=='__main__':
    for f in sys.argv[1:]:
        b=blocks(f); print('==',f,len(b))
        for x in b[:60]: print(' |',x[:110])
