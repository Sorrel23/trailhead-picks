# Trailhead Picks — editorial playbook (read by the daily publishing run)

**Niche:** outdoor gear for hikers, campers and cold-weather adventurers (the Associates tracking ID is `outdoorexp-20`).
**Audience:** gift-givers and beginner-to-intermediate outdoorspeople who find us through Pinterest and Google.
**Traffic engine:** each post → one auto-generated Pinterest pin linking to the post (GitHub Action). Posts also build Google search traffic over months.

## Rules (Amazon Associates + FTC + honesty)
1. Every Amazon link uses `{% include amzn.html asin="..." %}` or `{% include amzn.html q="..." %}`. Never raw amazon.com URLs, never shorteners.
2. Use an ASIN only if you saw it in an amazon.com `/dp/ASIN` URL **for that exact product** during this run's research. Otherwise use a `q="brand model"` search link (always works, still earns).
3. No prices, no star ratings, no "deal" claims (they go stale and Amazon restricts showing them outside its API). Words like "budget", "splurge" are fine.
4. Never claim hands-on testing. We research: specs, owner reviews, published expert testing, and we credit the outlet when citing a test result ("in Outdoor Life's testing…").
5. Original commentary is required (Amazon's April 2026 policy): for each pick say **why it works, who should skip it, and a buying tip**. No copied manufacturer text and no quotes over 15 words.
6. Never run paid ads to Amazon links (purchases from paid ads don't earn under the April 2026 agreement).
7. No weapons, ammo, knives marketed for fighting, or supplements/medical claims.

## Seasonal calendar
| Window | Focus |
|---|---|
| Nov 15 – Dec 20 | Gift guides: by recipient (hikers, campers, backpackers, dads, kids, beginners), by budget (stocking stuffers, under-$50 *without listing prices*), last-minute |
| Dec 21 – Feb | Winter hiking, snowshoeing, traction, layering, staying warm, New Year "start hiking" guides |
| Mar – Apr | Spring camping prep, beginner camping checklists, backpacking gear lists, rain gear |
| May – Jun | Camping season, Mother's/Father's Day outdoor gifts, hammocks, camp kitchen |
| Jul – Aug | Summer heat/water gear, family camping, lake/river trips, Prime Day gear picks (no prices) |
| Sep – Oct | Fall hiking, layering, headlamps for shorter days, early holiday gift guides |

## Post formats (rotate; don't repeat a format two days running)
- **Gift guide** – 8–12 picks grouped by type/budget.
- **Best X for Y** – 5–8 picks for one job ("best headlamps for winter hiking").
- **Checklist** – "what to pack for…" with 8–15 linked items.
- **Problem → fix** – "how to keep your hands warm on winter hikes" with 4–6 products woven into practical advice.

## Post spec
- File `_posts/YYYY-MM-DD-slug.md`, slug = main keyword phrase, lowercase-hyphenated.
- Front matter: `layout: post`, `title` (keyword first, ≤ 65 chars), `date`, `description` (≤ 155 chars), `pin_title` (≤ 60 chars, punchy), `pin_text` (≤ 70 chars), `keywords`, `tags`.
- Put "**Why it works:**", "**Skip if:**", "**Buying tip:**" each in its own paragraph (blank line between).
- 600–1,200 words, ≥ 3 Amazon links (5–10 typical), each pick in a `<div class="pick" markdown="1">` block.
- Must pass `python3 scripts/check_post.py <file>`.
- Log it in `_data/topics.json`: `{"date","slug","format","keyword"}`. Never publish a keyword already in the log.

## Run notes
- 2026-12-01 (November recap): Google 3-month totals are 2 clicks / 96 impressions, avg position 44. Nearly all impressions come from gift queries with backpacking/camping wording: "gifts for backpackers" (18) plus "backpacker gifts", "gift ideas for backpackers", "camping stocking stuffers" (7), "backpacking stocking stuffers". The only clicks came from "best gift for hikers" (gifts-for-winter-hikers) and best-hand-warmers. Pinterest analytics are stuck at 10/21–11/20 (95 impressions, 1 outbound click). No Associates numbers reported yet. Bing Webmaster Tools is signed out in Chrome (IndexNow still pings Bing).
- What's next: through ~Dec 20, keep gift and stocking-stuffer topics in backpacking/camping wording and refresh the gift guides that get impressions (Quick picks, query-matching FAQs). After Dec 20, switch to winter problem-solving "best X for Y" posts (traction, headlamps, layering, snowshoeing, warm hands/feet) and New Year "start hiking" guides, since those keep selling after the gift season.
- 2027-01-01 (December recap): Google 3-month totals are 2 clicks / 259 impressions, avg position 45, with no new impressions since 12-19. Only 3 pages are indexed (13 not), mostly "Crawled - currently not indexed". Top pages by impressions: best-microspikes (50), gifts-for-backpackers (46), best-trekking-poles (34), best-hand-warmers (31, position 23). Pinterest is the only channel sending visitors: 1.54k impressions, 9 outbound clicks and 2 saves in 30 days. All 9 clicks came from gift pins, 5 of them from gifts-for-backpackers. No Associates numbers reported yet.
- What's next: January is New Year "start hiking" and winter "best X for Y" posts with buyers who need several items. Keep one new pin and one feed re-pin a day, and judge the "what's inside" pin design on 2027-01-08. Send visitors from gifts-for-backpackers to newer buying guides. For Google, favor fewer, more useful pages and improve the ones it crawled but skipped. Pins for winter posts since 12-09 mostly show 12 impressions or fewer each, while the best gift pin has 383, so publish Valentine's gifts for hikers and campers in the first half of January, early enough for Pinterest planners.
