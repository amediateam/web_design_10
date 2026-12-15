"""Bounded public Next.js metadata scan. Never execute original JS."""
import base64, collections, hashlib, html, json, re, time, urllib.error, urllib.request
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit, urlunsplit, parse_qsl
from urllib.robotparser import RobotFileParser
from pathlib import Path
from audit import ORIGIN, HOST, AGENT, NoRedirect, map_summary
LIMIT=120
CAP=8*1024*1024
STATIC=re.compile(r'^/_next/static/[^?#]+\.(?:m?js|css|map)$')
ROUTE=re.compile(r'^/(?:$|about/?$|blog(?:/[\w-]+)?/?$|help/?$|articles/[\w-]+/?$|terms/?$|privacy/?$|eula/?$)')
SEEDS=['/','/about','/blog','/help','/terms','/privacy','/eula','/blog/introducing-events-on-gaidly','/articles/troubleshooting','/blog/introducing-gaidly']
NEXT_REF=re.compile(r'(?:/_next/)?static/(?:chunks|css)/[A-Za-z0-9_./~%+-]+\.(?:m?js|css)(?:\?(?:dpl|v|ver)=[A-Za-z0-9_.~-]+)?')
def normalize(base,ref):
    try:
        u=urlsplit(urljoin(base,html.unescape(ref)))
        if u.scheme!='https' or u.netloc!=HOST:return None,'origin'
        if u.query:
            qs=parse_qsl(u.query,keep_blank_values=True)
            if not STATIC.fullmatch(u.path) or not qs or any(k not in ('dpl','v','ver') or not re.fullmatch(r'[A-Za-z0-9_.~-]{1,200}',v) for k,v in qs):return None,'query'
        return urlunsplit((u.scheme,u.netloc,u.path or '/',u.query,'')),None
    except ValueError:return None,'invalid'
def kind_of(url):
    p=urlsplit(url).path
    if p.endswith('.map'):return 'map'
    if p.endswith(('.js','.mjs')):return 'js'
    if p.endswith('.css'):return 'css'
    return 'media'
def adjacent(url):
    u=urlsplit(url);return urlunsplit((u.scheme,u.netloc,u.path+'.map',u.query,''))
class Parser(HTMLParser):
    def __init__(self):
        super().__init__();self.refs=[];self.tags=collections.Counter();self.inline=False;self.inline_parts=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs);self.tags[tag]+=1
        if tag=='script':
            self.inline=not bool(a.get('src'))
            if a.get('src'):self.refs.append(('script',a['src']))
        if tag=='link' and a.get('href'):self.refs.append(('link:'+a.get('rel',''),a['href']))
        if tag=='a' and a.get('href'):self.refs.append(('anchor',a['href']))
        if tag in ('img','source','video','audio'):
            for k in ('src','poster'):
                if a.get(k):self.refs.append((tag+':'+k,a[k]))
            if a.get('srcset'):
                for part in a['srcset'].split(','):
                    if part.strip():self.refs.append((tag+':srcset',part.strip().split()[0]))
    def handle_endtag(self,tag):
        if tag=='script':self.inline=False
    def handle_data(self,data):
        if self.inline:self.inline_parts.append(data)
def inline_refs(parts):
    refs=set()
    for part in parts:
        clean=part.replace(r'\/','/').replace(r'\u0026','&')
        for m in NEXT_REF.finditer(clean):
            ref=m.group(0)
            refs.add(ref if ref.startswith('/_next/') else '/_next/'+ref)
    return sorted(refs)
def js_profile(txt):
    markers=[x for x in ('webpackChunk_N_E','webpackChunk','TURBOPACK','__turbopack_context__','__NEXT_DATA__','__next_f','react-dom','react-server-dom','next/navigation','gsap','ScrollTrigger','Lenis','framer-motion','motion/react','lottie','three','requestAnimationFrame','IntersectionObserver','ResizeObserver','matchMedia','fetch(','XMLHttpRequest','WebGLRenderingContext','getContext(') if x in txt]
    # Syntax candidates only, not original source names or semantic boundaries.
    ids=sorted(set(re.findall(r'(?:^|[,{])\s*(\d{1,12})\s*:\s*(?:function\b|\([^)]{0,150}\)\s*=>|[A-Za-z_$][\w$]*\s*=>)',txt)))
    return {'markers':markers,'webpack_numeric_factory_candidates':ids[:10000],
            'dynamic_import_count':len(re.findall(r'\bimport\s*\(',txt)),
            'source_mapping_directives':len(re.findall(r'sourceMappingURL\s*=',txt))}
def css_profile(txt):
    return {'custom_properties':len(set(re.findall(r'(--[\w-]+)\s*:',txt))),
            'media_queries':len(re.findall(r'@media\b',txt)), 'keyframes':len(re.findall(r'@(?:-webkit-)?keyframes\b',txt)),
            'font_faces':len(re.findall(r'@font-face\b',txt)), 'animation_declarations':len(re.findall(r'animation(?:-name)?\s*:',txt)),
            'transition_declarations':len(re.findall(r'transition(?:-property)?\s*:',txt))}
