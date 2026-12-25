# Siddharth T. Selvan

I build machine-learning systems that hold up outside the notebook: measured on data they never trained on, calibrated, tested and deployed.

- **AI Intern, Bosch Global Software Technologies**: optimising models for deployment on edge devices
- **Integrated M.Tech, Computer Science, VIT Vellore**: graduating 2027
- **Bengaluru, India (IST)**: open to full-time remote roles from July 2027

[Email](mailto:siddharth.selvan@gmail.com) · [LinkedIn](https://www.linkedin.com/in/siddharth-thamarai-selvan-443687273/)

---

## Featured: Unmask, a deepfake detector you can check

[![Unmask examining a Stable Diffusion image](https://raw.githubusercontent.com/agreeablestructure95/deepfake-detector/main/docs/screenshot.png)](https://github.com/agreeablestructure95/deepfake-detector)

Upload a photo or video and get a calibrated verdict, a heatmap of the evidence, and an honest "inconclusive" when the model isn't sure.

| Result | On what |
|---|---|
| **0.961 AUC** | Face swaps: 658 DFDC videos never used in training |
| **0.889 / 0.888 AUC** | AI images from BigGAN and Midjourney, two generators left out of training entirely |
| **0 uploads** | Runs in the visitor's browser, with Grad-CAM derived by hand because browsers have no autograd |

What went into it:

- Found and removed two shortcuts that had inflated the first AI-image score from an honest 0.94 to 0.98: GenImage's JPEG-versus-PNG bias, and a resizing step in my own pipeline.
- Video split by video, never by frame; generators held out; scores temperature-calibrated.
- A frozen CLIP encoder with one small trained head per detector; both share a single 101 MB download.
- FastAPI service, a custom web interface, Docker, CI, ONNX export, and a Kaggle notebook for GPU training.

[Live demo](https://agreeablestructure95.github.io/deepfake-detector/) · [Code and write-up](https://github.com/agreeablestructure95/deepfake-detector)

## Tripwire, a prompt-injection firewall for LLM apps

[![Tripwire catching a hidden instruction and a data-exfiltration link in an email](https://raw.githubusercontent.com/agreeablestructure95/tripwire/main/docs/screenshot.png)](https://github.com/agreeablestructure95/tripwire)

Scans user prompts and untrusted documents (emails, web pages, RAG chunks) before they reach a model, and shows which sentence or hidden payload set it off. It decodes instructions hidden in invisible Unicode, base64 and hex, and flags links built to leak data.

| Result | Against ProtectAI's DeBERTa-v3 detector |
|---|---|
| **F1 0.96 / 0.95** on two held-out test sets | 0.88 / 0.92 |
| **23% false alarms** on harmless prompts full of words like "ignore" | 54% |
| **F1 0.34** on deepset, a source it never trained on | 0.58: DeBERTa wins here, and the write-up says why |

Rules, a TF-IDF model and multilingual E5 embeddings, blended on validation data only. It runs entirely in the visitor's browser, with no server and no LLM call.

[Live demo](https://agreeablestructure95.github.io/tripwire/) · [Code and write-up](https://github.com/agreeablestructure95/tripwire)

## HoloCard, AR business cards for web and Android

[![Making an engraved card in HoloCard](https://raw.githubusercontent.com/agreeablestructure95/holocard-app/main/docs/make.jpg)](https://agreeablestructure95.github.io/holocard-app/)

Design a card, hand it out as a QR code, and it stands up in AR when scanned. Live cards update for everyone when their owner edits them, and they are encrypted end to end: the server stores blobs it has no key for.

- AR that needs no WebXR: QR corners tracked in a worker, pose from a homography refined with Gauss-Newton, tested on synthetic video to 1.3 px or less in all seven poses for a live card.
- Holographic foil written as a diffraction shader, and gold leaf on the same path.
- The Android build is installed on an emulator and used by a script in CI on every push.

[Web app](https://agreeablestructure95.github.io/holocard-app/) · [Android app](https://github.com/agreeablestructure95/holocard-app/releases/latest/download/HoloCard.apk) · [Code and write-up](https://github.com/agreeablestructure95/holocard-app)

## Other work

| Project | What it is | Stack |
|---|---|---|
| [F1 Lap Time Predictor](https://github.com/agreeablestructure95/F1-Lap-Predictor-AI-Project) | Small regression exercise predicting lap times per tyre compound | Python, scikit-learn |

## Building next

- **RAG engine with an evaluation harness**: retrieval and answer quality measured, not eyeballed.
- **Agents and security tools**: a job-search agent, a threat-intel copilot, and an on-chain credential verifier.
- **Edge AI compression benchmark**: quantisation, pruning and distillation on public models, with size, latency and accuracy trade-offs on an interactive site.
- **Unmask v2**: CLIP ViT-L/14 with LN-tuning on a GPU, plus cross-dataset tests on FaceForensics++ and Celeb-DF.

## Tools

- **ML:** Python, PyTorch, Hugging Face Transformers, scikit-learn, ONNX Runtime, OpenCV
- **LLM and security:** prompt-injection defence, sentence embeddings, evaluation on held-out data
- **Backend:** FastAPI, Flask, Node.js, Express, REST APIs, MongoDB, PostgreSQL
- **Frontend:** React, JavaScript, HTML, CSS
- **Shipping:** Docker, GitHub Actions, Hugging Face Spaces
