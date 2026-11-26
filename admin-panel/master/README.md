# Admin panel — MASTER design v12 (27 Nov 2026)

> **ગુજરાતીમાં:** આ એડમિન પેનલની અંતિમ (માસ્ટર) ડિઝાઇન છે. `meldi-admin-master.html` બ્રાઉઝરમાં ખોલો: ઉપર "Master v5 decisions" વિભાગ, પછી ક્લિક થતો પ્રોટોટાઇપ (ડેસ્કટોપ, ફોન, ટૅબ્લેટ), દરેક સ્ક્રીનની ગેલેરી અને અંદર Claude Code માટેનું પૂરું build brief છે. આ ફાઇલ જૂની Phase C (`../README-FOR-CLAUDE-CODE.md`) કરતાં ઉપર છે.

## v12 (27 Nov 2026) — all 17 pages checked against the live panel

Canvas version `1795720105-1d8c` (v11 = `1795718458-92fa` stays in history for rollback). 383 artboards (86 new, 168 updated). Design only.
Each page was compared with the live panel code (`development`, b221b9f, 24 Nov); what the live panel has and the design lacked was added (sample data, live wording):

- 01 લૉગિન: first sign-in — new password, authenticator enrol (key + 3 steps), 8 recovery codes.
- 02 ડેશબોર્ડ: «ઝડપી કામ» (Padhramni request, devotee list, invitations, search).
- 04 નોંધણી: rev 5 day strip (each day: people, accepted, new); sticky status column; selected rows → «સેવા ફાળવો» and CSV; photo add with consent evidence; internal note.
- 05 નોંધણી નિયંત્રણ: tabs નોંધણી સ્વીકાર / સ્વયંસેવક ઉપલબ્ધતા; warning %, date-specific limit (+dialog), count check, change history, «મર્યાદા ૦» confirmation.
- 06 WhatsApp: ઝુંબેશો (list + detail: steps, review rows, second-person approval) and WhatsApp ગ્રુપ (masked links, audited view, member status recorded by a person).
- 08 પધરામણી: મહિનો view, «કેલેન્ડરમાં ઉમેરો» (Google / .ics), «સમય ટકરાય છે».
- 09 ભક્ત યાદી: similar-devotee check, archive, link registration.
- 12 ટીમ: team detail (needs × day, people responsible, roster with move/remove, history, close team), attention list, today's attendance by team.
- 14 હાજરી: rings per day; QR scan dialog (scan never marks anyone by itself).
- 16 સેટિંગ: સેટિંગ (values + form fields), વેબસાઇટ સ્થિતિ (read-only), ભૂમિકા અને પરવાનગી, reset password, new recovery codes.
- 17 સ્થિતિઓ: session ending, offline, changed by someone else, feature off, not found, saving/saved.
Source: `v12-source/` (ext12.js/css applied to v11 by build12.py; exp12.js renders the boards; mkcanvas12.py builds the canvas).

## v11 (15 Nov 2026) — Control Centre with toggles, WhatsApp queue and recovery

Canvas version `1794729876-5c47` (v10 = `1794723459-e0db` stays in history for rollback). Design only: no code, database, flag, GitHub deployment, staging, production or WhatsApp setting was changed.

- **WhatsApp capacity never closes Seva registration** (owner decision). "નોંધણી નિયંત્રણ" now shows "નોંધણીની મર્યાદા · WhatsApp થી સ્વતંત્ર".
- **નિયંત્રણ કેન્દ્ર (new, menu કામ → second item; phone "વધુ" first):** every ON/OFF in one place as a toggle (owner, 15 Nov). Website public, emergency private, ceremony page, 7 website sections, website registration, panel intake, 7 festival days, WhatsApp sending, Emergency Stop, live/test mode, 6 modules. Levels: તરત (Admin, reason), માલિક સ્તર (Super Admin, reason + authenticator code), મોડ્યુલ (Super Admin + code, within the server limit), ફક્ત સ્થિતિ. Critical toggles need a typed word ("હા"; Emergency Stop "રોકો"). Locked toggles show why. Every change is audited and listed in the row details.
- **WhatsApp → કતાર અને ફરી પ્રયાસ (new tab):** policy banner, Meta limit vs panel budget vs 24 h customer-service window, pause / Emergency Stop, filters, message detail with timeline, retry rules; unknown results never auto-retry. Dashboard chip "WhatsApp કતાર · N રાહમાં".
- Planner "આપમેળે ભરો" shown off (approval pending).
- Spec: `spec-v11-control-centre-whatsapp-queue.md` (also embedded in the master file as brief section 0B), including the implementation note (switches move to database settings; Render env stays the upper limit) and the open owner decisions.
- `meldi-admin-all-pages.html`: every screen in one static file (299 screens) for review and sharing.

