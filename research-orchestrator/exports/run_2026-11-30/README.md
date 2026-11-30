# Live run export, 2026-11-30

Source: Swarms Cloud, Claude models, 12 research questions (10 completed, 2 failed).
Reported swarm cost: about $1.58. All content is LLM-generated and unverified unless a source's
`verification_status` says otherwise (deterministic arXiv/Crossref/HTTP check, titles only).
Licenses, sizes and sample counts are model-reported. Nothing here is a measured result.

## Resuming
Swarms credits ran out (HTTP 402, purchased balance below the $1.00 minimum), so the hypothesis/gap
fixes (Opus returned empty output under the ~1000-token cap; all tiers now lead with Haiku) are
untested live. To resume: add credits, set the key as a network secret for api.swarms.world, test one
biology question (about $0.15), then rerun with
`MAX_CONCURRENCY=1 python -m orchestrator.cli run-campaign --max-per-track 4 --provider swarms_cloud`,
then `python -m orchestrator.cli verify-sources`.
