# LEXICON-VERIFY-001 — read-only integrity & ontology audit
Dock ticket: `TKT-4d64cfc4e74cf9d9` | Work order: `LEXICON-VERIFY-001`  
Generated: 2026-12-26T21:55:30Z

- source unchanged: **True**
- discrepancies: **6**
- report sha256: `06ce85d446bda46b49f31d31d266d667ee1c11e8f8413b803bd006b0a6a1c2a5`

## Check summary

| Check | Result |
|---|---|
| provenance | glottolog_spoken_l1=confirmed, ethnologue_28th=confirmed, unicode_17_scripts=confirmed |
| typed ontology explicit registry | False |
| allocation total==800000 | True |
| allocation contiguous | True |
| allocation balanced remainder | False |
| historic status fields | False |
| cartography many-to-many | False |
| math confidence fields | False |
| glyph_biome roundtrip | True |
| PXLF decode-encode-decode | True |
| game refs dangling | [] |

## Discrepancies

| ID | Severity | Area | Detail | Proposed fix |
|---|---|---|---|---|
| ALLOC-REMAINDER | high | allocation | 800000/26 gives remainder 6; current spans {'min': 30750, 'max': 30770, 'count_30770': 25, 'count_30769': 0, 'other': {'Z': 30750}} (unbalanced, last node absorbed remainder) | 800000 = 26*30769 + 6; 6 letters get 30770, 20 get 30769; apply remainder to first 6 letters A-F; reissue ledger (requires separate approved edit) |
| ONTO-NO-TYPED-REGISTRY | medium | ontology | node types described in prose only; no explicit machine-readable node_types registry / allowed transitions | add node_types[] + allowed edge transition matrix to matrix schema |
| TAUT-RELATIONS | medium | tautology | serialization_roundtrip, canonical_identity, semantic_equivalence not declared as separate relations | declare three distinct relation predicates; keep hash == canonical_identity only |
| HIST-STATUS | medium | historic-systems | historic systems lack explicit status field (deciphered/undeciphered/partially): Cuneiform, Egyptian hieroglyphs, Indus script, Oracle bone script, Phoenician alphabet, Brahmi, Maya glyphs, Greek alphabet, Latin alphabet, Arabic script | add status + typology class; mark Indus undeciphered |
| CART-MANY-TO-MANY | medium | cartography | script cartography is single core_region string per script; no many-to-many historical/current/minority usage | change regions to list of {region, usage:historical|current|minority, period} |
| MATH-CONFIDENCE | low | semantic | Mandarin-English math terms have notes/polysemy flags but no translation confidence or context field | add context + confidence + polysemy[] per term |

## Classification

```json
{
  "confirmed": [
    "26 lexicon_ledger A-Z slot ranges (contiguous, sum=800000)",
    "Glottolog live L1 count 7685",
    "Unicode live 172 scripts"
  ],
  "proposed": [
    "landed game grapheme letters (OpenArena, Skate3, Minetest, Mari0)",
    "amalgamation plans"
  ],
  "disputed": [
    "Ethnologue 7159 vs Glottolog 7685 (different units: living inventory vs spoken L1 entries)",
    "language/dialect boundary (method-dependent)"
  ],
  "undeciphered": [
    "Indus script"
  ]
}
```

