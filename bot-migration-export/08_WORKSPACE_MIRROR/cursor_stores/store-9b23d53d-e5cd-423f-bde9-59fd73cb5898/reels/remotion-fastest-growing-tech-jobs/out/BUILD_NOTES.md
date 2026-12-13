# Build notes remotion-fastest-growing-tech-jobs (2026-11-02 PKT)
- Built for the 2026-11-03 slot fb #30, approved by tech expert 2026-11-02 18:14 PKT. Topic bank row marked USED.
- Theme security-navy (career-amber failed theme_diff: accent dE 12.2 vs laptop, bg dE 12.2 vs senior-code-rules; security-navy is the only theme passing vs prev 3 and differing from IG ai-purple, dE 22.9); hook B = STAMP (ask "1 Developer or 2 Security?", "Tech jobs are shrinking" struck with MYTH stamp -> "Projected to grow" pill, note "BLS projections, 2025–35")
- Motions: GROWBARS (self-drawing growth bars: All jobs 3% baseline, then Developer 10% / Security 21% / Data sci 35%; label "Projected growth, 2025–35 (BLS)"), glowing COUNTERS +10% / +21% / +35% (each with "projected 2025–35" and a skill line). Patterns: strike-stamp, rail (1 Software developer / 2 Security analyst / Which grows faster?), table (Type 1 / 2 / DS).
- Engine changes (backups *.bak_20261102_nov3 / *.bak_20261102_noteat): new motions shelf + growbars, multi-line typing, counter subAt/sub2At/maxSize, strike lineAt/noteAt, checklist start; build.py relative cue fields + nested '@' for cols/bars.
- Gate changes (backups): caption_bounds.py now uses the per-row background from the side margins (fixes a false FAIL on vertical-gradient themes like ai-purple: it read the lighter gradient top at y=150 as a caption). Re-checked on laptop-specs and uuid Reels: same PASS results. tech_terms.py adds developer, cybersecurity, data science, Hugging Face, transformers.
SOURCES (BLS Occupational Outlook Handbook, fetched live 2026-11-02 ~18:15 PKT):
- Software developers: +10% projected 2025–35. https://www.bls.gov/ooh/computer-and-information-technology/software-developers.htm
- Information security analysts: +21% projected 2025–35. https://www.bls.gov/ooh/computer-and-information-technology/information-security-analysts.htm
- Data scientists: +35% projected 2025–35. https://www.bls.gov/ooh/math/data-scientists.htm
- All occupations average: 3% (same BLS pages, "average for all occupations").
- NOTE: the brief said 2024–34, but BLS pages now show 2025–35 projections; the Reel uses the live 2025–35 figures and says "projected" and "2025–35" on screen.

REVISION 2 (tech expert REVISE ~75, 2026-11-02 PKT):
- BLS re-fetched live 2026-11-02 PKT; exact source sentences:
  * "Overall employment of software developers, quality assurance analysts, and testers is projected to grow 10 percent from 2025 to 2035, much faster than the average for all occupations." (chart: Software developers 10%) https://www.bls.gov/ooh/computer-and-information-technology/software-developers.htm
  * "Employment of information security analysts is projected to grow 21 percent from 2025 to 2035, much faster than the average for all occupations." https://www.bls.gov/ooh/computer-and-information-technology/information-security-analysts.htm
  * "Employment of data scientists is projected to grow 35 percent from 2025 to 2035, much faster than the average for all occupations." https://www.bls.gov/ooh/math/data-scientists.htm
  * All occupations: "The projected percent change in employment from 2025 to 2035. The average growth rate for all occupations is 3 percent." and chart "Total, all occupations: 3%" (same pages).
- 0:38-0:40 growbars: the bar labels now show only the exact source value (10/21/35/3%, no count-up, so no 28%). Bar heights are proportional to the same values. Labels: Developers / Security analysts / Data scientists / All jobs. Every on-screen value (counters, bar labels, bar lengths, progress bars, table, top captions, caption) = 10 / 21 / 35 / 3.
- 0:41-0:46 table: rows appear with the voice (Type 2 at "2", Type 1 at "Type 1", DS at "data science"), then row highlights move with the voice: Type 2 (0:41.1), DS (0:42.7), Type 1 ("Type 1?", 0:44.5), Type 2 ("2?", 0:45.1). Longest still stretch in the whole Reel is now 2.75s.
- MYTH stamp: 70px gap added under the question line; no overlap.
- 0:13-0:36 counters: full-width 884px cards, number up to 340px, 72px label. Each card has a full-width progress bar (value/35) with an "all jobs: 3%" marker. The roll lands on the spoken number. The "projected 2025-35" line fades in whole, and the skill appears as a pill word-by-word with the voice.
- Hold gate miss: checks.py soft_max_hold_3s counted a step as "static" only if the mean abs frame diff < 0.15. The table's faint key-column fade (mean 0.47, max 29 grey levels, ~0% pixels visibly changed) at 0:44.25-0:44.75 reset the counter, splitting a 3.75s hold (0:42.75-0:46.5) into two short runs. Fix: a step counts as change only if >=0.5% of content pixels change by >24 grey levels. Re-run on the old FB render: WARN 3.75s from 42.50s (caught). Backup checks.py.bak_20261102_hold.

REVISION 3 (tech expert rev2 note, 2026-11-02 PKT):
- Counter cards no longer sit blank: on all three cards (Developers @12.46s, Security @23.24s, Data scientists @30.37s) the count-up now starts 0.15s after the card enters (number fades in over 0-0.25s). The roll is longer (2.39 / 2.18 / 1.45s), so it still lands as the voice says the number, at the same times as before: 15.0s / 25.57s / 31.97s. Frame grabs at card entry + 0.3s show +6%, +14%, +29% already rolling with the bar filling; grabs at the landing times show +10%, +21%, +35%. Longest still stretch: 2.75s.
