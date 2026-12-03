# Hand-over v1 (infor-a)

## Files and sizes (bytes)
   12439 ../../project-metadata/infor/00-context.md;   80174 ../../project-metadata/infor/01-spring-cloud-kafka-outbox.md;   71532 ../../project-metadata/infor/02-lfso-defects.md;   83294 ../../project-metadata/infor/03-erp-rest-apis-jenkins.md;   60142 ../../project-metadata/infor/04-web-workers-dashboard.md;    3316 ../../project-metadata/infor/README.md;    6681 ../../project-metadata/infor/glossary.md;  317578 total;

## Lint
`lint_metadata.py --line infor-a` on README.md, 00-context.md, 01-spring-cloud-kafka-outbox.md, glossary.md: 0 violations. Allowed public names added: CloudSuites, SoHo, LoadBalancer, InfoWorld, ShedLock and similar (allow-terms.txt).

## Prep points skipped and why
Ownership, who-did-what, interview-room rules, safe-mode coaching, number-strength verdicts, review logs and the "things only you can answer" lists (see coverage-map.md, status "skipped: ownership or coaching").

## Facts not recorded in any source
Real values for items the prep marks as unconfirmed (exact pilot date, real partition counts, real alert thresholds, whether the pilot reached production, sync or async replication). The text states the prep's model values and says "model" where a value is a model value.

## Design details added beyond the prep files
Eight details were added in round 1 (see response-round-1.md): attempts counter, hand-run parked status, UUID idempotency key, conditional update on the shift version, derived storage upper bound, pipeline stage list, flows H to K, environment table, glossary terms. Round 2 adds more (see response-round-2.md). README quotes the four resume bullets from the prep overview. 00-context.md also repeats overview context (company, team, timeline) for all four projects; the other lines' project facts appear only as one-line summaries.