def run():
    report={'origin':ORIGIN,'records':[],'edges':[],'inventory':[],'rejected':{},'stop_reason':None,'method':'bounded metadata; candidate references only; no raw source export'}
    rejected=collections.Counter();inventory=set();edges=set();seen=set();queues={k:collections.deque() for k in ('page','js','css','map')}
    opener=urllib.request.build_opener(NoRedirect());robots=RobotFileParser();calls=0
    def get(url,kind):
        nonlocal calls
        calls+=1;rec={'url':url,'kind':kind};report['records'].append(rec)
        try:
            time.sleep(.65)
            with opener.open(urllib.request.Request(url,headers={'User-Agent':AGENT}),timeout=10) as r:
                rec.update(status=r.status,mime=r.headers.get_content_type())
                b=r.read(CAP+1)
                if len(b)>CAP:rec['error']='size_cap';return None,{}
                rec.update(bytes=len(b),sha256=hashlib.sha256(b).hexdigest());return b,r.headers
        except urllib.error.HTTPError as e:
            rec['status']=e.code
            if e.code in (401,403,429):report['stop_reason']='HTTP '+str(e.code)
        except (OSError,ValueError) as e:rec['error']=type(e).__name__
        return None,{}
    body,_=get(ORIGIN+'/robots.txt','robots')
    if body is not None:robots.parse(body.decode('utf-8','replace').splitlines())
    elif report['records'][-1].get('status') in (404,410):robots.parse([])
    else:report['stop_reason']=report['stop_reason'] or 'robots not verified'
    def add(base,ref,relation):
        url,reason=normalize(base,ref)
        if not url:rejected[reason]+=1;return
        p=urlsplit(url).path;k=kind_of(url)
        if relation=='anchor':
            if not ROUTE.fullmatch(p):return
            k='page'
        elif k=='media':
            if re.search(r'\.(?:woff2?|ttf|otf|png|jpe?g|webp|avif|gif|svg|mp4|webm|ico|pdf)$',p,re.I):inventory.add(url)
            else:return
        if base!=url:edges.add((base,url,relation))
        if k in queues and url not in seen:queues[k].append(url)
    for p in SEEDS:queues['page'].append(ORIGIN+p)
    while calls<LIMIT and not report['stop_reason']:
        key=next((k for k,q in queues.items() if q),None)
        if key is None:break
        url=queues[key].popleft()
        if url in seen:continue
        seen.add(url)
        if not robots.can_fetch(AGENT,url):
            report['records'].append({'url':url,'kind':key,'status':'ROBOTS_DENIED'});continue
        body,headers=get(url,key)
        if body is None:continue
        rec=report['records'][-1]
        if key=='map':
            rec['map']=map_summary(body);continue
        txt=body.decode('utf-8','replace')
        if key=='page':
            if rec['mime']!='text/html':rec['error']='unexpected_mime';continue
            parser=Parser();parser.feed(txt)
            rec['tags']=dict(parser.tags)
            rec['markers']=[m for m in ('/_next/','__next_f','__NEXT_DATA__','webpackChunk','TURBOPACK') if m in txt]
            rec['script_src_count']=sum(k=='script' for k,_ in parser.refs)
            rec['query_script_count']=sum(k=='script' and '?' in v for k,v in parser.refs)
            for relation,ref in parser.refs:add(url,ref,relation)
            refs=inline_refs(parser.inline_parts);rec['inline_next_ref_count']=len(refs)
            for ref in refs:add(url,ref,'inline-next')
        else:
            if rec['mime']=='text/html':rec['error']='HTML fallback';continue
            if key=='js':
                rec['profile']=js_profile(txt)
                for ref in inline_refs([txt]):add(url,ref,'next-literal')
                for m in re.finditer(r'''["']((?:\./|\.\./|/)[^"'\s]{1,250}\.(?:m?js|css)(?:\?dpl=[A-Za-z0-9_.~-]+)?)["']''',txt):add(url,m.group(1),'relative-literal')
            else:
                rec['profile']=css_profile(txt)
                for m in re.finditer(r'url\(\s*["\']?([^)"\'\s]+)',txt):add(url,m.group(1),'css-url')
            for ref in filter(None,[headers.get('SourceMap'),headers.get('X-SourceMap')]+re.findall(r'sourceMappingURL\s*=\s*([^\s*]+)',txt)):
                if ref.startswith('data:'):
                    try:
                        prefix,b64=ref.split(',',1)
                        if ';base64' in prefix and len(b64)<CAP:rec['inline_map']=map_summary(base64.b64decode(b64,validate=True))
                        else:rec['inline_map']={'valid':False,'reason':'unsupported encoding or cap'}
                    except (ValueError,TypeError):rec['inline_map']={'valid':False}
                else:add(url,ref,'source-map')
            add(url,adjacent(url),'adjacent-map')
    report.update(requests=calls,rejected=dict(rejected),inventory=sorted(inventory),edges=[{'from':a,'to':b,'relation':c} for a,b,c in sorted(edges)],queued_remaining=len(set(u for q in queues.values() for u in q if u not in seen)))
    report['counts']=dict(collections.Counter(str(r.get('kind'))+':'+str(r.get('status','ERROR')) for r in report['records']))
    report['valid_maps']=sum(bool(r.get('map',{}).get('valid') or r.get('inline_map',{}).get('valid')) for r in report['records'])
    report['framework_markers']=dict(collections.Counter(m for r in report['records'] for m in (r.get('markers',[])+r.get('profile',{}).get('markers',[]))))
    return report
if __name__=='__main__':
    report=run();out=Path('evidence/v2/audit.json');out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:report[k] for k in ('requests','counts','stop_reason','queued_remaining','valid_maps','framework_markers','rejected')},sort_keys=True))
    print('inventory',len(report['inventory']),'edges',len(report['edges']))
