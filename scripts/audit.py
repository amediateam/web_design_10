"""Read-only bounded public metadata audit; no source code is exported."""
import argparse, hashlib, json, re, time, urllib.request, urllib.error
from collections import deque
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit, urlunsplit
from urllib.robotparser import RobotFileParser

ORIGIN = 'https://www.gaidly.com'
HOST = 'www.gaidly.com'
SEEDS = ['/', '/about', '/blog', '/help', '/terms', '/privacy', '/eula',
         '/blog/introducing-events-on-gaidly', '/articles/troubleshooting']
LIMIT = 70
CAP = 8 * 1024 * 1024
AGENT = 'GaidlyRecoveryAudit/1.0'
def safe_url(base, value):
    try:
        u = urlsplit(urljoin(base, value))
        if u.scheme != 'https' or u.netloc != HOST or u.query: return None
        return urlunsplit((u.scheme,u.netloc,u.path or '/', '', ''))
    except ValueError: return None

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl): return None

class Links(HTMLParser):
    def __init__(self): super().__init__(); self.assets=[]; self.routes=[]
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=='script' and a.get('src'): self.assets.append(a['src'])
        if tag=='link' and a.get('href') and any(x in a.get('rel','').split() for x in ['modulepreload','preload','stylesheet']):
            self.assets.append(a['href'])
        if tag=='a' and a.get('href'): self.routes.append(a['href'])

def map_summary(body):
    try:
        data=json.loads(body)
        if not isinstance(data,dict) or data.get('version')!=3: return {'valid':False}
        sources=data.get('sources')
        sections=data.get('sections')
        if isinstance(sources,list) and isinstance(data.get('mappings'),str):
            contents=data.get('sourcesContent')
            return {'valid':True,'sources':len(sources),'embedded':sum(isinstance(x,str) for x in contents) if isinstance(contents,list) else 0}
        if isinstance(sections,list): return {'valid':True,'indexed_sections':len(sections)}
    except (ValueError,UnicodeError): pass
    return {'valid':False}

def audit():
    opener=urllib.request.build_opener(NoRedirect())
    report={'origin':ORIGIN,'records':[],'edges':[],'stop_reason':None,'method':'bounded metadata only; literal dependency candidates'}
    parser=RobotFileParser()
    calls=0
    def get(url,kind):
        nonlocal calls
        calls+=1
        rec={'url':url,'kind':kind};report['records'].append(rec)
        try:
            time.sleep(.6)
            with opener.open(urllib.request.Request(url,headers={'User-Agent':AGENT}),timeout=12) as resp:
                rec.update(status=resp.status,mime=resp.headers.get_content_type())
                body=resp.read(CAP+1)
                if len(body)>CAP: rec['error']='size cap';return None,{}
                rec.update(bytes=len(body),sha256=hashlib.sha256(body).hexdigest())
                return body,resp.headers
        except urllib.error.HTTPError as e:
            rec['status']=e.code
            if e.code in (401,403,429):report['stop_reason']='HTTP '+str(e.code)
            return None,{}
        except (OSError,ValueError) as e:
            rec['error']=type(e).__name__
            if kind=='robots': report['stop_reason']='robots unavailable'
            return None,{}
    robots,headers=get(ORIGIN+'/robots.txt','robots')
    if robots is not None: parser.parse(robots.decode('utf-8','replace').splitlines())
    elif report['records'][-1].get('status') not in (404,410): report['stop_reason']=report['stop_reason'] or 'robots not verified'
    else: parser.parse([])
    queue=deque((ORIGIN+p,'page',None) for p in SEEDS)
    seen=set()
    def enqueue(base,ref,kind):
        url=safe_url(base,ref)
        if not url:return
        if kind=='page' and not re.match(r'^/(?:$|about/?$|blog(?:/[\w-]+)?/?$|help/?$|articles/[\w-]+/?$|terms/?$|privacy/?$|eula/?$)',urlsplit(url).path):return
        report['edges'].append({'from':base,'to':url,'kind':kind})
        if url not in seen:queue.append((url,kind,base))
    while queue and calls<LIMIT and not report['stop_reason']:
        url,kind,_=queue.popleft()
        if url in seen:continue
        seen.add(url)
        if not parser.can_fetch(AGENT,url):
            report['records'].append({'url':url,'kind':kind,'status':'ROBOTS_DENIED'});continue
        body,headers=get(url,kind)
        if body is None:continue
        rec=report['records'][-1]
        if kind=='map':
            rec['map']=map_summary(body);continue
        txt=body.decode('utf-8','replace')
        if kind=='page':
            if rec['mime']!='text/html':continue
            links=Links();links.feed(txt)
            rec['markers']=[m for m in ['__NEXT_DATA__','/_next/','__next_f','astro-island','/assets/','__vite__','data-wf-page','wp-content','framer'] if m in txt]
            for link in links.assets:enqueue(url,link,'asset')
            for link in links.routes:enqueue(url,link,'page')
        elif kind=='asset' and (urlsplit(url).path.endswith(('.js','.mjs','.css')) or rec['mime'] in ['application/javascript','text/javascript','text/css']):
            if rec['mime']=='text/html':rec['error']='HTML fallback';continue
            rec['markers']=[m for m in ['__vitePreload','__vite__mapDeps','webpackChunk','createRoot','react-router','import.meta','gsap','ScrollTrigger','astro-island'] if m in txt]
            for match in re.finditer(r'''["']((?:\./|\.\./|/)[^"'\s]{1,250}\.(?:m?js|css))["']''',txt):enqueue(url,match.group(1),'asset')
            refs=[headers.get('SourceMap'),headers.get('X-SourceMap')]+re.findall(r'sourceMappingURL\s*=\s*([^\s*]+)',txt)
            for ref in filter(None,refs):
                if ref.startswith('data:'):rec['inline_map_reference']=True
                else:enqueue(url,ref,'map')
            if urlsplit(url).path.endswith(('.js','.mjs','.css')):enqueue(url,url+'.map','map')
    report['requests']=calls;report['queued_remaining']=len(queue)
    report['valid_maps']=sum(r.get('map',{}).get('valid',False) for r in report['records'])
    return report
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--output',default='evidence/audit.json');args=ap.parse_args()
    result=audit();out=Path(args.output);out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:result[k] for k in ('requests','valid_maps','stop_reason','queued_remaining')}))
