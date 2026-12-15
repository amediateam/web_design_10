"""Offline evidence acceptance. No requests to original. PNG IHDR + SHA verification."""
import csv,hashlib,json,os,struct,sys
from pathlib import Path
BASE=Path(sys.argv[1]); CURRENT=Path(sys.argv[2]); OUT=Path('evidence/v3/final');OUT.mkdir(parents=True,exist_ok=True)
routes=['/','/about','/blog','/help','/terms','/privacy','/eula','/blog/introducing-gaidly','/blog/introducing-events-on-gaidly','/articles/troubleshooting']
viewports={390:844,768:1024,1440:900}
def load(folder,n,final=False):
    report=json.loads((folder/'report.json').read_text())
    assert not report['errors'] and not report['external']
    assert len(report['records'])==30 and len(report['functional'])==n
    assert all(r['status']=='PASS' for r in report['functional'])
    records={}
    for r in report['records']:
        key=(r['width'],r['route']);assert key not in records
        expected=f"{key[0]}-"+('home' if key[1]=='/' else key[1][1:].replace('/','-'))+'.png'
        assert r['screenshot']==expected
        b=(folder/expected).read_bytes()
        assert hashlib.sha256(b).hexdigest()==r['sha256']
        assert b[:8]==b'\x89PNG\r\n\x1a\n' and b[12:16]==b'IHDR'
        w,h=struct.unpack('>II',b[16:24])
        assert w==r['width'] and h>=viewports[w] and r['height']==viewports[w]
        assert r['scroll']==w and r['h1']==1
        if final:
            assert r['headingLeft']>=15
            assert abs(r['footerBottom']-r['documentHeight'])<=1
        records[key]={**r,'pngWidth':w,'pngHeight':h,'pngBytes':len(b)}
    assert set(records)=={(w,p) for w in viewports for p in routes}
    assert len(list(folder.glob('*.png')))==30
    return report,records
b,old=load(BASE,28);a,new=load(CURRENT,29,True)
assert any(r['check']=='mobile download link' for r in a['functional'])
for name,folder in [('baseline',BASE),('final',CURRENT)]:
    (OUT/(name+'-report.json')).write_bytes((folder/'report.json').read_bytes())
fields=['width','route','viewport_height','before_png_height','after_png_height','before_sha256','after_sha256','same_bytes','heading_left','footer_bottom','document_height','scroll_width','sections']
with (OUT/'visual-measurements.csv').open('w',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields);writer.writeheader()
    for key,r in new.items():
        p=old[key];writer.writerow(dict(width=key[0],route=key[1],viewport_height=r['height'],before_png_height=p['pngHeight'],after_png_height=r['pngHeight'],before_sha256=p['sha256'],after_sha256=r['sha256'],same_bytes=p['sha256']==r['sha256'],heading_left=r['headingLeft'],footer_bottom=r['footerBottom'],document_height=r['documentHeight'],scroll_width=r['scroll'],sections=r['sections']))
acc={'status':'PASS_LOCAL_V3_ACCEPTANCE','baseline':{'run':49503234783,'artifact':16860917121,'archive_sha256':'5886397df385d5f4c310db775e90a853311998e4e186be5a64a892fa58092b22','screenshots':30,'functional':28},'final':{'run':int(os.environ.get('GITHUB_RUN_ID','0')),'implementation_commit':os.environ.get('GITHUB_SHA','local'),'screenshots':30,'functional':29,'javascript_page_errors':0,'external_browser_requests':0,'viewport_geometry':30,'png_sha256_verified':30,'changed_screenshots':sum(old[k]['sha256']!=r['sha256'] for k,r in new.items())},'gates':{'evidence_integrity':'PASS','local_production_build':'PASS','local_browser':'PASS','responsive_geometry':'PASS','local_visual_baseline':'PASS_CAPTURE_AND_GEOMETRY','reference_page_gutters':'PASS','footer_alignment':'PASS','mobile_download_link':'PASS','original_source_maps':'HOLD_HTTP_403','original_module_ids':'HOLD','original_css_values':'HOLD','original_motion_and_media':'HOLD','original_api_contracts':'HOLD','original_visual_parity':'HOLD_NO_REFERENCE_IMAGES','public_deployment':'NOT_RUN'},'limitations':['Chromium only; reduced motion only; no pixel comparison to original; visual hash change is not a parity score.','Manual baseline montage review identified local presentation defects; final screenshot content review is separate from automated acceptance.','Original source and assets not fetched.']}
(OUT/'acceptance.json').write_text(json.dumps(acc,indent=2)+'\n')
print(json.dumps(acc))
