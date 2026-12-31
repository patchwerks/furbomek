# Sheet 04 — Control path blueprint

**2026-10-28 correction:** Eight bounded chassis actions already passed the recorded USB/RF bench slice. The proposed head extension is PC Hermes/MCP -> USB handheld/RF bridge -> existing robot Mega -> onboard H-bridge -> two motor wires. No cable returns from head to handheld; no person operates runtime controls. Head actions remain unimplemented. Older new-gateway/authenticated-link labels below are architectural goals, not deployment evidence. [Sheet 08](08-head-direct-drive.md) is authoritative for the new head path.

Companion image: [04-control-path-blueprint.png](./04-control-path-blueprint.png)

## Purpose

Define control authority, failure containment, and the transition from legacy controllers to an untethered robot-mounted gateway.

## Current versus final paths

| Path | Status | Runtime authority |
|---|---|---|
| PC USB -> handheld electronics/RF -> guarded robot Mega | Existing eight-action supported chassis path; head extension proposed | Electronic bridge only; no human button/knob authority |
| Yellow box/buttons/knob -> head motor | Legacy/observed | None in final normal operation |
| Stock USB/WLAN development path | Reference/bench | Characterization and controlled development only |
| Offboard Linux gateway service -> authenticated wireless link | Proposed | Validates semantic requests, identity, schema, mode, rate, lease |
| Existing Mega/radio + proposed onboard H-bridge | Existing local control role; head extension unqualified | Local TTL, interlock, STOP, PWM and driver disable |
| Internal motion/head controller links | Proposed/measured later | Short, enclosed, serviceable; no external legacy control cable |

## Command lifecycle

1. Hermes requests a named qualified action; new head-action names/presets must be implemented before they are exposed as tools. Do not interpret this document as a currently runnable head command or arbitrary speed/duration API.
2. The offboard service validates identity, schema, policy, state, rate, mode, and lease.
3. The authenticated wireless protocol carries a version, sequence, action bounds, TTL, and integrity protection.
4. The robot-mounted gateway revalidates, acknowledges, and translates the action to local high-level motion/head commands.
5. Local watchdog and TTL stop the action whether or not a later packet arrives.
6. Telemetry and audit logs record request, decision, acknowledgement, expiry, stop, and fault.

The physical gateway—not Hermes and not the offboard service—owns last-line stop behavior.

## Failure matrix

| Failure | Required local outcome |
|---|---|
| Hermes or offboard service exits | Current TTL expires; gait stops; head outputs release |
| Wireless link disappears | Robot gateway enters defined safe state locally |
| Duplicate/stale/corrupt command | Reject; no extension of prior motion |
| Head forward/reverse conflict | Hardware and firmware reject/release |
| Video/OBS loss | Control applies its own policy; video is never the stop transport |
| Gateway MCU reset/brownout | Outputs default inactive; motion controller watchdog stops |
| Physical cutoff activated | Actuator power removed without software |

## Network boundary

Robot WLAN must not be routed directly to the public internet. Use per-device identity, replay protection, key rotation/revocation, least-privilege firewalling, and a separate maintenance path. Radio range is not a safety guarantee; test degraded links and total loss.

## Sources

- [Freenove default control paths](https://docs.freenove.com/projects/fnk0031/en/latest/fnk0031/codes/tutorial/Default_Functions.html)
- [Freenove programming guide](https://docs.freenove.com/projects/fnk0031/en/latest/fnk0031/codes/tutorial/Programming.html)
- [systemd watchdog documentation](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html)
- [MAVLink heartbeat protocol as a reference pattern](https://mavlink.io/en/services/heartbeat.html)

## Stop conditions

Do not connect Hermes until simulator, replay/stale rejection, watchdog, TTL, STOP priority, and real loss-of-link tests pass. Do not call an offboard Linux process an “isolated microcontroller gateway.”
