# Installation Guide

## Before starting
- Use only a computer or VM you own or are authorized to monitor.
- Check available disk space and current Wazuh hardware requirements.
- Keep Windows and VirtualBox updated.
- Do not expose the Wazuh dashboard or manager ports directly to the public internet.

## Recommended beginner approach
1. Open the official Wazuh Quickstart: https://documentation.wazuh.com/current/quickstart.html
2. Choose the deployment method supported by your available hardware. The Wazuh quickstart commonly uses an all-in-one deployment for a small lab; verify current requirements first.
3. Install the Wazuh central components following the official instructions exactly.
4. Sign in to the dashboard using the credentials created during installation. Store credentials securely; never commit them to GitHub.
5. In the dashboard, use the agent deployment instructions to select Windows and generate the agent enrollment/configuration command for your manager address.
6. Install the Wazuh agent on your own Windows 11 endpoint. Use the current official Windows agent guide: https://documentation.wazuh.com/current/installation-guide/wazuh-agent/wazuh-agent-package-windows.html
7. Start the Wazuh agent service and verify that the endpoint appears as **Active** in the dashboard.
8. Confirm that events are arriving before configuring custom detections.

## Evidence to capture
- Dashboard landing page (hide sensitive details).
- Agent list showing the endpoint as Active (redact hostname if desired).
- An actual Windows security event visible in Wazuh.
- Custom rule loaded successfully and a test alert generated.

## Troubleshooting checklist
- Confirm endpoint and manager can communicate on the lab network.
- Confirm the agent address and enrollment settings are correct.
- Check that the Wazuh agent service is running.
- Review agent and manager logs for errors.
- Confirm the relevant Windows event channel is configured for collection.
- Compare the event's actual JSON fields with the fields used in your custom rule.

Do not copy commands from old videos blindly; Wazuh installation and enrollment instructions can change. Prefer the current official documentation.
