#!/usr/bin/env python3
"""URI parser and builder. Zero dependencies."""
import re

def parse_uri(uri):
    m = re.match(r'^(?:([a-zA-Z][a-zA-Z0-9+.-]*):)?(?://([^/?#]*))?([^?#]*)(?:\?([^#]*))?(?:#(.*))?$', uri)
    if not m: return None
    scheme, authority, path, query, fragment = m.groups()
    host = port = userinfo = None
    if authority:
        if "@" in authority:
            userinfo, authority = authority.rsplit("@", 1)
        if ":" in authority:
            host, port = authority.rsplit(":", 1)
            port = int(port) if port.isdigit() else None
        else:
            host = authority
    params = {}
    if query:
        for pair in query.split("&"):
            if "=" in pair: k,v = pair.split("=",1); params[k] = _decode(v)
            elif pair: params[pair] = ""
    return {"scheme":scheme,"host":host,"port":port,"path":path,
            "query":query,"params":params,"fragment":fragment,"userinfo":userinfo}

def build_uri(scheme=None, host=None, port=None, path="", params=None, fragment=None, userinfo=None):
    uri = ""
    if scheme: uri += f"{scheme}://"
    if userinfo: uri += f"{userinfo}@"
    if host: uri += host
    if port: uri += f":{port}"
    uri += path
    if params: uri += "?" + "&".join(f"{k}={_encode(str(v))}" for k,v in params.items())
    if fragment: uri += f"#{fragment}"
    return uri

def _encode(s):
    safe = set("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-._~")
    return "".join(c if c in safe else f"%{ord(c):02X}" for c in s)

def _decode(s):
    result = []; i = 0
    while i < len(s):
        if s[i] == "%" and i+2 < len(s):
            result.append(chr(int(s[i+1:i+3], 16))); i += 3
        elif s[i] == "+": result.append(" "); i += 1
        else: result.append(s[i]); i += 1
    return "".join(result)

def url_encode(s): return _encode(s)
def url_decode(s): return _decode(s)

if __name__ == "__main__":
    u = parse_uri("https://user:pass@example.com:8080/path?q=hello#frag")
    print(u)
