# packages/shared

`labels.json` is the 59 YOLO26 classes in model order (`id` = class id the model outputs).
It was generated from the trained `best.pt`, so regenerate it whenever you retrain with different classes.

| kind | count | example | meaning |
|---|---|---|---|
| `vowel` | 3 | `a`, `e_i`, `o_u` | standalone vowels |
| `syllable` | 14 | `ba`, `nga` | consonant + inherent /a/ |
| `syllable_kudlit` | 28 | `be_bi`, `bo_bu` | consonant + kudlit (above = e/i, below = o/u) |
| `consonant_virama` | 14 | `b`, `ng`, `d_r` | bare consonant with virama / krus-kudlit — **B17+ only** |

Rule for the script check: if any detected class has `"b17plus_only": true`, the image is **modern B17+**; otherwise it is **pre-colonial B17**.

Used by the server from Python (`json.load`) and by the app from TypeScript (`import labels from "@labimpito/shared"`).
