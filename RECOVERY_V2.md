# GAIDLY V2 — Next.js evidence recovery
V1 run 49498193695 completed both jobs; verified both artifact ZIP digests.
- production-metadata-v1 16858641559: SHA256 b65f5b0b9607c55d02243d9134ca0396ac158d4ce491dc97c6dc2c36d89fd4f2
- provisional-build-lock 16858766808: SHA256 4244cecf3d0782fa847d65cae1ae1cc532de5c9a1f0ee3768f6fca0f7015e8e7
V1: 45 GETs, 262 edge observations, 10 successful HTML pages, 34 asset observations, no JS/CSS records, 0 maps tested successfully. All ten HTML records contain /_next/ and __next_f. Strong evidence of Next App Router/RSC, not Vite. V1 incorrectly drops all query-bearing URLs. V2 accepts only observed static deployment/version query keys and records rejected candidates by reason; extracts Next static references from inline RSC data without executing it. The actual cause of missing scripts is subject to V2 measurement.
## Architecture
Keep root Vite baseline unchanged. Separate next-preview is independent Next App Router reconstruction with route-specific files and server/client boundaries. All implementation details inferred, not original code. Original Next version, exact bundler, JS module boundaries, CSS tokens, runtime, server actions and APIs are HOLD until measured. No original legal content, media, source code, secrets or backend access. No form writes.
## Acceptance
V2 workflow downloads and preserves original V1 evidence and lockfile. Generates new lock for Next preview and checks production build. Audit records public metadata only, hashes, candidate JS module IDs and CSS features; no original source bodies are retained or published. No deployment. CI evidence is written to cumulative branch only if both jobs pass and branch head matches run SHA. An empty or bounded scan does not prove source maps are absent.
