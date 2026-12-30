# Handbook upkeep review — 2026-12-30

## Cycle status

Public evidence-review run [52668609035](https://github.com/DroneWuKong/drone-integration-handbook/actions/runs/52668609035) and private exact-fact run [52669390900](https://github.com/DroneWuKong/drone-integration-handbook/actions/runs/52669390900) completed successfully. The public run checked 30 registered sources, refreshed eight release feeds and 12 emerging-project entries, validated the generated site and passed exact-commit deployment verification. The private run verified the deployment before using the ledger, reconciled existing jobs, applied no facts, skipped new paid research and passed validation and publication verification.

All 30 registered sources were reachable. The source-review queue remains 37 active tasks: 27 source-content changes and 10 verification-due reviews. No task was closed merely because a source became reachable; source monitoring and factual verification remain separate.

## Published status and release cross-check

The published release watch remains:

- ArduCopter Copter-4.7.3, released 2026-11-19.
- Betaflight 2026.12.2.
- Betaflight App 2026.12.2.
- PX4 v1.18.0, released 2026-11-24.
- INAV 9.1.0.
- OpenHD v2.6.0.
- MAVLink and DroneCAN: no published release in the observed GitHub feeds.

The official Betaflight release page reports the 2026.12 series and latest version 2026.12.2, but presents the series date as December 2 while the repository tag metadata records December 10. The handbook preserves the exact repository release date already recorded and leaves the item at check-section; the date discrepancy is not silently normalized.

PX4's official v1.18 release notes describe MAVLink-signing changes, SBOM publication, new failsafes, external-link hardening and a bench test suite. These are review leads for the existing PX4 sections, not automatic compatibility or flight-qualification claims. OpenHD's official adapter guidance says exact adapter revisions and current image-driver support must be confirmed; its listed chipsets and power figures remain research leads, not hardware acceptance.

## Emerging technology watch

The watchlist refreshed without errors. Current candidates include breuerpeter/nexus nexus-uav-v0.23.0, rsasaki0109/visloc-rs v0.6.0, ReviveCoding/slam-abc-vio, lucialuka/DroneLab v1.4.2, uavmatrix/mavcraft v0.2.39, demna63/DroneHub-GCS v1.4.4, hammerill/libfpv v1.14.8, TOTON95/zephyr-dronecan and VOLTEKOVER/OmniRID-Universal-Drone-ID. Every entry remains watch-only; capability unverified. Repository descriptions, stars, tags and pushes are discovery metadata only.

## Gate and ledger status

The implementation still enforces bounded private reads, redirect rejection, partial-snapshot discard, sanitized public export, exact-statement-v2, two isolated researcher/verifier packets, exact statement-and-scope agreement, primary-source snapshot rechecks, independent publishers for performance/compatibility claims, protected targets, publication holds and revision history.

The non-renewing trial ended 2026-10-16. The ledger reports 46 lifetime reservations, zero in the preceding 24 hours, 27 durable specifications, 20 abstentions, one contradiction and 11 unchanged unresolved jobs. Eight response lookups remain HTTP 401. No paid request, trial renewal, duplicate replacement or private-source export was attempted.