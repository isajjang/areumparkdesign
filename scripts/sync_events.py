import os,json,urllib.request,urllib.parse,datetime,pathlib
BASE='https://www.eventbriteapi.com/v3/'
token=os.environ['EVENTBRITE_TOKEN']
def pages(path,key,params=None):
    q=dict(params or {}); seen=set()
    while True:
        req=urllib.request.Request(BASE+path+'?'+urllib.parse.urlencode(q),headers={'Authorization':'Bearer '+token,'Accept':'application/json'})
        with urllib.request.urlopen(req,timeout=30) as r: data=json.load(r)
        yield from data.get(key,[])
        p=data.get('pagination',{}); c=p.get('continuation')
        if not p.get('has_more_items'): break
        if c:
            if c in seen: raise RuntimeError('Repeated pagination token')
            seen.add(c); q['continuation']=c
        else: q['page']=int(q.get('page',1))+1
now=datetime.datetime.now(datetime.timezone.utc); events={}
for org in pages('users/me/organizations/','organizations'):
    for e in pages('organizations/'+str(org['id'])+'/events/','events',{'status':'live','expand':'ticket_availability'}):
        if str(e.get('organizer_id'))!='122088442348' or not e.get('listed') or e.get('status')!='live': continue
        start=e.get('start') or {}; utc=start.get('utc'); url=e.get('url')
        if not utc or not url or datetime.datetime.fromisoformat(utc.replace('Z','+00:00'))<=now: continue
        a=e.get('ticket_availability') or {}; price=a.get('minimum_ticket_price') or {}; logo=e.get('logo') or {}
        events[str(e['id'])]={'title':(e.get('name') or {}).get('text') or 'workshop','description':e.get('summary') or '', 'start':utc,'url':url,'image':logo.get('url'),'price': 'free' if a.get('is_free') else price.get('display'), 'sold_out':a.get('is_sold_out') is True}
pathlib.Path('events.json').write_text(json.dumps({'events':sorted(events.values(),key=lambda x:x['start'])},ensure_ascii=False),encoding='utf-8')
print('Published event count:',len(events))
