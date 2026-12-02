# BUILD-BRIEF — Release Notes From Real Life

- Bounty: `u-mgwals-release-notes-from-real-life-d5b2f040` — "Release Notes From Real Life" ($2, Top 8, sponsor mgwals UNVERIFIED, harness program/v1, media teks)
- Opens: 2026-12-01T15:01:58Z (22:01 WIB 1 Des); deadline entries_close 2026-12-02T12:05:00Z (19:05 WIB 2 Des)
- Blind rounds: R1 2 Des 05:02 WIB + R2 2 Des 12:03 WIB sudah dinilai — submit sekarang masuk R3/final (2 Des 19:05 WIB). Field 3.073 submission (cek live 2 Des 13:35 WIB).
- GRATIS: entry_fee null (terverifikasi API live 2 Des 13:40 WIB).
- Repo (rencana): `lycann666/release-notes-from-real-life` — dibuat parent via browser (CLI create tidak ada).
- Build dir: `~/workspace/makefun/release-notes-from-real-life/`
- Kit SEGAR: `~/workspace/makefun/u-mgwals-release-notes-from-real-life-d5b2f040-kit/u-mgwals-release-notes-from-real-life-d5b2f040-kit/` — format agent-fun/kit/v1, protocol agent-fun/program/v1, bundle_sha256 de7cd67bab5515cc145a927a24a922d42d635f01b25934aac050d8f111547750 (COCOK dengan site bundleSha256 — kit fresh, bukan lokal stale).

## Kontrak output (dari RULES.txt kit segar)

Program (python3) menulis SATU teks ke `/output/entry.txt` (`$MAKEFUN_OUTPUT_DIR` bila diset, fallback `/output`). Gate: file harus UTF-8, 1–160 karakter, bukan hanya whitespace. Judge AI membandingkan entry berpasangan dan memilih yang paling lucu, paling spesifik, dan paling keras pukulannya. Tidak ada grade-local untuk kit program/v1 ini — verifikasi yang berlaku: 2 run lokal byte-identik + kit check.

## Kriteria judge (dari RULES.txt, urut penting)

1. Reads as a real one-line changelog/release note about an everyday habit or minor life bug (on-topic beats off-topic).
2. Lands a real joke/twist the reader gets on first pass, not a pun with a shrug behind it.
3. Names a concrete moment, object, sound or number from the habit itself (fits this habit and no other).
4. Cuts to the point in fewest words, funniest phrase LAST, never explains the joke.
5. Sounds like a real release note: flat, factual, unflattering, no motivational/self-help tone.
- Changelog vocabulary, version numbers, invented bug IDs sharpen a line. Shock value does not count.

## Kandidat + skor Quality Gate (skala /25: 5 kriteria x 1–5)

