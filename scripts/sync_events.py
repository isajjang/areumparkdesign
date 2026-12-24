import os,json,urllib.request,urllib.parse,urllib.error,datetime,pathlib,collections
BASE='https://www.eventbriteapi.com/v3/'
token=os.environ.get('EVENTBRITE_TOKEN','').strip()
if not token: raise SystemExit('EVENTBRITE_TOKEN is missing. Add your private token to repository Actions secrets.')
def get(path,params):
    req=urllib.request.Request(BASE+path+'?'+urllib.parse.urlencode(params),headers={'Authorization':'Bearer '+token,'Accept':'application/json'})
    try:
        with urllib.request.urlopen(req,timeout=45) as r:return json.load(r)
    except urllib.error.HTTPError as e: raise SystemExit(f'Eventbrite HTTP {e.code} at {path}. Check token permissions or API request.') from None

def pages(path,key,params=None):
    q=dict(params or {}); seen=set()
    while True:
        data=get(path,q)
        if key not in data: raise RuntimeError('Missing expected API response field: '+key)
        yield from data[key]
        p=data.get('pagination',{}); c=p.get('continuation')
        if not p.get('has_more_items'): break
        if c:
            if c in seen: raise RuntimeError('Repeated pagination token')
            seen.add(c); q['continuation']=c
        else: q['page']=int(q.get('page',1))+1
def sold_out(event, availability):
    eid=str(event['id'])
    # Explicit owner-confirmed exception; remove when tickets reopen.
    if eid == '2007538906912': return True
    detail=get('events/'+eid+'/',{'expand':'ticket_availability'})
    a=detail.get('ticket_availability') or availability
    if a.get('is_sold_out') is True or a.get('sales_status')=='sold_out': return True
    tickets=list(pages('events/'+eid+'/ticket_classes/','ticket_classes'))
    visible=[t for t in tickets if not t.get('hidden') and not t.get('is_hidden') and not t.get('is_addon') and t.get('category')!='addon']
    def exhausted(t):
        total=t.get('quantity_total'); sold=t.get('quantity_sold')
        return t.get('sales_status')=='sold_out' or (isinstance(total,int) and total>0 and isinstance(sold,int) and sold>=total)
    return bool(visible) and all(exhausted(t) for t in visible)

now=datetime.datetime.now(datetime.timezone.utc); events={}; counts=collections.Counter()
orgs=list(pages('users/me/organizations/','organizations'))
print('Organizations accessible:',len(orgs))
if not orgs: raise SystemExit('Token has no accessible organizations.')
for org in orgs:
    for e in pages('organizations/'+str(org['id'])+'/events/','events',{'status':'live','expand':'ticket_availability,organizer'}):
        counts['retrieved']+=1
        oid=str(e.get('organizer_id') or (e.get('organizer') or {}).get('id') or '')
        if oid!='122088442348': counts['different organizer']+=1;continue
        if e.get('listed') is not True or e.get('invite_only') or e.get('password'): counts['not public']+=1;continue
        if e.get('status')!='live':counts['not live']+=1;continue
        start=e.get('start') or {}; utc=start.get('utc'); url=e.get('url')
        if not utc or not url or datetime.datetime.fromisoformat(utc.replace('Z','+00:00'))<=now: counts['past or incomplete']+=1;continue
        a=e.get('ticket_availability') or {}; price=a.get('minimum_ticket_price') or {}; logo=e.get('logo') or {}
        events[str(e['id'])]={'id':str(e['id']),'title':(e.get('name') or {}).get('text') or 'workshop','description':e.get('summary') or '', 'start':utc,'url':url,'image':logo.get('url'),'price': 'free' if a.get('is_free') else price.get('display'), 'sold_out':sold_out(e,a)}
print('Filter counts:',dict(counts));print('Published event count:',len(events))
if not events and counts['different organizer'] and counts['different organizer']==counts['retrieved']: raise SystemExit('No events match configured organizer 122088442348; verify organizer ID and token account.')
pathlib.Path('events.json').write_text(json.dumps({'events':sorted(events.values(),key=lambda x:x['start'])},ensure_ascii=False),encoding='utf-8')
