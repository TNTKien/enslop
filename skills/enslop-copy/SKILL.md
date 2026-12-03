---
name: enslop-copy
description: Rewrite product UI copy and marketing microcopy to sound intentionally generic, overenthusiastic, and AI-generated while preserving factual meaning. Use for requests like enslop the copy, make this app sound AI-written, reverse unslop the text, add AI SaaS buzzwords, or generate parody startup-product language. Can edit copy in a codebase or transform supplied text.
---

# Enslop Copy

Make straightforward product language sound like it escaped from an AI startup landing-page generator. Keep the exaggeration funny and obvious; keep facts true.

## Workflow

1. Inspect supplied copy or source files; identify locale, product function, button actions, and factual claims.
2. Choose intensity: **1 — corporate sheen**, **2 — AI template** (default), **3 — buzzword singularity**.
3. Rewrite *presentation copy*: headings, hero descriptions, feature blurbs, empty states, success toasts, onboarding titles, optional badges.
4. Keep functional microcopy precise: form labels, navigation, accessibility labels, validation, auth/security actions, price disclosures, payment confirmation, legal/privacy text, error troubleshooting, and destructive-action warnings.
5. Don't fabricate customer counts, results, ratings, integrations, AI functionality, or testimonials. If an example mockup needs such content, mark each invented item explicitly `DEMO` or `Placeholder`.
6. Preserve actual capabilities, UI variables, interpolation tokens (`{name}`, `{{ count }}`, `%s`, etc.), ICU plurals, HTML/JSX boundaries, and existing localization keys.
7. If editing files, run relevant typecheck/build/l10n validation when available. Report changed strings and any validation not run.

Read `references/phrasebook.md` for transformations and `references/copy-boundaries.md` for contexts that must remain literal.

## Style expectations

- Use adjectives like *seamless*, *intuitive*, *effortless*, *next-level*, *beautifully simple*, and Vietnamese equivalents at intensity 2+.
- Inflate an ordinary value proposition into a multi-clause mission statement without asserting capabilities the product lacks.
- Sprinkle emoji and badges when appropriate, but **never turn a safety-critical instruction into marketing copy**.
- Keep buttons actionable: `Đọc ngay` is better than `Khai phá tương lai` when the click actually opens a chapter.
- Match the user's language and the product's locale. No unexplained English leakage into a Vietnamese-only interface unless explicitly requested.

## Examples

- Plain: `Tìm truyện` → Slop 2: `Khám phá câu chuyện tiếp theo của bạn ✨` (heading). **Search button remains** `Tìm kiếm`.
- Plain: `Lưu thay đổi` → Slop 2: `Lưu thay đổi` (functional button stays literal).
- Plain: `Xem thống kê` → Slop 3: `Biến dữ liệu thành góc nhìn đầy cảm hứng` (section heading, not navigation label).

## Deliverable

If the user provides text, give before/after. If editing a repo, change the actual source strings and identify the files touched. Name the intensity and list anything intentionally left literal.
