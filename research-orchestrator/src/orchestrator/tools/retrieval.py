"""Free, zero-auth scientific retrieval clients (OpenAlex, Crossref, Hugging Face, OSV, PubChem)."""

from __future__ import annotations

import asyncio
import json
from typing import Any
from urllib.parse import quote

import httpx

from orchestrator.policies.execution_policy import wrap_untrusted_data


async def search_openalex(query: str, limit: int = 5, timeout: float = 12.0) -> list[dict[str, Any]]:
    """Search OpenAlex works API for peer-reviewed papers and citation counts."""
    try:
        async with httpx.AsyncClient(timeout=timeout) as client:
            resp = await client.get(
                "https://api.openalex.org/works",
                params={"search": query, "per-page": limit, "sort": "cited_by_count:desc"},
            )
            resp.raise_for_status()
            results = resp.json().get("results", [])
            return [
                {
                    "title": w.get("title") or "",
                    "url": w.get("doi") or w.get("id") or "",
                    "year": w.get("publication_year"),
                    "cited_by_count": w.get("cited_by_count", 0),
                    "doi_or_id": w.get("doi") or w.get("id") or "",
                    "source": "openalex",
                }
                for w in results[:limit]
                if w.get("title")
            ]
    except Exception:  # noqa: BLE001
        return []


async def verify_crossref_doi(doi: str, timeout: float = 10.0) -> dict[str, Any] | None:
    """Verify a DOI against Crossref metadata."""
    clean_doi = doi.replace("https://doi.org/", "").strip()
    if not clean_doi:
        return None
    try:
        async with httpx.AsyncClient(timeout=timeout) as client:
            resp = await client.get(f"https://api.crossref.org/works/{quote(clean_doi, safe='')}")
            resp.raise_for_status()
            msg = resp.json().get("message", {})
            titles = msg.get("title") or []
            return {
                "doi": msg.get("DOI", clean_doi),
                "title": titles[0] if titles else "",
                "url": msg.get("URL", f"https://doi.org/{clean_doi}"),
                "publisher": msg.get("publisher", ""),
            }
    except Exception:  # noqa: BLE001
        return None


async def search_huggingface_datasets(query: str, limit: int = 5, timeout: float = 12.0) -> list[dict[str, Any]]:
    """Search Hugging Face Hub Datasets API for real public datasets."""
    try:
        async with httpx.AsyncClient(timeout=timeout) as client:
            resp = await client.get(
                "https://huggingface.co/api/datasets",
                params={"search": query, "limit": limit, "sort": "downloads", "direction": -1},
            )
            resp.raise_for_status()
            items = resp.json()
            if not isinstance(items, list):
                return []
            out: list[dict[str, Any]] = []
            for d in items[:limit]:
                ds_id = d.get("id") or ""
                if not ds_id:
                    continue
                tags = d.get("tags") or []
                licenses = [t.removeprefix("license:") for t in tags if isinstance(t, str) and t.startswith("license:")]
                out.append(
                    {
                        "name": ds_id,
                        "url": f"https://huggingface.co/datasets/{ds_id}",
                        "downloads": d.get("downloads", 0),
                        "license": licenses[0] if licenses else "see-dataset-card",
                        "source": "huggingface",
                    }
                )
            return out
    except Exception:  # noqa: BLE001
        return []


async def search_osv_vulnerabilities(
    package_name: str,
    ecosystem: str = "PyPI",
    limit: int = 5,
    timeout: float = 10.0,
) -> list[dict[str, Any]]:
    """Query OSV.dev for known historical vulnerabilities in a package."""
    try:
        async with httpx.AsyncClient(timeout=timeout) as client:
            resp = await client.post(
                "https://api.osv.dev/v1/query",
                json={"package": {"name": package_name, "ecosystem": ecosystem}},
            )
            resp.raise_for_status()
            vulns = resp.json().get("vulns", [])
            return [
                {
                    "id": v.get("id", ""),
                    "summary": v.get("summary", ""),
                    "url": f"https://osv.dev/vulnerability/{v.get('id', '')}",
                }
                for v in vulns[:limit]
            ]
    except Exception:  # noqa: BLE001
        return []


async def search_pubchem_compound(name: str, timeout: float = 10.0) -> dict[str, Any] | None:
    """Retrieve molecular formula & weight from PubChem PUG REST."""
    try:
        url = (
            f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/{quote(name)}/"
            "property/MolecularFormula,MolecularWeight,CanonicalSMILES/JSON"
        )
        async with httpx.AsyncClient(timeout=timeout) as client:
            resp = await client.get(url)
            resp.raise_for_status()
            props = resp.json().get("PropertyTable", {}).get("Properties", [])
            return props[0] if props else None
    except Exception:  # noqa: BLE001
        return None


async def gather_domain_evidence(
    domain: str,
    question_text: str,
    enabled: bool = True,
) -> dict[str, Any]:
    """Run live free-API retrieval and return structured hits wrapped as untrusted external data."""
    if not enabled:
        return {"papers": [], "datasets": [], "prompt_block": ""}

    short_query = " ".join(question_text.split()[:10])
    papers, datasets = await asyncio.gather(
        search_openalex(short_query, limit=4),
        search_huggingface_datasets(short_query, limit=4),
    )

    extra: dict[str, Any] = {}
    if domain == "defensive_cybersecurity":
        extra["osv_sample"] = await search_osv_vulnerabilities("urllib3", "PyPI", limit=3)

    payload = {"papers": papers, "datasets": datasets, **extra}
    prompt_block = wrap_untrusted_data(
        "live_scientific_apis(openalex,huggingface)",
        json.dumps(payload, indent=2),
    )
    return {**payload, "prompt_block": prompt_block}
