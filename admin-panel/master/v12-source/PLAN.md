# v12 plan — modify all 17 canvas pages (owner, 27 Nov: "01 thi 17 badha modify kri do", "each page check, kasu rahi na jay")

Canvas: https://claude.ai/artifact/LryATCfbrsGsyoKwr76pJ5 (Design). Base version 1795718458-92fa == scratchpad/canvas11/project (my v11 publish, no owner edits).
Pipeline (v11): master prototype v11/meldi-admin-master.html → v12/build12.py patches (ext12.js + ext12.css) → v12/master12.html
 → copy to render/site/master6.html (served at :8765 by ?) → render/exp12.js (SP list incl. new boards) writes raw snapshots
 → v12/mkcanvas12.py (from v11/mkcanvas11.py) → canvas12/project → Artifact publish (url, root, changed files only + canvas.json + admin.css).
Live code for feature check: scratchpad/live (origin/development b221b9f). Strings: scratchpad/strings-all.txt.
rev5 design (approved direction): design repo admin-panel/rev5.

Gaps to add (live has, canvas lacks):
01 login: pw-change (first login), mfa enrol (key + 3 steps), recovery codes (8) show
02 dash: «ઝડપી કામ» quick actions; search result groups; rev5 «આજે કરવાનું» list
04 regs: rev5 day strip with day counts; sticky status/eye; bulk select bar + bulk seva assign + result; photo add (evidence kind); seva assign dialog; cancel w/ reason exists; notes add; history; CSV/PDF; column chooser
05 ctrl: warn %, date overrides (+ dialog), reconciliation, change history, zero-limit confirm, availability (read-only)
06 msgs: WhatsApp campaigns list + detail (import/map/review/approve/start), WhatsApp groups page
08 pad: month view, conflict warning, calendar add sheet (Google/.ics), edit
09 dev: archive/restore, similar check (not-same), link/unlink registration, profile tabs
12 teams: team detail (needs grid, leaders, coordinators, roster, attendance, history, sheet, close/reopen), attention list
14 fest: QR scan dialog, rev5 day rings
15 reps: daily table, festival-day table, village, staff, CSV/print (check)
16 sets: settings keys + form fields, site status (read-only), roles matrix, reset password/MFA, recovery codes regenerate
17 states: idle-session dialog, offline, stale, feature off, not found, denied
