import urllib.request
def get(u):
    return urllib.request.urlopen(u, timeout=30).read().decode('utf-8','ignore')
def lines(t, policy=None):
    out=[]
    for l in t.splitlines():
        l=l.strip()
        if not l or l.startswith('#'): continue
        parts=[p.strip() for p in l.split(',')]
        if policy and len(parts)>=2:
            # insert policy after value, keep extra flags
            rest=[p for p in parts[2:] if p.lower() in ('no-resolve',)]
            l=','.join(parts[:2]+[policy]+rest)
        out.append(l)
    return out
sections=[]
sections.append(("# 个人规则", ["IP-CIDR,202.90.108.13/32,DIRECT,no-resolve","IP-CIDR,202.90.110.46/32,DIRECT,no-resolve","DOMAIN-SUFFIX,roiplusad.com,REJECT"]))
sections.append(("# apple_update REJECT", lines(get("https://raw.githubusercontent.com/fmz200/wool_scripts/main/Loon/rule/apple_update.list"),"REJECT")))
sections.append(("# Hijacking REJECT", lines(get("https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Loon/Hijacking/Hijacking.list"),"REJECT")))
sections.append(("# Privacy REJECT", lines(get("https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Loon/Privacy/Privacy.list"),"REJECT")))
sections.append(("# Advertising REJECT", lines(get("https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Loon/Advertising/Advertising.list"),"REJECT")))
sections.append(("# China DIRECT", lines(get("https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Loon/China/China.list"),"DIRECT")))
out=["# Shirley Loon 合并规则 - 导入策略选 DIRECT 即可，行内策略优先"]
for title,ls in sections:
    out.append(title); out.extend(ls)
open('loon/my-rules.list','w').write('\n'.join(out)+'\n')
print(len(out))
