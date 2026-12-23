# Playbook: Set Up Automated Server Monitoring

**Freshness:** evidence reviewed 2026-12-23 · versions stated: none stated · docs checked: 2026-12-23 (the CloudWatch free allowance and unit prices, from AWS pricing excerpts; IAM permission names, SNS and S3 behaviour were not checked)

## WHY

Every client with a server needs to know if disk space, CPU, or memory is running critically low, before it causes an outage. Manual checking does not scale and gets forgotten.

## WHAT This Playbook Delivers

An automated monitoring script that checks server health on a schedule, uploads logs to durable cloud storage, pushes metrics to a dashboard, and sends an email alert if thresholds are exceeded. Zero manual intervention required after setup.

## Prerequisites

An EC2 instance or equivalent Linux server with AWS CLI installed and configured. An S3 bucket for log backup. IAM permissions scoped to exactly this
 task, nothing more.

## Steps

1. Create an IAM user with least privilege access limited to S3 PutObject, CloudWatch PutMetricData, CloudWatch PutMetricAlarm, SNS Publish, and CloudWatch Logs PutLogEvents. Never use root or an overly broad policy. Where the server is an EC2 instance, an instance role avoids storing a key on the host at all (not rechecked against AWS documentation in this review).

2. Create an S3 bucket dedicated to this client's logs, named clearly with the client identifier.

3. Create an SNS topic and subscribe the client's designated contact email for alerts.

4. Write the monitoring script following the pattern in templates, adjusting the disk threshold and server name for this specific client.

5. Test the script manually first, confirming all destinations succeed: local log, S3 upload, CloudWatch metric, CloudWatch Logs.

6. Schedule the script via cron to run every 15 minutes.

7. Create a CloudWatch Dashboard visualizing the key metric. Cost check: AWS lists an always-free CloudWatch allowance of 10 custom metrics, 10 alarms and 3 dashboards of up to 50 metrics each, with a custom metric beyond it at $0.30 a month and a standard alarm at $0.10 a month, so one metric, one alarm and one dashboard per client sit inside it. Re-count if one account carries several clients.

8. Create a CloudWatch Alarm tied to the SNS topic, triggering when the threshold is exceeded.

9. Document the setup in a client-specific README.

## Guardrail Check

Before executing, confirm guardrails have been reviewed. Do not provision above t3.medium without approval, and confirm a billing alarm exists on the client account first.

## Reference Implementation

See github.com/SwitchhToDevOpsIn90/devops-journey for a complete working example.

What can be checked: the devops-journey README describes ServerWatch, a disk-usage check every 15 minutes with CloudWatch alarms, and the repository holds its helper scripts (`multi-check.sh`, `system-info.sh`). Not verified in this review: that the schedule fired and the alarms notified; there is no session log for the monitoring build in `session-logs/`. Treat the steps as proven only to the extent the README and scripts show.
