"""Deterministic (no-LLM) verification of agent-cited sources against public registries."""
from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from difflib import SequenceMatcher

import httpx
from sqlalchemy import select

from orchestrator.storage.models import SourceRecord

_ARXIV_RE = re.compile(r"arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5})", re.I)
_DOI_RE = re.compile(r"(10\.\d{4,9}/[^\s?#]+)", re.I)


def _similar(a: str, b: str) -> float:
    return SequenceMatcher(None, a.lower().strip(), b.lower().strip()).ratio()


async def verify_source(client: httpx.AsyncClient, title: str, url: str, doi_or_id: str) -> str:
    """Return a verification label. Never returns anything stronger than the evidence."""
    blob = f"{url} {doi_or_id}"
    try:
        m = _ARXIV_RE.search(blob) or re.search(r"arxiv[: ]\s*(\d{4}\.\d{4,5})", blob, re.I)
        if m:
            r = await client.get("https://export.arxiv.org/api/query", params={"id_list": m.group(1)})
            root = ET.fromstring(r.text)
            ns = {"a": "http://www.w3.org/2005/Atom"}
            t = root.findtext("a:entry/a:title", default="", namespaces=ns)
            if not t:
                return "not_found_arxiv"
            return "verified_arxiv_title_match" if _similar(t, title) >= 0.6 else "arxiv_title_mismatch"
        d = _DOI_RE.search(blob)
        if d:
            r = await client.get(f"https://api.crossref.org/works/{d.group(1)}")
            if r.status_code != 200:
                return "not_found_crossref"
            titles = r.json().get("message", {}).get("title") or [""]
            return "verified_crossref_title_match" if _similar(titles[0], title) >= 0.6 else "crossref_title_mismatch"
        if url.startswith("http"):
            r = await client.get(url, follow_redirects=True)
            return "url_reachable_unchecked_content" if r.status_code < 400 else "url_unreachable"
    except Exception:  # noqa: BLE001
        return "verification_error"
    return "unverifiable_no_identifier"


async def verify_all_sources(session) -> dict[str, int]:
    counts: dict[str, int] = {}
    async with httpx.AsyncClient(timeout=15, headers={"User-Agent": "research-orchestrator-source-check"}) as client:
        for src in session.scalars(select(SourceRecord)).all():
            label = await verify_source(client, src.title or "", src.url or "", src.doi_or_id or "")
            src.verification_status = label
            counts[label] = counts.get(label, 0) + 1
    return counts
