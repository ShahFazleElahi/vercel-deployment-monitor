import argparse,json,time,urllib.request,urllib.error
from urllib.parse import urlsplit
from concurrent.futures import ThreadPoolExecutor
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs): return None

def check(url,timeout=8,opener=None):
    u=urlsplit(url)
    if u.scheme not in ('https','http') or not u.hostname or u.username or u.password or u.query or u.fragment: raise ValueError('use an HTTP(S) URL without credentials, query or fragment')
    opener=opener or urllib.request.build_opener(NoRedirect()); start=time.monotonic(); status=None
    try:
        with opener.open(urllib.request.Request(url,headers={'User-Agent':'deployment-monitor/0.1'}),timeout=timeout) as r: status=r.status
    except urllib.error.HTTPError as e: status=e.code; e.close()
    except (OSError,ValueError): pass
    state='healthy' if status and 200<=status<300 else 'protected' if status in (401,403) else 'redirect' if status and 300<=status<400 else 'unhealthy' if status else 'unreachable'
    return {'url':url,'status':status,'state':state,'latency_ms':round((time.monotonic()-start)*1000,1)}
def main():
    p=argparse.ArgumentParser(); p.add_argument('urls',nargs='+'); p.add_argument('--timeout',type=float,default=8); a=p.parse_args()
    if not 0<a.timeout<=60 or len(a.urls)>100: p.error('timeout 0–60, max 100 endpoints')
    try:
        with ThreadPoolExecutor(max_workers=5) as pool: results=list(pool.map(lambda u:check(u,a.timeout),a.urls))
    except ValueError as e: p.error(str(e))
    print(json.dumps(results,indent=2)); return int(any(r['state']!='healthy' for r in results))
if __name__=='__main__': raise SystemExit(main())
