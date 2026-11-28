import sys,re,base64,os
dist,out=sys.argv[1],sys.argv[2]
h=open(os.path.join(dist,'index.html'),encoding='utf-8').read()
def css(m):
    return '<style>'+open(os.path.join(dist,m.group(1).lstrip('/')),encoding='utf-8').read()+'</style>'
h=re.sub(r'<link[^>]*href=(/_astro/[^ >]+\.css)[^>]*>',css,h)
def js(m):
    code=open(os.path.join(dist,m.group(1)),encoding='utf-8').read().replace('</script','<\\/script')
    return '<script>'+code+'</script>'
h=re.sub(r'<script[^>]*src=(js/[^ >]+\.js)[^>]*></script>',js,h)
def img(m):
    data=base64.b64encode(open(os.path.join(dist,m.group(1)),'rb').read()).decode()
    return 'src="data:image/jpeg;base64,'+data+'"'
h=re.sub(r'src=(img/[^ >]+\.jpg)',img,h)
fav=base64.b64encode(open(os.path.join(dist,'favicon.svg'),'rb').read()).decode()
h=h.replace('href=/favicon.svg','href="data:image/svg+xml;base64,'+fav+'"')
left=[x for x in re.findall(r'(?:src|href)=["]?(/[^"\s>]+|img/[^"\s>]+|js/[^"\s>]+)',h) if not x.startswith('//')]
open(out,'w',encoding='utf-8').write(h)
print(len(h)//1024,'KB · referencias locales sin resolver:',left)
