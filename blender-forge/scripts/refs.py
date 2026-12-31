"""Public reference finder. Python 3.9+. No credentials, no remote scripts."""
import argparse, html, json, re, sys, time
from pathlib import Path
from urllib.parse import urlencode,urlsplit
from urllib.request import Request,build_opener,HTTPRedirectHandler

UA='BlenderForge/2.0 (https://github.com/ximbica12/ximbica12.github.io/tree/muse-blender-forge)'
class StopRedirects(HTTPRedirectHandler):
    def redirect_request(self,*args):
        return None

def fetch(url):
    p=urlsplit(url)
    if p.scheme!='https' or p.netloc not in {'commons.wikimedia.org','upload.wikimedia.org','thumb.wikimedia.org','api.openverse.org'}:
        raise ValueError('External host skipped')
    with build_opener(StopRedirects).open(Request(url,headers={'User-Agent':UA}),timeout=10) as r:
        data=r.read(3000001)
        if len(data)>3000000:
            raise ValueError('Size limit')
        return data

def clean(s):
    return html.unescape(re.sub('<[^>]*>','',str(s or '')))[:400]

def search(source,q,n):
    if source=='commons':
        url='https://commons.wikimedia.org/w/api.php?'+urlencode(dict(action='query',format='json',
            generator='search',gsrsearch=q+' filetype:bitmap',gsrnamespace=6,gsrlimit=n,
            prop='imageinfo',iiprop='url|extmetadata',iiurlwidth=500,
            iiextmetadatafilter='LicenseShortName|LicenseUrl|Artist'))
        raw=json.loads(fetch(url))
        if raw.get('error'):
            raise ValueError(str(raw['error'].get('code')))
        for page in raw.get('query',{}).get('pages',{}).values():
            item=page['imageinfo'][0]
            meta=item.get('extmetadata',{})
            def field(k):
                return clean(meta.get(k,{}).get('value'))
            yield dict(title=clean(page['title']),author=field('Artist'),license=field('LicenseShortName'),
                       terms=field('LicenseUrl'),page=item['descriptionurl'],thumb=item.get('thumburl'))
    else:
        url='https://api.openverse.org/v1/images/?'+urlencode(dict(q=q,page_size=n,mature='false'))
        for item in json.loads(fetch(url))['results']:
            yield dict(title=clean(item.get('title')),author=clean(item.get('creator')),
                       license=clean(item.get('license')),terms=item.get('license_url'),
                       page=item.get('foreign_landing_url'),thumb=item.get('thumbnail'))

def build(args):
    out=Path(args.output)
    out.mkdir(parents=True,exist_ok=False)
    rows=[]
    errors=[]
    for src in (['commons','openverse'] if args.source=='both' else [args.source]):
        try:
            for row in search(src,args.query,args.limit):
                if not row['page'] or urlsplit(row['page']).scheme!='https' or any(r['page']==row['page'] for r in rows):
                    continue
                row.update(source=src,local=None)
                rows.append(row)
                if args.metadata or not row['thumb']:
                    continue
                try:
                    time.sleep(1)
                    data=fetch(row['thumb'])
                    suffix='jpg' if data.startswith(b'\xff\xd8\xff') else 'png' if data.startswith(b'\x89PNG\r\n\x1a\n') else None
                    if suffix:
                        name=f'{len(rows):02d}.{suffix}'
                        (out/name).write_bytes(data)
                        row['local']=name
                except (OSError,ValueError) as e:
                    errors.append(f'{src} preview {len(rows)}: {e}')
                    if getattr(e,'code',None)==429:
                        break
        except (OSError,ValueError,KeyError,IndexError,TypeError) as e:
            errors.append(f'{src}: {e}')
    (out/'sources.json').write_text(json.dumps(dict(query=args.query,results=rows,errors=errors),ensure_ascii=False,indent=2),encoding='utf8')
    esc=html.escape
    with (out/'index.html').open('x',encoding='utf8') as f:
        f.write("""<!doctype html><meta charset=utf-8><meta name=referrer content=no-referrer>
        <title>Forge | Referências</title><style>body{background:#16222a;color:#eee;font:16px system-ui;margin:4%}
        main{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:20px}
        article{background:#243744;padding:16px;overflow-wrap:anywhere}img{width:100%;height:220px;object-fit:contain}a{color:#8ce5d5}</style>""")
        f.write('<h1>'+esc(args.query)+'</h1><main>')
        for i,r in enumerate(rows,1):
            f.write('<article>')
            if r['local']:
                f.write('<img alt="" src="'+r['local']+'">')
            f.write(f'<p>{i:02} · {r["source"]}</p><a rel="noreferrer" href="{esc(r["page"])}">{esc(r["title"] or "Fonte")}</a>')
            f.write('<p>'+esc(r['author'] or 'Autor a verificar')+' · '+esc(r['license'] or 'Verificar licença')+'</p></article>')
        f.write('</main><pre>'+esc('\n'.join(errors))+'</pre>')
    print(len(rows),'sources,',sum(bool(r['local']) for r in rows),'images,',len(errors),'warnings')
    return 0 if rows else 2

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('query')
    p.add_argument('output')
    p.add_argument('--source',choices=['both','commons','openverse'],default='commons')
    p.add_argument('--limit',type=int,choices=range(1,9),default=4)
    p.add_argument('--metadata',action='store_true')
    sys.exit(build(p.parse_args()))
