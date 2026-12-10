# services/api — LABIMPITO server (FastAPI)

Not built yet. This is the **server**; the React Native app in `apps/mobile` is the **client**.

Planned pipeline for `POST /recognize`:

1. **YOLO26** (`ml/training/.../best.pt`) detects Baybayin glyphs and diacritics.
2. **Script check**: any bare consonant with virama / krus-kudlit → modern **B17+**, otherwise pre-colonial **B17**.
3. **Lexical reconstruction** restores omitted consonants and keeps candidates found in the Filipino lexicon.
4. **GPT-4o** ranks the candidates into the top 3 Filipino readings and translates Filipino → English.

Other planned endpoints:

- `POST /translate/fil-to-baybayin` (rule-based)
- `POST /translate/fil-to-en` (GPT-4o)

Secrets (`OPENAI_API_KEY`) go in `services/api/.env`, which is git-ignored.
