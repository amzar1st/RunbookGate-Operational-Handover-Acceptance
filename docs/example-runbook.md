# RunbookGate example service handover

This fixture describes a fictional service. It is documentation evidence, not execution evidence.

## Deploy
Prerequisites: Node.js 22, a configured staging environment and access to the service repository. Run `npm ci`, then `npm run build`. Deploy the `dist/` directory to the staging host. Set `APP_ENV=staging` in the host settings. Check `/health` returns HTTP 200 before switching traffic. If the health check fails, keep the previous release active and inspect the host logs.

## Rollback
Record the previous release identifier before deploying. If errors rise or `/health` stops returning HTTP 200, select the previous release in the hosting dashboard and restore it. Verify `/health` returns HTTP 200 and run a read-only smoke check. Notify the incident channel and record the failed release identifier. Do not reverse database migrations without a reviewed backup restoration plan.

## Maintenance
The service owner checks error logs weekly. Before upgrading dependencies, create a staging build, run tests, and compare the health endpoint. Escalate persistent failures to the designated client operator.
