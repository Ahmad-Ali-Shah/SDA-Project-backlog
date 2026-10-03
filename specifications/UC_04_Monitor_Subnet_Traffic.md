# Use Case UC-04: Monitor Subnet Traffic

## Use Case Details

- **Use Case Name:** Monitor Subnet Traffic
- **Scope:** NetShield Desktop Application
- **Level:** User-Goal
- **Primary Actor:** Network Administrator (IT / Proctor)

## Stakeholders and Interests

- **Network Administrator:** Demands real-time visibility into subnet bandwidth utilization and instant alerts on DDoS/packet flood anomalies.
- **Network Users:** Depend on stable network availability free from bandwidth hogs and network storms.

## Pre-conditions

1. NetShield is permitted to the active local network interface.
2. Anomaly detection baseline thresholds are defined in configuration.

## Main Success Scenario

| Actor Action |
| :--- |
| 1. Administrator activates the 'Traffic Monitor' module. |
| 3. System displays real-time visual throughput graphs (bytes/sec, packet rates) per active subnet endpoint. |
| 4. Administrator configures or adjusts traffic anomaly sensitivity thresholds (e.g. >500 pkts/sec or >20 MB/s per host). |
| 5. System evaluates continuous traffic flows against the baseline threshold model. |
| 6. Upon detecting an abnormal traffic spike, system highlights the offending host in red, emits an audio alert, and records the anomaly in the event stream. |

## Extensions


- **6a. Anomaly matches denial-of-service / rogue flood pattern:**
  - 6a.1. System offers one-click shortcut to invoke UC-02 (Quarantine Rogue Device) against the offending host.
  - 6a.2. Administrator confirms isolation shortcut or dismisses alert.

## Post-conditions

1. Bandwidth utilization counters (packets/sec, bytes/sec) are sampled and displayed in real time.
2. Anomaly detection engine evaluates traffic against baseline rates and triggers warnings on threshold breaches.

## Special Requirements

None

## Technology and Data Variations List

Desktop Application
