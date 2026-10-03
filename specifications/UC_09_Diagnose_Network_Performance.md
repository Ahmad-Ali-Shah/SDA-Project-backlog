# Use Case UC-09: Diagnose Network Performance (Wi-Fi Ping, Jitter And App Attribution)

## Use Case Details

- **Use Case Name:** Diagnose Network Performance (Wi-Fi Ping, Jitter And App Attribution)
- **Scope:** NetShield LAN Sentinel Desktop Application
- **Level:** User-Goal
- **Primary Actor:** User (Student / Lab Device Owner) And Network Administrator

## Stakeholders and Interests

- **User (Student / Lab Member):** Demands immediate, transparent diagnosis of network degradation (lag, ping spikes, buffer bloat) and actionable guidance.
- **Network Administrator:** Needs standardized endpoint diagnostic metrics to eliminate frivolous network tickets and identify rogue endpoint saturation.

## Pre-conditions

1. User machine has an active network interface.

## Main Success Scenario

| Actor Action |
| :--- |
| 1. User launches the Network Diagnostic Sentinel and selects 'Run Multi-Tier Diagnostic'. |
| 2. System dispatches a burst of 10 ICMP/UDP echo probes to measure local link latency, jitter, and packet loss. |
| 3. System dispatches parallel probes t measure WAN uplink round-trip time and packet loss. |
| 4. System computes statistical metrics: Minimum RTT, Maximum RTT, Average RTT, Jitter standard deviation, and Packet Loss percentage. |
| 5. System queries active OS socket bindings  and maps socket counts to running application processes. |
| 6. System correlates the latency spike with process socket volume, isolating whether the root cause is local Wi-Fi interference, ISP congestion, or local background app bandwidth hogging. |
| 7. System renders the diagnostic dashboard with color-coded health indicators (Green/Yellow/Red) and specific root-cause remediation advice. |

## Extensions


## Post-conditions

1. Diagnostic metrics (RTT min/avg/max, jitter, packet loss %, high-socket process list) are saved to local session history.
2. Root-cause classification (Local Wi-Fi, ISP WAN, or Local App) is rendered to the user.
3. An optional diagnostic telemetry summary can be shared with the administrator for troubleshooting.

## Special Requirements

1. Diagnostic execution sweep must complete within 3.5 seconds.
3. UI graph must render real-time ping wave.

## Technology and Data Variations List

1. Desktop Application
