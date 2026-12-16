# Lab Architecture

## Components
1. **Monitored endpoint:** Your own Windows 11 laptop or a Windows VM that you control.
2. **Wazuh agent:** Collects configured endpoint telemetry and forwards events to the Wazuh manager.
3. **Wazuh manager:** Decodes events and evaluates rules.
4. **Wazuh indexer and dashboard:** Store/search indexed data and present alerts for analyst review.

## Event flow
Windows Security log → Wazuh agent → Wazuh manager/rules → Wazuh indexer → Wazuh dashboard → analyst investigation.

## Resource note
The laptop reported for this project has 8 GB RAM. A full all-in-one Wazuh virtual machine plus Windows host workloads may be constrained. Check the current official Wazuh minimum requirements before allocating VM memory and disk. Do not disable endpoint protections to make the lab run.