## v10 (15 Nov 2026) — ID card rebuilt, final fixes

- **ID card rebuilt** on an exact 54 × 86 mm grid (new `.idk` classes; `idFront` / `idBack` in the master file). Front: maroon header (eyebrow, emblem + temple name, મંગલારોહણ, festival and dates on two lines), gold arch photo frame overlapping the header edge, role chip, name in one line (long names get smaller), a two-column row block (સેવાનો દિવસ, ટીમ લીડર only when set), seva-colour band with seva name, SEVA number and a QR that sits fully inside the band. Back: centred rhythm, website QR panel. No letter-spacing on Gujarati. The bracket line "[કાર્ડ વિશેની સૂચના — ટ્રસ્ટ નક્કી કરશે]" is removed (owner rule: no brackets; the trust adds card instructions later). Pictures: `id-card/`.
- Phone checkboxes and tablet ID-card checkboxes: 24 px box with a 44 px hit area.
- The × next to assigned names in the planner: bigger target.
- Card distribution (Invitations step 6) on phone portrait: one card per village instead of a sideways-scrolling table.
- Step and day chip rows fade at the edge to show they scroll.

## v9 (15 Nov 2026) — touch and phone polish

- Touch targets: icon buttons 44 px, buttons 46 px (sheet and detail footers 48 px), inputs 46 px; tabs, chips, steppers, switches, links, checkboxes and rows reach 44 px on phones and tablets. Stronger focus ring; accent ring on focused inputs.
- Popups: a solid action footer with a top border (content no longer shows under the buttons); slightly wider in phone landscape.
- Bottom bar: accent bar above the current tab.
- Phone portrait: tables fit (message status, templates, reports); attendance rows show name and status first, then equal હાજર / ગેરહાજર buttons; planner rows put the seva name on its own line; audit filters in a 2×2 grid.
- Phone landscape: "વધુ" in two columns (also tablets); control rows and reports use the width better; analytics tiles no longer overlap.
- Readable "ચાલુ" pill on the tinted status card.
- Known small gaps: one text link on two boards is under 44 px; the tablet ID-card table checkbox is 24 px; the card-distribution table scrolls sideways on phone portrait.

## v8 (15 Nov 2026)

- Phones: the page name moves into the top bar (small temple name above it), so each screen gains about 50 px for the work; the dashboard keeps the full temple name.
- Laptop and tablet: the menu group (e.g. "કામ") sits above each page title.
- Login on laptop and tablet: emblem centred on the website chakra, the form on a raised card.
- Padhramni: five summary tiles in one row in phone landscape, tablet and laptop; the filter tabs no longer run under the list/week switch.

## v7 (15 Nov 2026) — professional admin patterns

- Dashboard order: festival card → "આજે ધ્યાન આપવાનું" (tap to open the work) → four KPI tiles with icons → preparation phases → live status and charts.
- Lists on phones: one toolbar (search, filter icon with a count, CSV icon) instead of two big buttons.
- Tables: sticky header, calmer rows, hover, and a pager ("૧–૩૦ બતાવી છે · કુલ ૬૪" with previous / next).
- Chip rows fade at the edge so people see they scroll.
- Keyboard focus ring on every control; sheet titles in the serif; sheet buttons stay at the bottom.
- Fixed: tablet-portrait bottom bar (icon above label, badge on the icon) and the devotee's Padhramni list.

