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
| **178 KB** | Per detector checkpoint: only CLIP's LayerNorms and a linear head are tuned |

What went into it:

- Found and removed two shortcuts that had inflated the first AI-image score from an honest 0.94 to 0.98: GenImage's JPEG-versus-PNG bias, and a resizing step in my own pipeline.
- Video split by video, never by frame; generators held out; scores temperature-calibrated.
- FastAPI service, a custom web interface, Docker, CI, ONNX INT8 export, and a Kaggle notebook for GPU training.

[Code and write-up](https://github.com/agreeablestructure95/deepfake-detector)

## Other work

| Project | What it is | Stack |
|---|---|---|
| [HoloCard](https://github.com/agreeablestructure95/holocard-app) | AR business cards: profile editor, QR sharing and a 3D card viewer in the browser | React, Three.js, Node, PostgreSQL |
| [F1 Lap Time Predictor](https://github.com/agreeablestructure95/F1-Lap-Predictor-AI-Project) | Small regression exercise predicting lap times per tyre compound | Python, scikit-learn |

## Building next

- **Edge AI compression benchmark**: quantisation, pruning and distillation on public models, with size, latency and accuracy trade-offs on an interactive site.
- **Unmask v2**: CLIP ViT-L/14 with LN-tuning on a GPU, plus cross-dataset tests on FaceForensics++ and Celeb-DF.

## Tools

**ML:** Python, PyTorch, Hugging Face Transformers, scikit-learn, ONNX Runtime, OpenCV
**Backend:** FastAPI, Flask, Node.js, Express, REST APIs, MongoDB, PostgreSQL
**Frontend:** React, JavaScript, HTML, CSS
**Shipping:** Docker, GitHub Actions, Hugging Face Spaces
