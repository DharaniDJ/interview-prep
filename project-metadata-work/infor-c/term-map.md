# Term map (infor-c)
| Internal term or identifier in sources | Words used in DELIV |
|---|---|
| wfm-erp-integration-service | the integration service |
| payroll-sync-service | the payroll sync service (from the outbox project) |
| ImportJobService, ImportWorker, MappingService, TimecardExportService, ProblemHandler | the job service, the import worker, the mapping service, the export service, the error handler |
| VolumeDriverController, VolumeDriverBatch, RawVolumeRow | the batch controller, the batch envelope, a raw row |
| import_job, import_job_row, import_job_error, idempotency_key, timecard_export, pay_code_map | the job table, the raw-row table, the error table, the idempotency table, the export table, the pay-code mapping table |
| /v1/employees etc. (route paths) | described in words: "a PUT on one employee by the ERP's id" |
| Idempotency-Key | the idempotency-key header |
| QUEUED, RUNNING, COMPLETED, COMPLETED_WITH_ERRORS, FAILED | queued, running, completed, completed with errors, failed |
| UNKNOWN_ORG_UNIT, BAD_DATE_TIME, NOT_ON_15_MIN_BOUNDARY, OFFSET_NOT_VALID_FOR_STORE, BAD_VALUE, EMPTY_ROW | row error codes described in words |
| NEW, CORRECTION, VOID (changeType) | new, correction, void (change types) |
| wfm.employees.write etc. | scope per resource and verb |
| RUN- prefix | a unique per-build prefix |
| quarantine, merge, nightly (test tags) | the quarantine tag, the merge tag, the nightly tag |
| develop | the main development branch |
| Jenkinsfile, pom.xml, app, api-tests, Dockerfile, deploy-qa.sh, wait-version.sh | the pipeline file, the root build file, the service module, the API-test module, the image recipe, the deploy script, the version-wait script |
| git.properties, git.commit.id, abbrevLength | the build-time commit file, the commit id, the short-id length |
| beforeAgent, withCredentials, waitForQualityGate, disableConcurrentBuilds | Jenkins pipeline options described in words |
| Dharani Chinta | (omitted: person) |
| ST-0412, E10023, TC-88412 etc. | example ids described generically |
