import hashlib,re,json,subprocess
from build import root,generate
assert __debug__
out=generate()
assert {str(p.relative_to(root/'dist')) for p in (root/'dist').rglob('*') if p.is_file()}==set(out)
for name,text in out.items():
    assert (root/'dist'/name).read_bytes()==text.encode()
    if name.endswith('.list'):
        assert hashlib.sha256(text.encode()).hexdigest()==(root/'tests/reviewed.sha256').read_text().strip()
        for host,expected in json.loads((root/'tests/routes.json').read_text()).items():
            result='DIRECT'
            for line in text.splitlines():
                kind,value=line.split(',')
                if host==value or (kind=='DOMAIN-SUFFIX' and host.endswith('.'+value)):
                    result='PROXY'
                    break
            assert result==expected,host
for path in subprocess.check_output(['git','ls-files'],cwd=root,text=True).splitlines():
    f=root/path
    assert not f.is_symlink()
    data=f.read_text()
    assert not re.search(r'(?i)(?:gh[pousr]_[a-z0-9]{20,}|github_pat_[a-z0-9_]+|(?:password|secret|token|uuid|server)\s*[:=]|(?:ss|vmess|trojan|vless)://|\b(?:\d{1,3}\.){3}\d{1,3}\b|https?://(?!raw\.githubusercontent\.com/kyzx/clash-verge-rules/stable/dist/))',data),path
print('Validated ordered source, reviewed hashes, native outputs and routes')
