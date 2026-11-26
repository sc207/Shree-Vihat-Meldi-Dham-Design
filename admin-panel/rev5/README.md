# Admin panel — revision 5.0 (laptop, tablet, phone)

`rev5-design.html` — 13 screens of the five most-used pages, each with «શું બદલાયું» and before/after numbers
measured on the live panel (26 Nov 2026), plus the new-wording list W24–W34 for the owner's approval.
Open it in a browser; fonts and images are embedded, it works offline.

| # | Screen | Size |
|---|---|---|
| L1 | ડેશબોર્ડ | laptop 1440×900 |
| L2 | સેવા નોંધણીઓ — યાદી | laptop |
| L3 | નોંધણીની વિગત — યાદીની બાજુમાં | laptop |
| L4 | ફિલ્ટર popup અને પસંદગીની પટ્ટી | laptop |
| L5 | નોંધણી સ્વીકાર | laptop |
| L6 | મહોત્સવ દિવસ · હાજરી | laptop |
| T1, T2 | નોંધણી યાદી, વિગત (drawer) | tablet landscape 1024×768, icon rail |
| T3, T4 | નોંધણી યાદી, ડેશબોર્ડ | tablet portrait 834×1112 |
| P1–P3 | નોંધણી સ્વીકાર, હાજરી, ડેશબોર્ડ | phone 390×844 (rest of phone = revision 4.0 in `../phone/`) |

Ideas taken from the mPeople portal study: grouped sidebar with favourites (★) and a collapsible icon rail,
global search with Ctrl K, sticky status/eye column, filter popup with a count badge, ring per day (Worklog calendar),
pinned footer buttons in the detail, stepper «સ્વીકાર → સેવા → કાર્ડ».

All names and figures are invented sample data; counts are consistent across screens
(day strip counts are derived from the sample rows; day ૪: need ૧૨૬ − assigned ૧૦૧ = ૨૫ short).

Checks (`source/render.js`, Playwright): every board — nothing past the right edge, no text under 12 px,
no clipped text, content fits the frame, 0 console errors. Last run: all 13 clean.

Rebuild: `cd source && npm install @fontsource/hind-vadodara@5 @fontsource/noto-serif-gujarati@5 && python3 build.py && node render.js` (render.js writes shots next to it).