## v6 (15 Nov 2026) — owner chose the HTML design

- The owner prefers this HTML design over the Phase C canvas look. The Claude Design canvas (https://claude.ai/artifact/LryATCfbrsGsyoKwr76pJ5) now holds this design: 253 editable artboards, every screen, form and popup, for phone portrait 390, phone landscape 844, tablet portrait 834, tablet landscape 1194 and laptop 1440, plus the ID card artwork and A4 sheet.
- **Website chakra** (the same SVG as the public website's hero mandala) on the login, the sidebar, the new dashboard festival card, the "વધુ" profile card and the empty states.
- Dashboard: festival card with both countdowns (મહોત્સવ and પ્રાણ પ્રતિષ્ઠા) and the registration status chip.
- Softer card shadows, gold underline on page titles, tabular numerals.
- Where this file and the Phase C screenshots in `../` differ, **this file wins** for look and flow. Phase C `phc.css` still gives the `.idc` card rules.

## What this is

`meldi-admin-master.html` is one self-contained file:

- **Section 00 · Master v5 decisions** — the owner's decisions of 14 Nov 2026.
- **Live prototype** — every admin page working on sample data, on desktop, phone portrait and landscape, and tablet portrait and landscape (iOS and Android). The **States** button shows the shared loading, empty, error, no-permission, offline and session states.
- **Gallery** — every screen and every new form or sheet on all devices.
- **Embedded build brief** — `<script type="text/markdown" id="handoff-brief">`. **Section 0A** has the master decisions and overrides older sections.

It is built on the V4 redesign of 13 Nov (the `meldi-admin-redesign.html` that is also in the code repository under `docs/admin-ux-2026-11-14/`) and adds the owner's decisions.

## Which design wins

| Topic | Source of truth |
|---|---|
| Menu, features, rules, flows, data, tests | **This master file** (section 0A first) |
| Visual detail of screens that exist in both | Phase C in `../` (screenshots, HTML, `phc.css`), adapted to the master menu |
| ID card artwork and `.idc` CSS | Phase C `phc.css`, with the wordmark corrected to **મંગલારોહણ** |
| Public website | `../../design/` — not touched by admin work |

## Prompt for Claude Code

> Read `admin-panel/master/README.md`, then open `admin-panel/master/meldi-admin-master.html` and read the embedded build brief, section 0A first. In the code repository, first check branch `feature/admin-idcard-mangalarohan` and the 14 Nov docs (`ADMIN_REFERENCE_COVERAGE_2026-11-14.md`, `ADMIN_PROPOSALS_NEEDING_APPROVAL_2026-11-14.md`, `PADHRAMNI_WORKFLOW_AUDIT_2026-11-14.md`). For every item in section 0A.2, tell me whether it is already built, partly built or missing. Then build on a new branch, one part at a time, starting with: the real emblem, the મંગલારોહણ spelling on the ID card, the message-policy setting and the 5-tab phone bar. Keep routes, permissions and the public website unchanged unless section 0A says otherwise. Test every rule on staging with the WhatsApp sender in test mode; never use production data. Stop after each part and show me.

## Changes from V4 (summary)

Real emblem; 14-entry menu with પધરામણી and ભક્ત યાદી; 5 phone tabs; full Padhramni (list, week, detail, new request with review, schedule with clash warning, follow-up, complete, cancel, purposes, duplicate warning, devotee link); devotee list; live 8-state ID cards with card preview, A4 sheet, collection details and reprint; attendance (present / absent with reason / pending, QR, team table) and the A4 attendance sheet; WhatsApp message policy (recommended: only "નોંધણી મળી" → about 180 registrations a day); trust-declared invitation consent; WhatsApp, reports, invitations and settings tabs; filters, edit forms, add user, notifications, search; landscape badge fix; dashboard Padhramni card and both countdowns.

All names and numbers in the prototype are invented sample data.
