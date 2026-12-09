"""Weekly traffic report for wingawayweekends.com: this week vs. last week, with social media and forums broken out.

Usage: python3 tools/checks/weekly_report.py
Needs network access to api.cloudflare.com with the read-only analytics token added by the environment.
Cloudflare Web Analytics records the referring site, not utm tags, so sources are grouped by referrer host.
Visits with no referrer ("direct") include email, bookmarks, typed addresses and many app links.
"""
import datetime
import json
import sys
import urllib.request

ACCOUNT = '93c44506f17d0e592bd3f731110a99ac'
GROUPS = [  # (label, kind, host fragments)
    ('Facebook', 'social', ('facebook.com', 'fb.com', 'fb.me')),
    ('Instagram', 'social', ('instagram.com',)),
    ('Threads', 'social', ('threads.net', 'threads.com')),
    ('Reddit', 'forum', ('reddit',)),
    ('Cirrus forum (COPA)', 'forum', ('cirruspilots.org',)),
    ('BeechTalk', 'forum', ('beechtalk.com',)),
    ('Other pilot forums', 'forum', ('pilotsofamerica.com', 'seaplanes.org', 'copanational.org', 'cessnaowner.org', 'mooneyspace.com', 'pipercheyenne', 'piperowner')),
    ('Search engines', 'search', ('google.', 'bing.com', 'duckduckgo.com', 'yahoo.', 'ecosia.org', 'search.brave.com')),
]


def query(dim, start, end, limit=100):
    q = ('query($a:String!,$s:Time!,$e:Time!){viewer{accounts(filter:{accountTag:$a}){rumPageloadEventsAdaptiveGroups('
         'limit:%d,filter:{datetime_geq:$s,datetime_lt:$e,bot:0},orderBy:[sum_visits_DESC]){sum{visits} count dimensions{%s}}}}}' % (limit, dim))
    v = {'a': ACCOUNT, 's': start.strftime('%Y-%m-%dT%H:%M:%SZ'), 'e': end.strftime('%Y-%m-%dT%H:%M:%SZ')}
    req = urllib.request.Request('https://api.cloudflare.com/client/v4/graphql', data=json.dumps({'query': q, 'variables': v}).encode(),
                                 headers={'Content-Type': 'application/json'})
    d = json.load(urllib.request.urlopen(req, timeout=30))
    if d.get('errors'):
        sys.exit('Cloudflare error: %s' % d['errors'][0].get('message'))
    return d['data']['viewer']['accounts'][0]['rumPageloadEventsAdaptiveGroups']


def week(start, end):
    refs = query('refererHost', start, end)
    total = sum(r['sum']['visits'] for r in refs)
    views = sum(r['count'] for r in refs)
    groups = {g[0]: 0 for g in GROUPS}
    direct = 0
    other = {}
    for r in refs:
        host, n = (r['dimensions']['refererHost'] or '').lower(), r['sum']['visits']
        if not host or 'wingawayweekends' in host:
            direct += n
            continue
        for label, _, frags in GROUPS:
            if any(f in host for f in frags):
                groups[label] += n
                break
        else:
            other[host] = other.get(host, 0) + n
    pages = sorted(query('requestPath', start, end, 30), key=lambda x: -x['count'])
    return dict(total=total, views=views, groups=groups, direct=direct, other=other, pages=pages)


def change(a, b):
    if b == 0:
        return 'new' if a else '–'
    d = round((a - b) * 100 / b)
    return f'{d:+d}%'


now = datetime.datetime.now(datetime.timezone.utc).replace(minute=0, second=0, microsecond=0)
this = week(now - datetime.timedelta(days=7), now)
last = week(now - datetime.timedelta(days=14), now - datetime.timedelta(days=7))
first = (now - datetime.timedelta(days=7)).strftime('%b %-d')
print(f'WingAway Weekends: week ending {now:%b %-d, %Y} (since {first})')
print(f'Visits: {this["total"]} ({change(this["total"], last["total"])} vs. {last["total"]} the week before); page views: {this["views"]}')
for kind, title in (('social', 'Social media'), ('forum', 'Pilot forums'), ('search', 'Search')):
    rows = [(g[0], this['groups'][g[0]], last['groups'][g[0]]) for g in GROUPS if g[1] == kind]
    tot, prev = sum(r[1] for r in rows), sum(r[2] for r in rows)
    detail = ', '.join(f'{n} {a}' + (f' (was {b})' if b != a else '') for n, a, b in rows if a or b)
    print(f'{title}: {tot} visits ({change(tot, prev)})' + (f': {detail}' if detail else ''))
print(f'Direct, email and apps: {this["direct"]} ({change(this["direct"], last["direct"])})')
if this['other']:
    print('Other sites:', ', '.join(f'{h} {n}' for h, n in sorted(this['other'].items(), key=lambda x: -x[1])[:8]))
print('Top pages:', ', '.join(f'{p["dimensions"]["requestPath"]} {p["count"]}' for p in this['pages'][:10]))
