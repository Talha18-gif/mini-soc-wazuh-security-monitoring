# Failed Windows Logon Detection

- **Windows event:** Security Event ID `4625` (failed logon).
- **Wazuh example rule ID:** `100100`.
- **Initial severity:** Level 5 in the sample XML. Tune severity to your environment and policy.
- **Purpose:** Identify an individual failed logon event for analyst review.

## Validation required
Inspect a real Wazuh alert JSON and verify `win.system.eventID` is the correct field path for your installed agent/manager version. Then test the rule in your lab. A single failed logon is not proof of compromise. For repeated-attempt correlation, build a separate frequency rule only after confirming stable username/source fields in your own event data.
