#!/bin/zsh
cd /Users/nvchinta/.kiro/crew/workspace/interview-prep
W=project-metadata-work; D=project-metadata
run(){ n=$1; shift; echo "== $n"; python3 $W/_tools/lint_metadata.py --line $n "$@" 2>&1 | tail -1; }
run fedkb $D/federated-kb
run ragas $D/ragas-evaluation
run dbrd $D/dynamic-brd
run mewt $D/mewt
run rheem-a $D/rheem/README.md $D/rheem/00-context.md $D/rheem/01-jenkins-jama-sync-service.md $D/rheem/glossary.md
run rheem-b $D/rheem/02-e2e-test-framework.md $D/rheem/03-regression-pipelines.md
run infor-a $D/infor/README.md $D/infor/00-context.md $D/infor/01-spring-cloud-kafka-outbox-part-*.md $D/infor/glossary.md
run infor-b $D/infor/02-lfso-defects-part-*.md
run infor-c $D/infor/03-erp-rest-apis-jenkins-part-*.md
run infor-d $D/infor/04-web-workers-dashboard.md
