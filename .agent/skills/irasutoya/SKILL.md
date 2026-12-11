---
name: irasutoya
description: >
  Create vivid, engaging 16:9 widescreen PowerPoint presentations using high-resolution
  transparent PNG illustrations from Irasutoya (https://www.irasutoya.com/).
  Defines standards for Hero Card vocabulary layouts (1 word/slide), turn-by-turn dynamic
  avatar dialogue scenes (Staff left, Guest right), full script review slides, and minimum 14pt typography.
---

# 🎨 Irasutoya Presentation & Vivid Dialogue Skill

Use this skill whenever designing, updating, or generating conversational English PowerPoint presentations in this repository.

This skill governs the integration of [Irasutoya](https://www.irasutoya.com/) illustrations with `python-pptx`, transforming raw text into an engaging, visual courseware deck.

---

## 📐 1. Hard Rules & Quality Standards

### Rule 1: Widescreen Canvas Format
- **Dimensions:** Exactly **16:9 Widescreen** (`13.333" x 7.5"` or `12,192,000 x 6,858,000 EMUs`).
- Never generate 4:3 standard slides.

### Rule 2: Minimum Font Size is 14pt (`min_font_size = 14pt`)
> [!IMPORTANT]
> **To ensure maximum readability on projectors and mobile devices, all body content must be at least 14pt:**
> - Slide Titles: `22–28pt` (Bold Navy `#1E3A8A`)
> - Section Badges & Kicker: `12–13pt` (Bold Amber `#D97706`)
> - Dialogue English Lines: `14–16pt` (Bold Dark `#0F172A`)
> - Dialogue Vietnamese Subtitles: `14pt` (Italic `#2563EB` for Staff, `#B45309` for Guest)
> - Full Script Slides: `14pt` (Bold speaker label + regular text)
> - Vocabulary Collocations & Examples: `14pt` (Bold English, italic Vietnamese)

### Rule 3: Scenario Divider / Section Cover Slide
- Before each scenario's dialogue scenes, insert 1 high-contrast **Scenario Divider Slide** on Deep Navy (`#1E3A8A`) with a vertical Amber accent bar (`#F59E0B`) on the left edge.
- **Left (~60%):** Amber pill badge (`SCENARIO 01`), English scenario title (`30–32pt` Bold White), Vietnamese title (`16–18pt` Sky `#93C5FD` or `#FDE68A`), situation description (`14–15pt` `#E2E8F0`), and a **Target Vocabulary Pills** strip.
- **Right (~35%):** Rounded card (`#172554`, border `#3B82F6`) introducing the **2 characters** (each inside a light circular halo + EN/VI role name).

### Rule 4: Dynamic Turn-by-Turn Avatars & Callout Speech Bubbles (Editorial Courseware)
- In dialogue scenes, place each speaker's transparent PNG avatar inside a **soft circular halo + compact nameplate** directly adjacent to a Callout Speech Bubble (`MSO_SHAPE.ROUNDED_RECTANGULAR_CALLOUT` / `wedgeRoundRectCallout`).
- **OOXML Coordinate Rule (CRITICAL):** In `wedgeRoundRectCallout`, `(0, 0)` is the **center** of the shape (left edge `-0.5`, right edge `+0.5`, top `-0.5`, bottom `+0.5`). Never use `-0.06 / 1.06`.
  - **Staff / Left Speaker turns:**
    - Avatar halo + nameplate on the **Left** (`left: 0.65"`).
    - Speech bubble on the **Right** (`left: 2.80"`, `width: 9.88"`).
    - **Callout adjustments:** `bubble.adjustments[0] = -0.535` (pointer reaches Left towards avatar), `bubble.adjustments[1] = -0.10`, `bubble.adjustments[2] = 0.08`.
    - Color theme: Soft Blue fill (`#EEF6FF`), Border Blue (`#60A5FA`).
  - **Guest / Right Speaker turns:**
    - Speech bubble on the **Left** (`left: 0.65"`, `width: 9.88"`).
    - Avatar halo + nameplate on the **Right** (`left: 10.98"`).
    - **Callout adjustments:** `bubble.adjustments[0] = 0.535` (pointer reaches Right towards avatar), `bubble.adjustments[1] = -0.10`, `bubble.adjustments[2] = 0.08`.
    - Color theme: Soft Warm Amber fill (`#FEF9EE`), Border Amber (`#F59E0B`).
- **Scene Progress Bar & Vocab Highlighting:** Include a compact progress bar (`1/5..5/5`) in the top-right header, use `defaultRoles` from data (never hardcode `🏪` or `Cashier`), and highlight target vocabulary words inside English dialogue lines (accent color + underline).

### Rule 4: Clean Hero Card Vocabulary Layout (1 Word / Slide)
- Every core vocabulary term has its own dedicated slide.
- **Header:** Keep ONLY the category kicker (e.g. `[VOCABULARY (01/15)]`) and scenario subtitle. Do **NOT** repeat the vocabulary word in the slide header.
- **Left 40% (`left: 0.8"`, `width: 4.8"`):** Display **ONLY** the clean transparent PNG from Irasutoya centered inside a rounded card (`#F8FAFC`, border `#E2E8F0`) — **NO** image caption below it.
- **Right 60% (`left: 5.9"`, `width: 6.6"`):** White card with unified hierarchy & colors:
  - Word title (`28pt` bold primary theme color)
  - `[pos] /ipa/` (`[pos]` bold accent color, `/ipa/` muted color, `14pt`)
  - `Meaning: <VI>` (`16pt` bold dark)
  - `COLLOCATIONS:` (`14pt` bold primary theme color + `14pt` dark bullets)
  - `EXAMPLE:` (`14pt` bold primary theme color + `14pt` dark EN + `14pt` italic muted VI)

### Rule 5: 2 Full Script Review Slides per Scenario (2-Column Editorial Transcript)
- Immediately following the Reflex Challenge slides of each scenario, provide:
  1. **FULL SCRIPT (ENGLISH):** All 10 lines arranged in a **2-column transcript** (Turns 01–05 left, 06–10 right) with numbered pill badges, left vertical accent bars (`#2563EB` AI / `#D97706` User), mini-avatar legend in the header, and highlighted target vocabulary (`>= 14pt`).
  2. **BẢN DỊCH TIẾNG VIỆT TOÀN VĂN:** Same 2-column transcript layout using Vietnamese role names from `defaultRoles` (`>= 14pt`).

### Rule 6: Minimalist Cover Slide & No Lesson Outline / Agenda Slide
- **Minimalist Cover Slide (Slide 1):** Clean white background; left side rounded card with Irasutoya illustration (optional short series/year footer inside card); right side **ONLY** the clean topic title (e.g. `At the Hospital 🏥`). No long subtitles or bullet lists.
- **No Lesson Outline / Agenda Slide:** Do **NOT** include a Lesson Outline / Agenda slide; go straight from Cover (Slide 1) to Scenario 1 Vocabulary/Content.

### Rule 7: Dark Reflex Roleplay Challenge Mode (Slide Hội thoại Phản xạ EN/VI)
- Immediately after finishing each scenario's bilingual dialogue scene slides (and before its 2 Full Script Review slides), repeat the same turn-by-turn scene slides in **Dark Reflex Challenge Mode** on a Dark Slate canvas (`#0F172A`):
  - **Opposite / Staff Role (`ai`):** Light bubble (`#FFFFFF`, border `#38BDF8`) with `🔊 LISTEN • <Role>` label and **ONLY the English line** (`17pt` Bold, with target vocab highlighted).
  - **Learner Role (`user`):** Dark bubble (`#1E293B`) with **dashed Amber border** (`MSO_LINE_DASH_STYLE.DASH`, `#F59E0B`, `2.25pt`), `🎤 YOUR TURN — SPEAK IN ENGLISH` label, and **ONLY the Vietnamese cue** (`16pt` Bold/Italic `#FDE68A`).
  - Keep avatars inside light circular halos so they pop cleanly against `#0F172A`, with the same OOXML callout pointers (`-0.535` / `0.535`).

---

## 🛠️ 2. Irasutoya Asset Pipeline

### 2.1. Scraper & Local Cache Engine
- Source: `materials/tools/irasutoya_scraper.py`
- Cache directory: `materials/tools/cached_images/irasutoya/`
- All images are scraped directly from `irasutoya.com` using Japanese/English queries, upgraded to `/s800/` high-resolution transparent PNGs, and cached locally for offline reuse.

### 2.2. Query Mapping Example Table
| Key | Concept | Best Japanese Query |
| :--- | :--- | :--- |
| `char_receptionist` | Front desk staff | `ホテル フロント 女性` |
| `char_guest` | Tourist / Guest with luggage | `旅行者 女性 スーツケース` |
| `char_housekeeper` | Housekeeper / Bed maker | `ベッドメイキング` |
| `char_technician` | Maintenance repairman | `修理 作業員 水道` |
| `vocab_reservation` | Reservation tent card | `予約席` |
| `vocab_key_card` | Hotel key card | `カードキー` |
| `vocab_breakfast` | Breakfast buffet / meal | `朝食` |
| `vocab_clogged_toilet` | Clogged toilet / plunger | `トイレ つまり` |
| `vocab_leaking_water` | Water leaking pipe | `水漏れ 配水管` |

---

## 💻 3. Python-pptx Shared Engine (`irasutoya_deck_engine.py`)

**Always import `materials/tools/irasutoya_deck_engine.py`** instead of duplicating 650+ lines of boilerplate. Minimal template for a new topic:

```python
import os, sys
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
sys.path.extend([SCRIPT_DIR, os.path.join(PROJECT_DIR, "scripts")])

from data_<topic> import <TOPIC>_DATA
from irasutoya_deck_engine import (
    create_deck, save_deck, add_cover_slide, add_hero_vocab_slide, build_standard_scenario
)

def main():
    prs = create_deck()
    add_cover_slide(prs, "<Title> <Emoji>", "<SERIES TAG • 2026>", "<deco_img>.png")
    # 1. Hero Vocab slides (Scenarios 1-3)
    # 2. Scenarios via build_standard_scenario(prs, scen, "01", left_char, right_char, scenes)
    save_deck(prs, OUTPUT_PATH, FALLBACK_PATH)
```

---

## 🧪 4. Quality Verification
Always verify the generated deck:
```powershell
# 1. Regenerate slides
python materials/tools/generate_<topic>_pptx.py

# 2. Check schema and build
node scripts/verify_topics.js

# 3. Geometry audit & visual render check
genoffice slides audit materials/slides/<Topic>.pptx --json
genoffice render materials/slides/<Topic>.pptx --out <scratch_dir> --grid
```
Confirm:
1. All body text is $\ge 14pt$.
2. `genoffice slides audit` reports 0 `out_of_bounds`, `text_overflow`, or `overlap` issues.
3. Visual inspection of rendered PNGs confirms callout pointers aim cleanly at avatars, Dark Reflex slides have crisp contrast, and 2-column Full Script slides have no clipping.
