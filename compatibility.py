#!/usr/bin/env python3
"""Read-only public compatibility checks for Experts.co.il. Python 3.10+, no dependencies.
No customer requests, profile downloads, crawling, write calls, or execution of release code.
"""
from concurrent.futures import ThreadPoolExecutor
import json,re,sys
from urllib import request,robotparser
from urllib.error import HTTPError
from pathlib import Path
VERSION="1.1.0"
ROOT=Path(__file__).resolve().parent
BASE="https://experts.co.il"
PUBLIC="/.well-known/"
REPOS={"mcp":"modelcontextprotocol/modelcontextprotocol","a2a":"a2aproject/A2A","registry":"modelcontextprotocol/registry","schema":"schemaorg/schemaorg"}
ADVICE={
    "mcp":"Check protocol negotiation, list tools and inspect read-only annotations.",
    "a2a":"Validate agent card, JSON-RPC envelope and local service fixtures.",
    "registry":"Check server schema, stable remote URL and published status.",
    "schema":"Revalidate visible facts, service areas and canonical links on each template."
}
class FixedURL(request.HTTPRedirectHandler):
    def redirect_request(self,*args):return None

def read(url,agent="ExpertsCompatibility/1.1",etag=None):
    headers={"User-Agent":agent+" WW-QA/experts-content/ai-access"}
    if etag and re.fullmatch(r'(?:W/)?"[a-zA-Z0-9_-]{1,120}"',etag):headers["If-None-Match"]=etag
    try:
        with request.build_opener(FixedURL).open(request.Request(url,headers=headers),timeout=12) as r:
            payload=r.read(1000001)
            if len(payload)>1000000:raise ValueError("size")
            return payload,r.headers
    except HTTPError as e:
        if e.code==304 and etag:return None,{}
        raise

def watch(previous=None):
    previous=previous or {}
    def check(key):
        old=previous.get(key,{})
        try:
            raw,h=read("https://api.github.com/repos/"+REPOS[key]+"/releases/latest",etag=old.get("etag"))
            if raw is None:return {**old,"change":"same"}
            obj=json.loads(raw)
            tag=obj["tag_name"]
            if obj["draft"] or obj["prerelease"] or not re.fullmatch(r"[a-zA-Z0-9.+_-]{1,70}",tag):raise ValueError("release")
            return dict(tag=tag,etag=h.get("ETag"),change="baseline" if not old.get("tag") else "same" if old["tag"]==tag else "upgrade")
        except Exception as e:return {**old,"change":"unknown","error":type(e).__name__}
    with ThreadPoolExecutor(3) as pool:
        results=dict(zip(REPOS,pool.map(check,REPOS)))
    return results,{k:ADVICE[k] for k,r in results.items() if r["change"] in ("upgrade","unknown")}

def verify():
    d=json.loads((ROOT/"server.json").read_bytes())
    assert d["remotes"]==[dict(type="streamable-http",url=BASE+"/mcp")]
    public=json.loads(read(BASE+PUBLIC+"mcp/server-card.json")[0])
    api=json.loads(read(BASE+"/openapi.json")[0])
    versions=[d["version"],public["serverInfo"]["version"],api["info"]["version"]]
    rules=robotparser.RobotFileParser()
    rules.parse(read(BASE+"/robots.txt")[0].decode().splitlines())
    clients=["OAI-SearchBot","Claude-SearchBot","PerplexityBot","Googlebot","bingbot","MistralAI-Index","Amzn-SearchBot","meta-webindexer","Applebot","ChatGPT-User","Perplexity-User","Claude-User"]
    checks={k:rules.can_fetch(k,BASE+"/plumbing") and all(not rules.can_fetch(k,BASE+q) for q in ("/tel/a","/api/a","/admin","/wa/a","/llms-full.txt")) for k in clients}
    return dict(version=VERSION,compatible=len(set(versions))==1 and all(checks.values()),versions=versions,search=checks)

if __name__=="__main__":
    report=verify()
    report["upstreams"],report["advice"]=watch()
    print(json.dumps(report,indent=2))
    if not report["compatible"] or report["advice"]:sys.exit(1)
