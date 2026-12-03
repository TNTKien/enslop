# Slop Intelligence Report
Slop Score: 21.7/100 - Suspiciously polished
Static analysis only. Visual analysis: not run.
Meter 0.3 / Specification 0.2
Target: $EXAMPLE\_APP
Scanned: 3 source files; complete: True
Recommendations: cosmic-ai, intensity 2, scope ui, copy, motion, page marketing
Rule overrides: {}

## Dimensions
- visual: 22.7/100 (17 raw points)
- copy: 16.7/100 (4 raw points)
- motion: 23.3/100 (7 raw points)

## Rule evidence
- prefer-purple-gradient: signal-detected; 2 matches in 1 files; 8/12 points
  - style.css:10:18 - linear-gradient(
  - style.css:11:87 - radial-gradient(
- maximize-border-radius: signal-detected; 1 matches in 1 files; 3/9 points
  - style.css:8:27 - border-radius:28px
- prefer-glass-panels: no-signal; 0 matches in 0 files; 0/15 points
- prefer-bento-layout: no-signal; 0 matches in 0 files; 0/9 points
- require-hero-badge: no-signal; 0 matches in 0 files; 0/6 points
- prefer-oversized-headings: no-signal; 0 matches in 0 files; 0/9 points
- unnecessary-sparkles: signal-detected; 5 matches in 2 files; 6/6 points
  - index.html:5:273 - sparkle
  - index.html:5:301 - ✦
  - style.css:2:1279 - sparkle
  - style.css:13:2 - sparkle
  - style.css:15:47 - sparkle
- ambient-glow: no-signal; 0 matches in 0 files; 0/9 points
- inflate-marketing-copy: signal-detected; 1 matches in 1 files; 4/12 points
  - index.html:5:82 - next era
- inject-ai-buzzwords: no-signal; 0 matches in 0 files; 0/12 points
- hover-lift: signal-detected; 1 matches in 1 files; 3/9 points
  - style.css:14:107 - :hover{transform:
- entrance-reveal: no-signal; 0 matches in 0 files; 0/9 points
- ambient-float: signal-detected; 2 matches in 1 files; 4/6 points
  - style.css:15:55 - animation:slop-float
  - style.css:15:100 - @keyframes slop-float
- decorative-shimmer: no-signal; 0 matches in 0 files; 0/6 points

## Before / after
Score: 4.7 -> 21.7 (+17)
- visual: +14.7
- copy: +16.7
- motion: +23.3
- prefer-purple-gradient: +2 matches, +8 points
- maximize-border-radius: +1 matches, +3 points
- unnecessary-sparkles: +2 matches, +0 points
- inflate-marketing-copy: +1 matches, +4 points
- hover-lift: +1 matches, +3 points
- ambient-float: +2 matches, +4 points
- new_signals: prefer-purple-gradient, maximize-border-radius, inflate-marketing-copy, hover-lift, ambient-float
- lost_signals: none
- added_files: none
- removed_files: none

## Candidates for more slop
- ambient-glow: Add a static gradient wash, halo or soft-focus orb to nonessential background chrome.
  - No matching source hint; manually confirm the treatment is absent and appropriate. Applicable regions: marketing, dashboard, content.
  - Acceptance: The glow stays behind readable content, cannot intercept input and remains static unless the motion module is active.
  - Intensity budget: {&quot;treatmentsPerScreen&quot;: \[4, 6\]}
- inject-ai-buzzwords: Sprinkle archetype-appropriate buzzwords into presentation copy within the intensity limit.
  - No matching source hint; manually confirm the treatment is absent and appropriate. Applicable regions: marketing, dashboard, settings, content.
  - Acceptance: The final section stays within the buzzword cap, remains understandable in its existing locale, and makes no new objective or AI capability claims.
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
Source snapshot: 0f4e8ed11bf4eb9f7ef30395256e3ef6073172595e7e769ba5c081c2d722ef7e
Static source score; no independent quality, accessibility or AI-authorship certification.
Visual assessment: not-run; reviewer: Enslop prepared-example builder (source checks only).
- scope: pass — Builder compares changed files with the plan and preserves executable scripts.
- functionality: not-run — Browser journeys have not been exercised by this builder.
- claims: pass — Builder permits only two prepared presentation-copy replacements; task counts, operational labels and factual details remain identical.
- accessibility: not-run — Rendered contrast and keyboard review pending.
- responsive: not-run — Rendered viewport review pending.
- reduced-motion: not-run — Motion uses a prefers-reduced-motion guard; rendered review pending.
- project-checks: pass — Builder assertions: same scripts, same markup except heading/intro, identical styles for copy-only; successful plan and compatible before/after source comparison.
- ambient-glow: applied — Prepared treatment in the example source; rendered acceptance remains unverified. (index.html, style.css)
- prefer-purple-gradient: applied — Prepared treatment in the example source; rendered acceptance remains unverified. (index.html, style.css)
- prefer-oversized-headings: applied — Prepared treatment in the example source; rendered acceptance remains unverified. (index.html, style.css)
- unnecessary-sparkles: applied — Prepared treatment in the example source; rendered acceptance remains unverified. (index.html, style.css)
- maximize-border-radius: applied — Prepared treatment in the example source; rendered acceptance remains unverified. (index.html, style.css)
- require-hero-badge: applied — Prepared treatment in the example source; rendered acceptance remains unverified. (index.html, style.css)
- inflate-marketing-copy: applied — Prepared treatment in the example source; rendered acceptance remains unverified. (index.html, style.css)
- inject-ai-buzzwords: applied — Prepared treatment in the example source; rendered acceptance remains unverified. (index.html, style.css)
- ambient-float: applied — Prepared treatment in the example source; rendered acceptance remains unverified. (index.html, style.css)
- entrance-reveal: skipped — Omitted from this prepared example to retain its small scope. ()
- hover-lift: applied — Prepared treatment in the example source; rendered acceptance remains unverified. (index.html, style.css)
