# Language Matrix (language, dialect, script, semantics, cartography)
Generated: 2026-12-26T21:50:40Z

## Counts (sourced, dated)

```json
{
  "living_languages": {
    "ethnologue_28th_2025": 7159,
    "ethnologue_27th_2024": 7164,
    "glottolog_5_4_2026_spoken_l1": 7685,
    "glottolog_5_4_all_languoids": 8243,
    "iso_639_3_note": "~7,900 codes incl. macrolanguages; Ethnologue aligned to ISO 639-3",
    "families": {
      "ethnologue": 159,
      "glottolog": 245,
      "glottolog_isolates": 183
    },
    "sources": [
      "https://www.ethnologue.com/ethnoblog/welcome-28th-edition/ (2025-02-21)",
      "https://glottolog.org/glottolog/glottologinformation (accessed 2026)"
    ]
  },
  "dialects": {
    "exact_world_total": null,
    "reason": "language vs dialect boundary is not discrete; counts vary by source, method, and politics",
    "ethnologue_rule": "distinct speech varieties, ~85% lexical similarity / intelligibility threshold",
    "glottolog": "languoids include families, languages, dialects; all=8243 (spoken L1=7685, sign=228, pidgin=87, etc.)",
    "macrolanguage_example": "ISO zho (Chinese) expands to cmn/yue/wuu/nan/hak/gan/hsn/cdo/cjy/cpx/czh/czo/mnp (+pinghua) — one macrolanguage, many individual languages"
  },
  "scripts": {
    "unicode_16_0_2024": {
      "scripts": 168,
      "assigned_chars": 154998
    },
    "unicode_17_0_2025": {
      "scripts": 172
    },
    "source": "https://www.unicode.org/standard/supported.html",
    "note": "Unicode encodes scripts, not languages; one script may serve many languages and one language may use several scripts"
  },
  "letter_inventories": {
    "latin": 26,
    "greek": 24,
    "cyrillic": 33,
    "arabic": 28,
    "hebrew": 22,
    "devanagari_varnamala": 47,
    "hangul_basic_jamo": 24,
    "hangul_modern_jamo": 40,
    "han_cjk_unified_basic": 20992,
    "kangxi_radicals_total": 47035,
    "pxlf_agnostic_glyphs": 95
  }
}
```

## Historic symbolic systems

| System | Start | Region | Kind |
|---|---|---|---|
| Cuneiform | c. 3400 BCE | Sumer/Mesopotamia | logo-syllabic |
| Egyptian hieroglyphs | c. 3200 BCE | Nile valley | logo-consonantal |
| Indus script | c. 2600 BCE | Indus valley | undeciphered |
| Oracle bone script | c. 1250 BCE | China | logographic |
| Phoenician alphabet | c. 1050 BCE | Levant | consonantal alphabet (22) |
| Brahmi | c. 300 BCE | South Asia | abugida |
| Maya glyphs | c. 300 BCE | Mesoamerica | logo-syllabic |
| Greek alphabet | c. 800 BCE | Aegean | alphabet (24) |
| Latin alphabet | c. 700 BCE | Italy | alphabet (26 modern) |
| Arabic script | c. 5th c CE | Arabia | abjad (28) |

## Ontology / tautology / teleology

- ontology: typed entity graph: script -> language -> dialect -> lexeme -> glyph; each node has id, source, status, proof
- tautology: identity laws over the graph (A=A per type; every glyph must round-trip to its own stroke set; hash-pinned)
- teleology: goal function per node: glyph -> terrain/biome -> game slot -> planet channel (execution purpose)
- iteration: lexical graph iterates by glyph -> stroke graph (lib/glyph_biome.py): strokes=edges, junctions=nodes, counters=faces

## Math semantics: Mandarin -> English

| 中文 | Pinyin | English | Semantic note |
|---|---|---|---|
| 数 | shù | number | number as count/quantity |
| 数学 | shùxué | mathematics | lit. number-study |
| 函数 | hánshù | function | lit. containing-number |
| 映射 | yìngshè | mapping | lit. reflect/shoot; also 函数 sometimes used loosely |
| 集合 | jíhé | set | lit. gather-together |
| 向量 / 矢量 | xiàngliàng / shǐliàng | vector | direction-quantity vs arrow-quantity; both standard |
| 矩阵 | jǔzhèn | matrix | lit. rectangular array |
| 方程 | fāngchéng | equation | fāng 方 = square/method; not the same metaphor as English 'equal' |
| 等式 | děngshì | equality | lit. equal-expression |
| 导数 / 微分 | dǎoshù / wēifēn | derivative / differential | guiding-number vs tiny-split; calculus splits differently in pedagogy |
| 积分 | jīfēn | integral | lit. accumulate-divide |
| 极限 | jíxiàn | limit | lit. extreme-limit |
| 无穷 | wúqióng | infinity | lit. no-poor/no-end |
| 连续 / 离散 | liánxù / lísàn | continuous / discrete | connect-continue vs leave-scatter |
| 概率 | gàilǜ | probability | lit. approximate-rate |
| 统计 | tǒngjì | statistics | lit. total-count |
| 几何 | jǐhé | geometry | lit. how-much harmony (classical translation of 'geometry') |
| 拓扑 | tuòpū | topology | phonetic loan |
| 逻辑 | luóji | logic | phonetic loan |
| 质量 | zhìliàng | mass (also: quality) | AMBIGUOUS: 质量 = mass AND quality; 重量 zhòngliàng = weight |
| 重量 | zhòngliàng | weight | lit. heavy-quantity; distinct from 质量 mass |
| 范畴 | fànchóu | category | lit. scope-domain (translation of Kant's Kategorie) |
| 抽象 / 具体 | chōuxiàng / jùtǐ | abstract / concrete | pull-image vs embodied-body |
| 公理 / 定理 | gōnglǐ / dìnglǐ | axiom / theorem | public-principle vs fixed-principle |
| 归纳 / 演绎 | guīnà / yǎnyì | induction / deduction | return-receive vs unfold-deduce |
| 算子 | suànzǐ | operator | lit. calculating-child |

## Script cartography

| Script | Core region | Direction |
|---|---|---|
| Latin | Europe, Americas, Oceania, Africa (colonial spread) | LTR |
| Greek | Greece, Cyprus; historic Mediterranean | LTR |
| Cyrillic | Eastern Europe, Central/Northern Asia | LTR |
| Arabic | Middle East, North Africa | RTL |
| Hebrew | Israel/Levant | RTL |
| Devanagari | South Asia (India, Nepal) | LTR |
| Han (CJK) | East Asia (China, Taiwan, Japan kanji, historic Korea/Vietnam) | LTR (historic vertical) |
| Kana (Hiragana/Katakana) | Japan | LTR vertical/horizontal |
| Hangul | Korea | LTR (historic vertical) |
| Ge'ez | Ethiopia/Eritrea | LTR |

## Lexicon graph

- letter nodes: 26; district space: 800000
- source: `session_audit/stage30/lexicon_ledger.json`

## Honest limits

- No exact universal count of dialects exists; Ethnologue/Glottolog are curated inventories, not complete census.
- Unicode encodes scripts, not languages; 172 scripts (Unicode 17.0) != 7,159 living languages.
- Game->letter map is a scaffold: fixed A-Z assignments come from the live lexicon ledger; new landed games get proposed letter sets pending glyph_biome proof.
