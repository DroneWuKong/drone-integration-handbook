# Handbook upkeep review — 2026-12-02

## Cycle status

The inspected public `evidence-review-queue` run (`46800926370`) and private `evidence-fact-research` run (`46801915987`) completed successfully. The public run checked 30 registered sources, refreshed eight release feeds and the emerging-project search, validated the generated site and published through the fast-forward deployment gate. The private run connected to the durable ledger and published no factual changes.

The non-renewing research trial remains expired (2026-10-16). It has 46 lifetime reservations, no reservations in the last 24 hours and started no paid requests. Existing-only reconciliation left 11 jobs unchanged. Eight stored response IDs still return provider HTTP 401, so their results cannot be retrieved with the currently configured provider credentials. They were not retried, replaced, refunded or treated as verified.

## Repairs

- Source-monitor tasks now resolve a prior `source-unavailable` incident after a successful retrieval and resolve `verification-due` only after the versioned evidence registry advances the source review date. Content-change tasks remain open for review. Previously, cleared transient conditions stayed in the queue indefinitely.
- The NXP i.MX 95 citation retains its original public landing-page link, while monitoring can use NXP's HTTPS data-sheet portal, which is less dependent on product-page routing. Switching monitored bytes opens a content-change review; it does not advance the factual review date. A proposed alternate ST route succeeded locally but still timed out on the GitHub-hosted production runner, so it was removed instead of claiming a repair that was not reproduced in production.
- Emerging-project discovery now requires an explicit UAS, flight, autopilot or navigation anchor after the broad query match. A generic GStreamer robotic-arm console can no longer displace a drone-relevant project merely because it is recently active.
- Changes to the source checker or evidence registry now trigger the public evidence-review workflow. Previously, those two inputs could merge without immediately exercising the hosted source monitor, leaving production-only routing failures to the next nightly run.

## Current primary-source review

Primary pages checked on 2026-12-02 still support the scoped statements for Hailo-8, Benewake TFmini-S/Plus, MAVLink serialization/common definitions/signing, Betaflight 2025.12 Position Hold, OpenHD adapter families, PX4 v1.17 Offboard, STM32N6x7 versus N6x5, and the i.MX 95 NPU. This review did not directly rewrite claims or advance their verification dates: exact factual publication remains behind the repository's independent researcher/verifier gate.

Notable version scope remains unchanged: the handbook covers ArduCopter 4.7.1 while 4.7.3 is observed, PX4 v1.17.0 while v1.18.0 is observed, and Betaflight 2025.12 while 2026.6.2 is observed. Release metadata is a review trigger, not upgrade approval or hardware-performance evidence.

## Remaining blockers

- Ten factual source reviews remain overdue from 2026-11-06 until the independent exact-statement process advances them.
- The ST STM32N6 landing page remains intermittently unavailable to the production runner. Its last successful automated retrieval was 2026-11-26; current ST primary documentation was inspected separately, but that does not reset the automated or factual-review status.
- Eight existing provider responses remain inaccessible with HTTP 401. Correct access to the original provider project is required; paid research must not be renewed or duplicated to work around that failure.
- Repository descriptions, stars, releases and push dates remain watch metadata only. Private repository material remains restricted to the existing sanitized export route, and publication holds are unchanged.
