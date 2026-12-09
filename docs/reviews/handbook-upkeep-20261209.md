# Handbook upkeep review — 2026-12-09

## Cycle status

The public evidence-review cycle `48219008381` and private exact-fact cycle `48220236379` completed successfully. The public cycle checked 30 registered sources, refreshed eight release feeds and 12 emerging-project entries, validated the generated site and published through the exact-commit deployment gate. The private cycle connected to the durable ledger and published no factual changes.

The source-review cache contains 37 open tasks: 26 source-content changes, 10 overdue factual reviews and one unavailable source. Repository metadata remains watch-only and is not treated as proof of implementation or hardware performance.

## Repair

The Betaflight App repository moved from `betaflight/betaflight-configurator` to `betaflight/betaflight-app`. GitHub now redirects the old API route, and the monitor intentionally rejects redirects so credentials are never forwarded. This made the December 9 row retain release 2026.12.1 while reporting `unavailable (ValueError)`.

The release registry now uses the canonical `betaflight/betaflight-app` repository and records the official 2026.12 release notes and the 2026.12.1 release page as review leads. The covered handbook version remains 2025.12.1; the correction repairs metadata retrieval and does not silently upgrade a configuration or advance a factual verification date.

## Primary-source review

Official Betaflight release material confirms firmware and App 2026.12.1 were released on 2026-12-02. The 2026.12 release changes serial-port configuration, uses MSP API 1.49, resets several stored setting groups during upgrade and requires backup and post-upgrade review. These are review triggers for the existing firmware and recovery chapters, not automatic handbook claims.

The two newly observed ArduPilot page changes do not contradict the registered claims. Current Sensor Position Offset documentation still defines positive X forward, positive Y right and positive Z down, with offsets relative to the IMU or center of gravity depending on IMU configuration. Current Advanced Compass Setup still documents CompassMot as load-dependent magnetic compensation. Their content-change tasks remain open for independent review.

## Remaining blockers

- Ten factual source reviews remain overdue from 2026-11-06 until the independent exact-statement gate advances them.
- The STM32N6 manufacturer page remains intermittent in the hosted monitor. Its last successful retrieval was 2026-12-03; the December 9 attempt timed out. The public ST page was independently reachable during this audit, but that does not overwrite the hosted observation.
- Eight existing provider responses remain inaccessible with HTTP 401. Existing-only reconciliation left all 11 unresolved jobs unchanged.
- The non-renewing trial ended 2026-10-16. It has 46 lifetime reservations, zero in the last 24 hours and started zero paid requests. No renewal or replacement research was attempted.
- Private repository material remains restricted to the sanitized public export route, and publication holds are unchanged.
