<a href="https://agreeablestructure95.github.io/">
  <picture>
    <source media="(max-width: 700px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/agreeablestructure95/agreeablestructure95/art/tall-dark.svg">
    <source media="(max-width: 700px)" srcset="https://raw.githubusercontent.com/agreeablestructure95/agreeablestructure95/art/tall-light.svg">
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/agreeablestructure95/agreeablestructure95/art/wide-dark.svg">
    <img src="https://raw.githubusercontent.com/agreeablestructure95/agreeablestructure95/art/wide-light.svg" width="100%" alt="Siddharth T. Selvan. I build machine learning and test it on data it has never seen. A colour-changing chameleon walks along a branch that marks 2022, M.Tech starts at VIT Vellore; 2023, web intern at WorxWide; July 2026, AI intern at Bosch; and now, six projects built and tested. It is reaching for July 2027, free for a full-time role. The corner shows how many live demos answered this morning.">
  </picture>
</a>

**[Portfolio](https://agreeablestructure95.github.io/)** · **[Résumé](https://agreeablestructure95.github.io/assets/Siddharth_Selvan_Resume.pdf)** · **[LinkedIn](https://www.linkedin.com/in/siddharth-thamarai-selvan-443687273/)** · **[Email](mailto:siddharth.selvan@gmail.com)**

The chameleon checks my live demos every morning. If one is down, it goes grey and its eye droops until I fix it.

## Projects

Tap one to try it. Each number is measured on data the model never trained on, or by a test in the repository.

<a href="https://agreeablestructure95.github.io/deepfake-detector/"><img src="cards/unmask.webp" width="410" alt="Unmask spots deepfakes and AI images, on your own device. 0.961 AUC on 658 face-swap videos it never trained on."></a>
<a href="https://agreeablestructure95.github.io/tripwire/"><img src="cards/tripwire.webp" width="410" alt="Tripwire catches prompt injection before a model reads it. 23% false alarms on tricky harmless prompts, against 54% for ProtectAI's detector."></a>
<a href="https://request-for-answers-six.vercel.app/"><img src="cards/normative.webp" width="410" alt="Normative answers from the internet's own standards, quoted word for word. The exact section is in the top five for 48% of 577 unseen questions, up from 23%."></a>
<a href="https://github.com/agreeablestructure95/razorcut"><img src="cards/razorcut.webp" width="410" alt="Razorcut is a video editor you talk to, and it asks before it cuts. 500 edits in a row on a 70-minute recording with 95% of frames within 21 ms."></a>
<a href="https://agreeablestructure95.github.io/holocard-app/"><img src="cards/holocard.webp" width="410" alt="HoloCard makes business cards that stand up in AR and stay up to date. Median tracking error of 1.3 pixels or less in all seven synthetic test poses."></a>
<a href="https://agreeablestructure95.github.io/paceline/"><img src="cards/paceline.webp" width="410" alt="Paceline stops any 2026 Formula 1 race and forecasts the next ten laps. It beat 'nothing changes' in 21 of 23 races of a season it never saw."></a>

**Code, method and where each one falls short:** [Unmask](https://github.com/agreeablestructure95/deepfake-detector) · [Tripwire](https://github.com/agreeablestructure95/tripwire) · [Normative](https://github.com/agreeablestructure95/normative) · [Razorcut](https://github.com/agreeablestructure95/razorcut) · [HoloCard](https://github.com/agreeablestructure95/holocard-app) ([Android app](https://github.com/agreeablestructure95/holocard-app/releases/latest/download/HoloCard.apk)) · [Paceline](https://github.com/agreeablestructure95/paceline)

> If a score looks too good, find the leak.

I learned that one on Unmask. Its first image model scored 0.98 because it had noticed that the real photos were JPEGs and the generated ones were PNGs. Two shortcuts removed, the honest number is 0.94.

## Tools

- **Machine learning:** Python, PyTorch, Hugging Face Transformers, scikit-learn, LightGBM, ONNX Runtime, OpenCV
- **Language models and security:** retrieval-augmented generation, embedding fine-tuning, prompt-injection defence, evaluation on held-out data
- **Back end:** FastAPI, Flask, Node.js, Express, REST APIs, MongoDB, PostgreSQL
- **Front end:** React, TypeScript, Three.js, HTML, CSS
- **Shipping:** Docker, GitHub Actions, GitHub Pages, Vercel, Cloudflare Workers, Android via Capacitor

## Next

- **Pin for Pin:** reads two chips' datasheets and says, pin by pin, whether one can replace the other
- **Edge AI compression benchmark:** quantization, pruning and distillation on public models, with the size, speed and accuracy each one costs
- **Unmask v2:** a larger CLIP model, tested on datasets it has never met
