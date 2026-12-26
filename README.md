# Siddharth T. Selvan

I build machine-learning systems that hold up outside the notebook: measured on data they never trained on, calibrated, tested and deployed.

- **AI Intern, Bosch Global Software Technologies**: optimising models for deployment on edge devices
- **Integrated M.Tech, Computer Science, VIT Vellore**: graduating 2027
- **Bengaluru, India (IST)**: open to full-time remote roles from July 2027

[Portfolio](https://agreeablestructure95.github.io/) · [Email](mailto:siddharth.selvan@gmail.com) · [LinkedIn](https://www.linkedin.com/in/siddharth-thamarai-selvan-443687273/)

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

## Razorcut, a video editor you can talk to

[![Razorcut with a plan marked in red on the timeline and transcript](https://raw.githubusercontent.com/agreeablestructure95/razorcut/main/docs/plan.png)](https://github.com/agreeablestructure95/razorcut)

Ask for an edit by voice or in writing. It marks the cuts on a real timeline in grease pencil, waits for a yes, and one undo takes the whole plan back. Decoding, Whisper transcription, Real-ESRGAN upscaling to 8K and RIFE frame interpolation all run in the browser, so footage never leaves the computer.

- Every change, by hand or by the assistant, is an operation on an immutable timeline. 500 splits in a row on a 70-minute recording keep 95% of frames within 21 ms.
- The language model only suggests steps. Each one is checked against the project, and unknown files or impossible ranges are dropped.
- Stabilising, pitch-safe speed changes and the export limiter are written from scratch and tested.

[Code and write-up](https://github.com/agreeablestructure95/razorcut)

## Request for Answers, cited answers from the internet's own standards

[![Request for Answers, on green-bar printer paper](https://raw.githubusercontent.com/agreeablestructure95/request-for-answers/main/docs/home.jpg)](https://request-for-answers-six.vercel.app/)

Retrieval over 772 RFCs with a language model on top. Every claim must come with an exact quote, and the server drops any claim whose quote isn't in the source.

| Result | On 577 real Stack Exchange questions kept out of training |
|---|---|
| **48%** exact section in the top five | 23% for the same embedding model off the shelf, 19% for keyword search |
| **77%** right RFC in the top five | 50% and 40% |
| **25 ms** per search | On two CPU cores, with a 33 MB model |

- The benchmark is built from people's own citations: 1,853 questions answered with "see RFC 7231, section 4.3.1".
- Only the question encoder is fine-tuned, so each training step scores against all 41,721 passages, on a CPU.
- A popular reranker was tested and dropped: two seconds slower and no better.

[Live demo](https://request-for-answers-six.vercel.app/) · [Code and write-up](https://github.com/agreeablestructure95/request-for-answers)

## Ten Laps Ahead, Formula 1 pace forecasts that score themselves

[![A race stopped at lap 20 with the forecast and what happened](https://raw.githubusercontent.com/agreeablestructure95/ten-laps-ahead/main/docs/page.jpg)](https://agreeablestructure95.github.io/ten-laps-ahead/)

Stop any 2026 race at any lap, see each driver's next ten laps on the same tyres, then see what happened. Trained on 2023 and 2024 and tested on a season with new cars. It beats "no change" in 21 of 23 races, by 6% overall, and the page says how small that is.

[Live demo](https://agreeablestructure95.github.io/ten-laps-ahead/) · [Code and write-up](https://github.com/agreeablestructure95/ten-laps-ahead)

## Building next

- **Agents and security**: a threat-intel copilot, a job-search agent and an on-chain credential verifier.
- **Edge AI compression benchmark**: quantisation, pruning and distillation on public models, with size, latency and accuracy trade-offs.
- **Unmask v2**: CLIP ViT-L/14 with LN-tuning on a GPU, plus cross-dataset tests on FaceForensics++ and Celeb-DF.

## Tools

- **ML:** Python, PyTorch, Hugging Face Transformers, scikit-learn, LightGBM, ONNX Runtime, OpenCV
- **LLM and security:** retrieval-augmented generation, embedding fine-tuning, prompt-injection defence, evaluation on held-out data
- **Backend:** FastAPI, Flask, Node.js, Express, REST APIs, MongoDB, PostgreSQL
- **Frontend:** React, TypeScript, Three.js, HTML, CSS
- **Shipping:** Docker, GitHub Actions, GitHub Pages, Cloudflare Workers, Android via Capacitor
