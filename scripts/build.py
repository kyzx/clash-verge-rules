from pathlib import Path
import json,re
root=Path(__file__).resolve().parents[1]
url='https://raw.githubusercontent.com/kyzx/clash-verge-rules/stable/dist/'
def generate():
    rows=json.loads((root/'rules/source.json').read_text())
    assert rows[-1]==dict(type='MATCH',value='',options=[],policy='DIRECT',platform='all')
    for platform in ['macos','windows','ios']:
        assert json.loads((root/f'platform/{platform}.json').read_text())==[]
    lines=[]
    for row in rows[:-1]:
        kind,value=row['type'],row['value']
        assert row==dict(type=kind,value=value,options=[],policy='PROXY',platform='all')
        assert kind in ('DOMAIN','DOMAIN-SUFFIX')
        assert re.fullmatch(r'(?=.{1,253}$)(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,24}',value)
        assert value.split('.')[-1] not in ('internal','local','lan','corp','home','test','invalid','localhost')
        lines.append(kind+','+value)
    assert len(set(lines))==len(lines)>0
    body='\n'.join(lines)+'\n'
    return {'clash/proxy.list':body,'shadowrocket/proxy.list':body,
      'clash/merge.yaml':f"""rule-providers:
  central-v1:
    type: http
    behavior: classical
    format: text
    interval: 86400
    path: ./rules/central-v1.list
    proxy: "LOCAL_GROUP"
    url: {url}clash/proxy.list
""",
      'clash/rules.yaml':"""prepend:
  - RULE-SET,central-v1,LOCAL_GROUP
  - MATCH,DIRECT
append: []
delete: []
""",
      'shadowrocket/rules.conf':f"""[Rule]
DOMAIN,raw.githubusercontent.com,PROXY
RULE-SET,{url}shadowrocket/proxy.list,PROXY
FINAL,DIRECT
"""}
if __name__=='__main__':
    for name,text in generate().items():
        f=root/'dist'/name
        f.parent.mkdir(parents=True,exist_ok=True)
        f.write_bytes(text.encode())
