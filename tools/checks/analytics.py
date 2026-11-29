"""Print a short Cloudflare Web Analytics summary for wingawayweekends.com.
Usage: python3 tools/checks/analytics.py [days]   (default 30)
Needs network access to api.cloudflare.com with the read-only analytics token added by the environment.
"""
import datetime, json, sys, urllib.request
ACCOUNT = '93c44506f17d0e592bd3f731110a99ac'
days = int(sys.argv[1]) if len(sys.argv) > 1 else 30
now = datetime.datetime.now(datetime.timezone.utc)
V = {'a': ACCOUNT, 's': (now - datetime.timedelta(days=days)).strftime('%Y-%m-%dT%H:%M:%SZ'), 'e': now.strftime('%Y-%m-%dT%H:%M:%SZ')}


def q(dim, limit=15):
    query = ('query($a:String!,$s:Time!,$e:Time!){viewer{accounts(filter:{accountTag:$a}){rumPageloadEventsAdaptiveGroups('
             'limit:%d,filter:{datetime_geq:$s,datetime_leq:$e,bot:0},orderBy:[sum_visits_DESC]){sum{visits} count dimensions{%s}}}}}' % (limit, dim))
    req = urllib.request.Request('https://api.cloudflare.com/client/v4/graphql', data=json.dumps({'query': query, 'variables': V}).encode(),
                                 headers={'Content-Type': 'application/json'})
    d = json.load(urllib.request.urlopen(req, timeout=30))
    if d.get('errors'):
        sys.exit('Cloudflare error: %s' % d['errors'][0].get('message'))
    return d['data']['viewer']['accounts'][0]['rumPageloadEventsAdaptiveGroups']


tot = q('siteTag', 5)
print(f'Last {days} days: {sum(x["sum"]["visits"] for x in tot)} visits, {sum(x["count"] for x in tot)} page views')
print('Referrers:', ', '.join(f'{x["dimensions"]["refererHost"] or "direct (incl. email)"} {x["sum"]["visits"]}' for x in q('refererHost', 8) if x['sum']['visits']))
pages = sorted(q('requestPath', 25), key=lambda x: -x['count'])
print('Top pages:', ', '.join(f'{x["dimensions"]["requestPath"]} {x["count"]}' for x in pages[:12]))
print('Devices:', ', '.join(f'{x["dimensions"]["deviceType"]} {x["sum"]["visits"]}' for x in q('deviceType', 5)))
