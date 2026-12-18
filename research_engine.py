"""Local evidence registry and deterministic validation."""
import json, math, os, re, tomllib, hashlib
from pathlib import Path
from datetime import datetime, timezone
from urllib.parse import urlparse
from urllib.request import Request, build_opener, HTTPRedirectHandler
import socket, ipaddress
from html.parser import HTMLParser

ROOT = Path(os.environ.get("TRIGEA_PROJECT", "project")).resolve()
def now():
    return datetime.now(timezone.utc).isoformat()
def catalog():
    return tomllib.loads((Path(__file__).parent/"research/sources.toml").read_text(encoding="utf-8"))
def registry():
    p = ROOT/"research.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {"sources":{}, "evidence":{}, "checks":{}}
def save(data):
    ROOT.mkdir(parents=True, exist_ok=True)
    p = ROOT/"research.json"
    tmp = p.with_suffix(".tmp")
    tmp.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding="utf-8")
    tmp.replace(p)
def put(kind, item):
    key = item.get("id")
    if not isinstance(key,str) or not re.fullmatch(r"[A-Za-z0-9_-]{1,80}",key):
        raise ValueError("Invalid ID")
    data = registry()
    if key in data[kind]:
        raise ValueError("ID already exists; use a new revision ID")
    data[kind][key] = item
    save(data)
    return item
def source(id,title,publisher,url,edition,section,access,disposition,reason):
    if access not in ("full-text","partial","metadata","inaccessible","project") or disposition not in ("used","discarded","pending"):
        raise ValueError("Invalid source status")
    if not all(isinstance(v,str) and v.strip() for v in (title,publisher,url,edition,section,reason)):
        raise ValueError("Missing source metadata; explicitly state unknown")
    if access != "project" and urlparse(url).scheme not in ("https","http"):
        raise ValueError("Source URL required")
    return put("sources",dict(id=id,title=title,publisher=publisher,url=url,edition=edition,section=section,access=access,disposition=disposition,reason=reason,accessed_at=now()))
def evidence(id,source_id,locator,summary,applicability):
    s=registry()["sources"].get(source_id)
    if not s or s["access"] not in ("full-text","project") or s["disposition"]!="used":
        raise ValueError("Source not eligible as evidence")
    if not all(isinstance(v,str) and v.strip() for v in (locator,summary,applicability)):
        raise ValueError("Evidence metadata required")
    return put("evidence",dict(id=id,source_id=source_id,locator=locator,summary=summary,applicability=applicability))
def check(id,target,expected,observed,tolerance,unit,evidence_ids,revision,method="equal"):
    if not all(isinstance(v,str) and v.strip() for v in (target,unit,revision)):
        raise ValueError("Target, unit and revision required")
    if method not in ("equal","minimum","maximum"):
        raise ValueError("Unknown method")
    if any(type(v) not in (int,float) or not math.isfinite(v) for v in (expected,observed,tolerance)) or tolerance<0:
        raise ValueError("Invalid numeric criterion")
    data=registry()
    valid=bool(evidence_ids) and all(e in data["evidence"] for e in evidence_ids)
    delta=observed-expected
    ok={"equal":abs(delta)<=tolerance,"minimum":delta>=-tolerance,"maximum":delta<=tolerance}[method]
    status=("PASSED" if ok else "FAILED") if valid else "UNVERIFIED"
    return put("checks",dict(id=id,target=target,expected=expected,observed=observed,tolerance=tolerance,unit=unit,evidence_ids=evidence_ids,revision=revision,method=method,status=status))
def report(revision):
    data=registry()
    lines=["# Relatório técnico TrigeA",f"Revisão: {revision}", "Validação numérica e documental; não certifica conformidade normativa.", "", "## Verificações"]
    for c in data["checks"].values():
        status=c["status"] if c["revision"]==revision else "STALE"
        lines.append(f"- {c['id']} | {c['target']} | {status} | esperado {c['expected']}, observado {c['observed']} {c['unit']}, tolerância {c['tolerance']} | evidências: {', '.join(c['evidence_ids'])}")
    if not data["checks"]: lines.append("Nenhuma verificação registrada.")
    lines.append("\n## Evidências")
    for e in data["evidence"].values():
        lines.append(f"- {e['id']} [{e['source_id']}] {e['locator']}: {e['summary']} — {e['applicability']}")
    lines.append("\n## Todas as fontes registradas")
    for s in data["sources"].values():
        lines.append(f"- {s['id']} | {s['title']} | {s['publisher']} | {s['url']} | edição {s['edition']} | {s['section']} | {s['accessed_at']} | {s['access']} | {s['disposition']} | {s['reason']}")
    ROOT.mkdir(parents=True,exist_ok=True)
    (ROOT/"validation.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    (ROOT/"validation.json").write_text(json.dumps({"revision":revision,**data},ensure_ascii=False,indent=2),encoding="utf-8")
    return {"markdown":str(ROOT/"validation.md"),"json":str(ROOT/"validation.json")}
