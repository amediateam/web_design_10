# GAIDLY V1 — evidence-first baseline
Date: 2026-12-15. Target: https://www.gaidly.com/
Repository was empty before initialization. Direct container curl failed DNS resolution (curl exit 6); indexed public HTML text was accessible. Raw HTML, JS, CSS and source maps have not yet been retrieved. Do not infer Vite, React, lazy chunks or router from the brief alone.
## Public route evidence
- / — navigation, hero, travel cards, press strip, planner preview, creator showcase, destination explorer, feature showcase, waitlist, counters, device preview, newsletter, footer and cookie preferences.
- /about, /blog, /help, /terms, /privacy, /eula
- /blog/introducing-events-on-gaidly, /blog/your-trip-in-your-pocket, /blog/from-saved-reels-to-a-real-trip
- /articles/troubleshooting
- Features and Creators links resolve to the home page in indexed view; original anchor IDs HOLD.
- App Store destination: https://apps.apple.com/us/app/gaidly-trip-planner-guide/id6737782347
- Example public asset URL: /home/hero/app/japan-thumb.webp (not copied).
## Status
OBSERVED_PUBLIC_UI: sections and route examples only. INFERRED: all new React components, styles, route definitions and local interactions. HOLD: framework, original module graph, sourcemap availability, source names, animation, actual API and request schemas, locales, original visual parity, original legal content, backend, original build. No original code claimed recovered. No copied images or legal content. No live form submits.
## Method
Run python3 scripts/audit.py --output evidence/audit.json. Bounded same-origin GET, no credential use, stop on 401/403/429, honor robots, no execution of bundles. Inspect explicit sourceMappingURL, SourceMap headers, adjacent .map for discovered scripts, literal JS dependency references, HTML preload/script links. Regex candidates are not AST-confirmed module boundaries. Report hashes, MIME, status, framework markers and map validation counts; do not publish map contents, inline script bodies, or source code. An unavailable map is not proof no map exists.
Vite + React is the requested provisional target, not a finding. Next.js migration deferred until the original architecture is known. Dependencies are new, not original versions. No production deployment.
