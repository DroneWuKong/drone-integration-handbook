# Handbook upkeep review — 2026-12-23

## Cycle status

Public evidence-review run [51234789451](https://github.com/DroneWuKong/drone-integration-handbook/actions/runs/51234789451) and private exact-fact run [51235822797](https://github.com/DroneWuKong/drone-integration-handbook/actions/runs/51235822797) completed successfully. The public run checked 30 registered sources, refreshed eight release feeds and 12 emerging-project entries, validated the generated site and passed exact-commit deployment verification. All 30 registered sources were reachable. The private run verified the deployed revision before reading the durable ledger, started no paid work, made no factual publication and passed validation and deployment verification.

The open source-review queue contains 37 tasks: 27 source-content changes and 10 overdue factual reviews. There are no unavailable-source tasks. Source fingerprints open review work; they do not verify or invalidate a claim by themselves.

## Source-grounded maintenance

ITU-R P.525-5 (November 2024) remains the in-force recommendation. Its official English PDF retains Annex section 2.3, equation 6, with frequency in MHz and distance in km. The catalog page changed its monitored representation on 2026-12-22 without a new recommendation. Monitoring now uses the stable official ITU PDF while the reader-facing catalog citation, 2026-10-01 access date, claim verification dates, scope and revision history remain unchanged. The existing source-content review task is not silently closed.

OpenHD's current adapter guide and Albatross adapter guide are now explicit review leads for the OpenHD integration and datalink sections. Both remain research leads only. Listed chipsets, adapter names, power figures and repository metadata are not hardware acceptance or verified performance.

The current release watch remains ArduCopter 4.7.3, Betaflight 2026.12.2, Betaflight App 2026.12.2, PX4 1.18.0, INAV 9.1.0 and OpenHD 2.6.0. MAVLink and DroneCAN have no published GitHub release in the observed feeds. Covered handbook versions and factual verification dates remain unchanged pending exact-statement review.

## Emerging projects

The watchlist refreshed without search or release-query errors. Current candidates include px4-ros2-drone-nav 0.10.0, Kestrel Autonomy 0.1.0, visloc-rs 0.6.0, MAVCraft 0.2.34, libfpv 1.11.0, offcourse 0.2.0, VIO Core and an OpenVINS/D455 macOS project. Every entry remains `watch-only; capability unverified`. Descriptions, stars, release tags and recent pushes are discovery metadata, not evidence of hardware capability.

## Independent publication gate

The implementation continues to require the `exact-statement-v2` protocol, exactly one isolated researcher packet and one verifier packet, exact statement and scope agreement, primary-source snapshots that still hash to the reviewed material, and independent publishers for performance or compatibility claims. Protected targets and publication holds remain blocked, and every accepted change must append revision history. Private API reads remain bounded, reject redirects, discard partial snapshots and defer both factual publication and paid dispatch if the private ledger is incomplete.

## Durable-ledger safeguards

The non-renewing trial ended 2026-10-16. The ledger still records 46 lifetime reservations, zero reservations in the preceding 24 hours and 27 durable specifications. Existing-only reconciliation started zero paid requests and left 11 unresolved jobs unchanged. Eight response lookups still return HTTP 401. Twenty abstentions and one contradiction remain publication holds. No trial renewal, duplicate replacement request, private-source export or hardware-performance inference was attempted.
