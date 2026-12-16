# ADR-0001: Ship v1 as a local-first LAN web app

- Status: Accepted (2026-12-02, product owner deferred the choice to the design team)
- Date: 2026-12-02

## Context

v1 must be installed locally in a single shop, and the design must port cheaply to multi-tenant web later. Shops lose power and internet often. A typical shop has a counter PC, one or two layout PCs, and staff and owner phones.

## Options

1. **LAN web app.** A Windows service on the counter PC runs the API, Postgres and a static PWA. Other devices open it in a browser over shop Wi-Fi.
2. **Desktop app** (Tauri or Electron) with an embedded SQLite file.
3. **Cloud-only web app** from day one.

| Criterion | LAN web app | Desktop app | Cloud-only |
|---|---|---|---|
| Works without internet | Yes | Yes | No |
| Several devices (layout PC, phones, floor tablet) | Yes | Hard (needs its own sync or a shared file) | Yes |
| Cost of the web port | Low (same UI and API) | High (UI shell and data layer change) | n/a |
| Installer complexity | Medium (service + DB + firewall) | Low | None |
| Ops burden for us | Low | Low | Highest early on |

## Decision

Option 1. A desktop wrapper can still be added later as a thin kiosk shell around the same UI if shops want an icon on the desktop.

## Consequences

- The installer must register a Windows service, open a firewall port, and advertise `pbms.local` through mDNS.
- The counter PC has to stay on during business hours. We recommend a UPS during onboarding.
- If the server PC is off, the phone UI cannot record work (no client-side writes in v1).
