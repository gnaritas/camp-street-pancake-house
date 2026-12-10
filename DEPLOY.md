# DEPLOY — Camp Street Pancake House

## Topology (2026-12-10)
- Railway project: `onsmalltalk-fleet-4` = feec1b5b-1971-4b1d-8103-4629b9fc300b (env `production` = 858ed105-cfbe-4690-9aaf-f44d8812d0e0)
- Service: `camp-street-pancake-house` = 1fef3c45-12bd-4608-b54b-f8bfcc46d413
- Domain: 1988546f-dbe2-4592-89b5-205a3556d699 → **https://camp-street-pancake-house-demo.up.railway.app** (ACTIVE; `-production` host renamed away, 404s)
- GitHub: gnaritas/camp-street-pancake-house (public)
- Deploy history: 90f4cad9 (initial) → ba3427da (BREVO var-set auto-redeploy) → 7956abc6 (gallery inject) → **45dcedb5 (verify fixes: skip links, 404 canonical — current live)**
- Container serves node (railpack.json provider=node pin); /healthz 200.

## Variables
- BREVO_API_KEY: from ~/.hermes/secrets/brevo_smtp_key.txt line 2, extracted from "xkeysib" onward (len 89, sha256_12 cffe2fd40342 — hometown-pub known-good fingerprint match). Set via `railway variable set BREVO_API_KEY --stdin`; var-set auto-triggered redeploy ba3427da.

## Proofs (final container 45dcedb5, 2026-12-10)
- 22-route curl walk: all 200 (404 route → 404 custom page), content-types correct, page weights ≤426.1KB (max, _verify).
- x-robots-tag: noindex, nofollow header on every page + meta robots on all 10 pages (_verify site status PASS, fail []).
- Titles unique per page; identical NAP footer; sitemap 8 URLs; robots.txt w/ sitemap.
- Funnel lines canonical shape: OPEN (pixel /open?t=), CLICK (utm GET), CONTACT (POST /contact), MAILSENT <202612100844.63254185148@smtp-relay.mailin.fr>.
- Gallery: gph-sec marker ×1, 4 imgs, assets 4/4 HTTP 200 image.
- Render sweep: 20 shots (10 pages × desktop 1280/mobile 390), RESULT PASS fails [], overflow 0 everywhere, /visit iframe=1 (map present; gray tiles = sanctioned headless artifact). Vision battery 20/20 adjudicated CLEAN (vision-results.json) — 7 flags all misreads or within shipped sibling precedent (footer gap ≤ crepe-haven's 192px).
- Relay note: 2026-12-10 ~08:00-08:40 PST a fleet-wide transient Brevo-edge 503 window (all demo hosts 502'd; local box 0/5 then 1/1) — MAILERR lines in logs are that window; recovered, v1 303 + MAILSENT proven after.

## Bookkeeping (lane.db, sites_agency_state.py)
- deploys row: project/service/gh/origin/built=2026-12-10/preview_url set; services row 1fef3c45 slug+label set.
- export ran: links_live 8, links_test 5, deploy_state 177 slugs, preview_urls 121, service_ids 176; verify IDENTICAL ×5 rc=0.
- tz: America/Chicago seeded (tz_gate set, source = press address); stamp 2026-12-10T07:30:00-06:00.

## Redeploy recipe
`cd /Users/rleon/.hermes/projects/websites/sites/camp-street-pancake-house && railway up -d -y -e production`, poll `railway deployment list -p feec1b5b-... -s 1fef3c45-... -e production --json` to SUCCESS on a NEW id, then re-prove: /healthz 200, x-robots-tag header, /open?t= 200 gif 43B.

## Pitch state
NOT SENT as of build completion. Kit staged check-only (see PITCH.md in lane root when fired). Ledger untouched until send.