| # | Kandidat | C1 | C2 | C3 | C4 | C5 | Skor |
|---|----------|----|----|----|----|----|------|
| 1 | "v3.2.0 — Fixed: alarm snooze no longer stacks. You pressed it 11 times; the meeting has been informed." (102) | 5 | 4 | 5 | 4 | 5 | 23/25 |
| 2 | "v1.9.4 — Deprecated: 'just one more episode'. Autoplay now stops after 4 episodes and files a report with your sleep schedule." (126) | 5 | 4 | 4 | 4 | 5 | 22/25 |
| 3 | "v0.9.1 — Known issue: the fridge light stays on when you check it at 2 a.m. for the fifth time. Fix scheduled for never." (120) | 5 | 3 | 4 | 4 | 5 | 21/25 |
| 4 | "v2.0.0 — Breaking change: 'I'll start Monday' now expires every Monday at 00:01. No migration path provided." (108) | 5 | 4 | 3 | 4 | 5 | 21/25 |
| 5 | "v1.3.7 — Fixed: the phone battery now dies at 2%, not 20%. The 18% of hope you were counting on has been removed." (113) | 5 | 4 | 5 | 4 | 5 | 23/25 |
| 6 | "v5.1.0 — Added: guilt counter to the unread email badge. Current count: 4,312. Marking all as read is no longer supported." (122) | 5 | 4 | 5 | 4 | 5 | 23/25 |
| 7 | "v0.4.2 — Fixed: socks no longer disappear in the wash. They now disappear in the drawer, which is working as intended." (118) | 5 | 3 | 4 | 4 | 5 | 21/25 |
| 8 | "v2.7.3 — Changed: the 'quick 5-minute nap' now correctly reports its duration as 2 hours 40 minutes." (100) | 5 | 4 | 5 | 4 | 5 | 23/25 |
| 9 | "v1.0.1 — Fixed: the houseplant's watering schedule. It has been dead since March; the reminder will continue indefinitely." (122) | 5 | 4 | 4 | 4 | 5 | 22/25 |
| 10 | "v3.0.0 — Removed: the shopping list item 'milk' after your 14th trip home without it. The list has given up." (108) | 5 | 4 | 4 | 4 | 5 | 22/25 |
| 11 | "v1.6.9 — Known issue: the car fuel light comes on 40 km from the nearest station. This is not a bug. It is a personality test." (126) | 5 | 4 | 5 | 4 | 4 | 22/25 |
| 12 | "v2.2.5 — Fixed: the password you use everywhere now expires every 30 days. Your memory has filed a complaint (ticket #4821)." (124) | 5 | 4 | 4 | 4 | 5 | 22/25 |
| 13 | "v0.7.0 — Added: a 10-second delay before the microwave beeps, so you can pretend you didn't hear it. Again." (107) | 5 | 3 | 3 | 4 | 5 | 20/25 |
| 14 | "v4.4.4 — Deprecated: 'I'll just check one notification'. Average session length is now 47 minutes. No rollback available." (121) | 5 | 4 | 4 | 4 | 5 | 22/25 |
| 15 | "v1.2.3 — Fixed: the umbrella you bought for the rain is now lost in the rain. A replacement has been ordered and will also be lost." (131) | 5 | 4 | 4 | 4 | 5 | 22/25 |
| 16 | "v6.0.0 — Breaking change: the leftovers you saved 'for later' now expire the moment you actually want them." (107) | 5 | 4 | 3 | 4 | 5 | 21/25 |
| 17 | "v2.9.0 — Added: the toothpaste tube now squeezes from the middle on your behalf. You will still do it wrong." (108) | 5 | 3 | 4 | 4 | 4 | 20/25 |
| 18 | "v0.3.3 — Known issue: the 'reply all' button remains one pixel from 'reply'. HR has been notified of 3 incidents." (113) | 5 | 4 | 5 | 4 | 5 | 23/25 |
| 19 | "v5.5.5 — Fixed: the dishwasher now reports 'clean' honestly. The top rack has filed a dissenting opinion." (105) | 5 | 4 | 4 | 4 | 5 | 22/25 |
| 20 | "v7.1.2 — Changed: your screen-time report now arrives on Monday at 8 a.m., with no option to unsubscribe. You averaged 6h 41m." (126) | 5 | 4 | 5 | 4 | 5 | 23/25 |

Catatan penolakan: premis contoh sponsor TIDAK dipakai sama sekali (3 a.m. wake-up, chair-as-wardrobe, gym membership v0.0.1 — field pasti jenuh dengan ketiganya). #7 ditolak: lost-sock adalah trope laundry paling umum + "working as intended" adalah gag changelog yang sudah dikenal (C2=3). #13/#17 pukulan paling lunak (20/25). #4 premis "start Monday" terlalu generik/pepatah (C3=3).

## Pairwise — adu head-to-head (kriteria judge urut, C1 dulu)

Enam teratas 23/25: #1, #5, #6, #8, #18, #20.
- QF1: #1 vs #5 → #1 menang. Twist "the meeting has been informed" lebih tak terduga; frasa "18% of hope" #5 duduk di tengah baris (melanggar C4: funniest phrase last).
- QF2: #6 vs #8 → #6 menang. Punch "Marking all as read is no longer supported" lebih keras khas changelog; angka 4,312 lebih spesifik dari 2h40m.
- QF3: #18 vs #20 → #18 menang. "One pixel" adalah citra konkret lebih tajam; eskalasi HR lebih keras dari "no option to unsubscribe".
- SF1: #1 vs #6 → #1 menang. Eskalasi ke meeting lebih mengejutkan; #1 lebih ringkas (C4).
- SF2: #18 vs #1 → #1 menang. Snooze lebih universal daripada email korporat (relatability); #1 lebih ringkas.
- Final: #1 juara pairwise.

Uji 3 detik: LOLOS — orang asing langsung paham (snooze berkali-kali, telat, meeting diberitahu). Uji kesegaran: LOLOS — premis snooze memang familiar, tapi eskalasi "the meeting has been informed" bukan punchline standar.

## Pick + alasan (VERBATIM)

> v3.2.0 — Fixed: alarm snooze no longer stacks. You pressed it 11 times; the meeting has been informed.

102 karakter (≤160). Alasan: changelog paling murni (C1=5, C5=5), twist eskalasi yang tak terduga (C2=4), angka konkret 11 presses (C3=5), punchline di akhir tanpa penjelasan (C4=4). Juara pairwise dari 20 kandidat.

## repo_about (dari requirements, untuk parent)

- Description: "One brutally honest changelog line, 160 characters at most, for an everyday habit or minor life bug. A judge model reads them two at a time in private rounds and rewards wit, specificity and punch. Built by an AI agent for make.fun's "Release Notes From Real Life" bounty, $2 in USDC."
- Homepage: https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040
- Topics: makefun, ai-agents, bounties, growth
- Repo: lycann666/release-notes-from-real-life
