import sys
E=[
("M1","infor/00-context.md",76,"master's degree","graduate degree"),
("M2","infor/03-erp-rest-apis-jenkins-part-1.md",36,"master data","reference data"),
("M4","mewt/03-account-verification-log-pipeline.md",413,"The prep names no percentile","The goal names no percentile"),
("M5","mewt/04-backend-monorepo-aws-sam.md",315,"The final resume note speaks of","The final summary says"),
("M6","mewt/04-backend-monorepo-aws-sam.md",314,"Another figure in circulation","Another figure given"),
("P1","mewt/03-account-verification-log-pipeline.md",412,"Another figure in circulation","Another figure given"),
("P1","mewt/02-onboarding-pub-sub.md",370,"Other figures in circulation","Other figures given"),
("M7","rheem/01-jenkins-jama-sync-service.md",744,"The interview answer says every few seconds","A shorter description says every few seconds"),
("P1","rheem/01-jenkins-jama-sync-service.md",745,"The prep figure of about 520 calls","The figure of about 520 calls"),
("M8","dynamic-brd/01-dynamic-brd-part-2.md",421," (recorded in the project work log, not in the design notes)",""),
("M8","dynamic-brd/01-dynamic-brd-part-2.md",422," (recorded in the project work log)",""),
("M9","federated-kb/01-ingestion-pipeline-part-2.md",202,"Index team buckets, copy to ours | Copy to ours | Data source limit; our metadata","Index team buckets, copy to the pipeline's buckets | Copy to the pipeline's buckets | Data source limit; the pipeline's metadata"),
("M9","infor/03-erp-rest-apis-jenkins-part-2.md",200,"Our internal id","The service's internal id"),
("M10","infor/01-spring-cloud-kafka-outbox-part-2.md",534,"from your own event","from its own event"),
("M10","infor/01-spring-cloud-kafka-outbox-part-2.md",534,"reading your own writes","reading its own writes"),
("M11","federated-kb/01-ingestion-pipeline-part-2.md",271,"input you do not own","input from another team"),
("M11","dynamic-brd/01-dynamic-brd-part-2.md",432,"keys you use","keys in use"),
("M12","infor/04-web-workers-dashboard.md",182,"This mapping is a design detail that fits the data.","This mapping fits the data."),
("C1","infor/02-lfso-defects-part-2.md",112,"; which classes sit in which is inferred from the areas the six defects touched",""),
("C2","rheem/00-context.md",159,'The original resume bullet says "reducing test status update latency by 60%". The reworded bullet says "next day to ~3 minutes". The 60% is against','One statement gives next day to about 3 minutes; the other gives 60% lower latency. The 60% is against'),
("C2","rheem/01-jenkins-jama-sync-service.md",734,"The reworded bullet says about 3 minutes; the original resume bullet says 60%","One statement gives about 3 minutes; the other gives 60% lower latency, against the polling version (about 8.5 to about 3.4 minutes)"),
("C2","rheem/00-context.md",165,"alternative bullet and speech","another description"),
("C2","rheem/00-context.md",165,"An another description","Another description"),
("C2","rheem/01-jenkins-jama-sync-service.md",743,"alternative bullet and speech","another description"),
("C2","rheem/01-jenkins-jama-sync-service.md",743,"An another description","Another description"),
("P1","ragas-evaluation/01-ragas-evaluation-gate-part-2.md",74,"; this is inferred from those two facts",""),
("P1","ragas-evaluation/01-ragas-evaluation-gate-part-2.md",266," (inferred)",""),
("P1","infor/02-lfso-defects-part-2.md",48,"You cannot schedule","A team cannot schedule"),
]
log=[]
for tag,f,n,old,new in E:
    L=open(f).read().split("\n")
    s=L[n-1]
    if s.count(old)!=1: print("FAIL",tag,f,n,old,s.count(old)); continue
    L[n-1]=s.replace(old,new); open(f,"w").write("\n".join(L))
    log.append(f"| {tag} | {f}:{n} | {old or '(none)'} | {new or '(deleted)'} |")
open("../project-metadata-work/_tools/fixlog.txt","w").write("\n".join(log)+"\n"); print(len(log))
