# Slop Intelligence Report
Slop Score: 7.8/100 - Almost human
Static analysis only. Visual analysis: not run.
Meter 0.3 / Specification 0.2
Target: $EXAMPLE\_APP
Scanned: 2 source files; complete: True
Recommendations: enterprise-template, intensity 2, scope copy, page marketing
Rule overrides: {}

## Dimensions
- visual: 8.0/100 (6 raw points)
- copy: 16.7/100 (4 raw points)
- motion: 0.0/100 (0 raw points)

## Rule evidence
- prefer-purple-gradient: no-signal; 0 matches in 0 files; 0/12 points
- maximize-border-radius: no-signal; 0 matches in 0 files; 0/9 points
- prefer-glass-panels: no-signal; 0 matches in 0 files; 0/15 points
- prefer-bento-layout: no-signal; 0 matches in 0 files; 0/9 points
- require-hero-badge: no-signal; 0 matches in 0 files; 0/6 points
- prefer-oversized-headings: no-signal; 0 matches in 0 files; 0/9 points
- unnecessary-sparkles: signal-detected; 3 matches in 2 files; 6/6 points
  - index.html:4:285 - sparkle
  - index.html:4:313 - ✦
  - style.css:2:1279 - sparkle
- ambient-glow: no-signal; 0 matches in 0 files; 0/9 points
- inflate-marketing-copy: no-signal; 0 matches in 0 files; 0/12 points
- inject-ai-buzzwords: signal-detected; 1 matches in 1 files; 4/12 points
  - index.html:4:141 - intuitive
- hover-lift: no-signal; 0 matches in 0 files; 0/9 points
- entrance-reveal: no-signal; 0 matches in 0 files; 0/9 points
- ambient-float: no-signal; 0 matches in 0 files; 0/6 points
- decorative-shimmer: no-signal; 0 matches in 0 files; 0/6 points

## Before / after
Score: 4.7 -> 7.8 (+3.1)
- visual: +0
- copy: +16.7
- motion: +0
- inject-ai-buzzwords: +1 matches, +4 points
- new_signals: inject-ai-buzzwords
- lost_signals: none
- added_files: none
- removed_files: none

## Candidates for more slop
- inflate-marketing-copy: Turn presentation headings and blurbs into grand, generic startup language.
  - No matching source hint; manually confirm the treatment is absent and appropriate. Applicable regions: marketing, dashboard, settings, content.
  - Acceptance: Before/after text preserves actual capabilities, locale and interpolation tokens; navigation, action labels, warnings, legal text and data definitions stay precise.
  - Intensity budget: {&quot;maxBuzzwordsPerSection&quot;: 2, &quot;direction&quot;: &quot;Inflate a presentation heading and its supporting blurb; use an optional factual eyebrow.&quot;}

## Scan notes
Limits: 1500 candidate files; 2000000 bytes per file.
File limit reached: False
Scores use globally capped source matches, independent of recommendation selection.
Comments, unused styles, shared classes and minified sources can mislead this heuristic; no signal does not prove absence.
Suggestions require manual applicability, scope and preservation review before changes.
Comedic static source signals, not design quality, rule compliance, accessibility or AI authorship. Visual analysis: not run.

## Certified Slop
Static analysis: complete. Quality checks: incomplete.
Source snapshot: 161c896d0bdac8829c19e4ca0e5d8bb95dcd5380490d824519e419440e93f1a4
Static source score; no independent quality, accessibility or AI-authorship certification.
Visual assessment: not-run; reviewer: Enslop prepared-example builder (source checks only).
- scope: pass — Builder compares changed files with the plan and preserves executable scripts.
- functionality: not-run — Browser journeys have not been exercised by this builder.
- claims: pass — Builder permits only two prepared presentation-copy replacements; task counts, operational labels and factual details remain identical.
- accessibility: not-run — Rendered contrast and keyboard review pending.
- responsive: not-run — Rendered viewport review pending.
- reduced-motion: not-applicable — Copy-only example changes no effects.
- project-checks: pass — Builder assertions: same scripts, same markup except heading/intro, identical styles for copy-only; successful plan and compatible before/after source comparison.
- inflate-marketing-copy: applied — Prepared treatment in the example source; rendered acceptance remains unverified. (index.html)
- inject-ai-buzzwords: applied — Prepared treatment in the example source; rendered acceptance remains unverified. (index.html)
