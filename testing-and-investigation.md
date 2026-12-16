# Testing and Investigation Procedure

## Test objective
Verify that a failed Windows logon event from your own authorized endpoint is collected and can be identified by a custom Wazuh rule.

## Controlled test
1. Confirm the Wazuh agent is Active.
2. Confirm Windows Security events are being collected.
3. On your own test endpoint only, perform a small number of controlled sign-in failures using a test account. Do not repeatedly guess passwords or test another person's account.
4. Locate the resulting Windows Security event (commonly Event ID 4625) in Wazuh.
5. Inspect the actual alert JSON. Confirm the event ID and source field names present in your environment.
6. Install/adjust the example rule in `wazuh/rules/local_rules.xml` only after validating those field names.
7. Restart/reload the Wazuh manager as directed by the official custom-rules documentation, then repeat one controlled test.
8. Confirm the alert is generated and record the rule ID, timestamp, agent, event ID and relevant sanitized evidence.

Official rule documentation: https://documentation.wazuh.com/current/user-manual/ruleset/rules/custom.html

## Investigation notes
- **Alert:** What rule fired? What severity and timestamp were shown?
- **Investigation:** Which endpoint and account context were involved? Was the event expected or unexpected?
- **Evidence:** Record the alert JSON fields, event ID, timestamp and sanitized source details.
- **Response:** For a real unauthorized attempt, follow organizational policy: verify the user, preserve logs, notify the responsible administrator, and consider account protection actions. Do not automatically block an IP based on one event.

## Record actual results
Write down only what you observed. If the test did not trigger, document the failure and troubleshooting rather than claiming success.
