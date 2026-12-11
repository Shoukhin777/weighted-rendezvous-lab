# Created and owned by Shoukhin.
"""Weighted rendezvous hashing with removal-impact reporting."""
import argparse
import hashlib
import json
import math

def ident(value):
    if not isinstance(value,str) or not value or len(value)>1024:
        raise ValueError("invalid identifier")
    try: value.encode("utf-8")
    except UnicodeError: raise ValueError("invalid Unicode identifier") from None
    return value

def encoded(value):
    raw=value.encode("utf-8")
    return len(raw).to_bytes(4,"big")+raw

def members(nodes):
    if not isinstance(nodes,list) or not nodes or len(nodes)>1000:
        raise ValueError("one to 1000 nodes required")
    result={}
    for n in nodes:
        if not isinstance(n,dict): raise ValueError("invalid member")
        name=ident(n.get("id"));weight=n.get("weight")
        if name in result or type(weight) is not int or not 1<=weight<=10**6:
            raise ValueError("duplicate member or invalid weight")
        result[name]=weight
    return result

def score(key,node,weight):
    raw=hashlib.sha256(b"weighted-rendezvous/v1\x00"+encoded(key)+encoded(node)).digest()
    n=int.from_bytes(raw[:8],"big")>>12
    u=(n+0.5)/2**52
    return -math.log(u)/weight

def winner(key,nodes):
    return min(nodes,key=lambda n:(score(key,n,nodes[n]),n)) if nodes else None

def compare(nodes,keys,remove):
    nodes=members(nodes)
    if not isinstance(keys,list) or len(keys)>10000 or not isinstance(remove,list):
        raise ValueError("invalid key or removal inventory")
    keys=[ident(k) for k in keys];removed=[ident(n) for n in remove]
    if len(set(keys))!=len(keys) or len(set(removed))!=len(removed) or not set(removed)<=nodes.keys():
        raise ValueError("duplicate keys or invalid removal")
    survivors={n:w for n,w in nodes.items() if n not in removed}
    before_counts=dict.fromkeys(sorted(nodes),0)
    after_counts=dict.fromkeys(sorted(survivors),0)
    rows=[];moved=0
    for k in keys:
        a=winner(k,nodes);b=winner(k,survivors)
        before_counts[a]+=1
        if b is not None:after_counts[b]+=1
        moved+=a!=b
        rows.append({"key":k,"before":a,"after":b})
    return {"key_count":len(keys),"moved":moved,"before_counts":before_counts,"after_counts":after_counts,"assignments":rows}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("file");a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:x=json.load(f)
        if not isinstance(x,dict):raise ValueError("object required")
        print(json.dumps(compare(x.get("nodes"),x.get("keys"),x.get("remove",[])),indent=2))
    except (OSError,ValueError):p.error("invalid placement inventory")
if __name__=="__main__":main()
