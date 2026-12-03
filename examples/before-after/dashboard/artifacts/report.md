# Slop Intelligence Report
Slop Score: 26.4/100 - Suspiciously polished
Static analysis only. Visual analysis: not run.
Meter 0.3 / Specification 0.2
Target: $EXAMPLE\_APP
Scanned: 3 source files; complete: True
Recommendations: violet-dashboard, intensity 2, scope ui, copy, motion, page dashboard
Rule overrides: {}

## Dimensions
- visual: 36.0/100 (27 raw points)
- copy: 16.7/100 (4 raw points)
- motion: 10.0/100 (3 raw points)

## Rule evidence
- prefer-purple-gradient: signal-detected; 2 matches in 1 files; 8/12 points
  - style.css:9:18 - linear-gradient(
  - style.css:10:87 - radial-gradient(
- maximize-border-radius: signal-detected; 1 matches in 1 files; 3/9 points
  - style.css:8:27 - border-radius:28px
- prefer-glass-panels: signal-detected; 2 matches in 1 files; 10/15 points
  - style.css:13:11 - backdrop-filter
  - style.css:13:53 - backdrop-filter
- prefer-bento-layout: no-signal; 0 matches in 0 files; 0/9 points
- require-hero-badge: no-signal; 0 matches in 0 files; 0/6 points
- prefer-oversized-headings: no-signal; 0 matches in 0 files; 0/9 points
- unnecessary-sparkles: signal-detected; 4 matches in 2 files; 6/6 points
  - index.html:4:217 - sparkle
  - index.html:4:245 - ✦
  - style.css:2:1279 - sparkle
  - style.css:11:2 - sparkle
- ambient-glow: no-signal; 0 matches in 0 files; 0/9 points
- inflate-marketing-copy: no-signal; 0 matches in 0 files; 0/12 points
- inject-ai-buzzwords: signal-detected; 1 matches in 1 files; 4/12 points
  - index.html:4:134 - intuitive
- hover-lift: signal-detected; 1 matches in 1 files; 3/9 points
  - style.css:14:107 - :hover{transform:
- entrance-reveal: no-signal; 0 matches in 0 files; 0/9 points
- ambient-float: no-signal; 0 matches in 0 files; 0/6 points
- decorative-shimmer: no-signal; 0 matches in 0 files; 0/6 points

## Before / after
Score: 4.7 -> 26.4 (+21.7)
- visual: +28
- copy: +16.7
- motion: +10
- prefer-purple-gradient: +2 matches, +8 points
- maximize-border-radius: +1 matches, +3 points
- prefer-glass-panels: +2 matches, +10 points
- unnecessary-sparkles: +1 matches, +0 points
- inject-ai-buzzwords: +1 matches, +4 points
- hover-lift: +1 matches, +3 points
- new_signals: prefer-purple-gradient, maximize-border-radius, prefer-glass-panels, inject-ai-buzzwords, hover-lift
- lost_signals: none
- added_files: none
- removed_files: none

## Candidates for more slop
- prefer-bento-layout: Rearrange existing features or real summary data into rounded tile groups.
  - No matching source hint; manually confirm the treatment is absent and appropriate. Applicable regions: marketing, dashboard.
  - Acceptance: The grid uses existing content and preserves meaningful DOM order and responsive flow; no fabricated feature, metric or unnecessary section is added.
  - Intensity budget: {&quot;treatmentsPerScreen&quot;: \[4, 6\]}
- inflate-marketing-copy: Turn presentation headings and blurbs into grand, generic startup language.
  - No matching source hint; manually confirm the treatment is absent and appropriate. Applicable regions: marketing, dashboard, settings, content.
  - Acceptance: Before/after text preserves actual capabilities, locale and interpolation tokens; navigation, action labels, warnings, legal text and data definitions stay precise.
  - Intensity budget: {&quot;maxBuzzwordsPerSection&quot;: 2, &quot;direction&quot;: &quot;Inflate a presentation heading and its supporting blurb; use an optional factual eyebrow.&quot;}
- entrance-reveal: Introduce nonessential chrome with a short opacity/transform entrance.
  - No matching source hint; manually confirm the treatment is absent and appropriate. Applicable regions: marketing, dashboard, settings, content.
  - Acceptance: Content is usable without animation or JavaScript, reduced motion removes the effect, and primary reading/editing surfaces are not delayed or animated.
  - Intensity budget: {&quot;maxVisibleLoops&quot;: 1, &quot;maxHoverLiftPx&quot;: 4, &quot;direction&quot;: &quot;Hover and an entrance, with at most one ambient or shimmer loop visible at once.&quot;}

## Scan notes
Limits: 1500 candidate files; 2000000 bytes per file.
File limit reached: False
Scores use globally capped source matches, independent of recommendation selection.
Comments, unused styles, shared classes and minified sources can mislead this heuristic; no signal does not prove absence.
Suggestions require manual applicability, scope and preservation review before changes.
Comedic static source signals, not design quality, rule compliance, accessibility or AI authorship. Visual analysis: not run.

## Certified Slop
Static analysis: complete. Quality checks: incomplete.
Source snapshot: acc0d87b9e0c45c9c9625dbcd4fec417148bdef6a535697948af24a86aafb5ef
Static source score; no independent quality, accessibility or AI-authorship certification.
Visual assessment: not-run; reviewer: Enslop prepared-example builder (source checks only).
- scope: pass — Builder compares changed files with the plan and preserves executable scripts.
- functionality: not-run — Browser journeys have not been exercised by this builder.
- claims: pass — Builder permits only two prepared presentation-copy replacements; task counts, operational labels and factual details remain identical.
- accessibility: not-run — Rendered contrast and keyboard review pending.
- responsive: not-run — Rendered viewport review pending.
- reduced-motion: not-run — Motion uses a prefers-reduced-motion guard; rendered review pending.
- project-checks: pass — Builder assertions: same scripts, same markup except heading/intro, identical styles for copy-only; successful plan and compatible before/after source comparison.
- maximize-border-radius: applied — Prepared treatment in the example source; rendered acceptance remains unverified. (index.html, style.css)
- prefer-bento-layout: applied — Prepared treatment in the example source; rendered acceptance remains unverified. (index.html, style.css)
- unnecessary-sparkles: applied — Prepared treatment in the example source; rendered acceptance remains unverified. (index.html, style.css)
- prefer-purple-gradient: applied — Prepared treatment in the example source; rendered acceptance remains unverified. (index.html, style.css)
- prefer-glass-panels: applied — Prepared treatment in the example source; rendered acceptance remains unverified. (index.html, style.css)
- ambient-glow: applied — Prepared treatment in the example source; rendered acceptance remains unverified. (index.html, style.css)
- inflate-marketing-copy: applied — Prepared treatment in the example source; rendered acceptance remains unverified. (index.html, style.css)
- inject-ai-buzzwords: applied — Prepared treatment in the example source; rendered acceptance remains unverified. (index.html, style.css)
- hover-lift: applied — Prepared treatment in the example source; rendered acceptance remains unverified. (index.html, style.css)
- entrance-reveal: skipped — Omitted from this prepared example to retain its small scope. ()
