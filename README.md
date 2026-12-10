# LABIMPITO

Baybayin ↔ Filipino and Filipino → English translation system. It recognizes pre-colonial **B17**
and modern **B17+** Baybayin from a captured or uploaded image.

```
labimpito/
├─ apps/mobile/        React Native app (client) — UI being prototyped in Figma first
├─ services/api/       FastAPI server — YOLO26, lexical reconstruction, GPT-4o
├─ ml/training/        YOLO26 training, evaluation, webcam demo
├─ packages/shared/    labels.json — 59 class labels shared by app and server
├─ pyproject.toml      uv workspace (ml/training + services/api)
└─ package.json        JS workspace (apps/* + packages/*)
```

```
React Native app (client) ──► FastAPI (server) ──► OpenAI GPT-4o
```

## Python setup

```powershell
uv sync --all-packages
```

One `.venv` and one `uv.lock` at the root are shared by every Python project. PyTorch comes from the CUDA 13.2 index.
