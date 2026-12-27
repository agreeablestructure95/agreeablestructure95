<a href="https://agreeablestructure95.github.io/">
  <picture>
    <source media="(max-width: 700px)" srcset="https://raw.githubusercontent.com/agreeablestructure95/agreeablestructure95/art/tall.svg">
    <img src="https://raw.githubusercontent.com/agreeablestructure95/agreeablestructure95/art/wide.svg" width="100%" alt="Siddharth T. Selvan. I build machine learning and test it on data it has never seen. On a rainy street under a red sky, a chameleon walks a wire hung with lanterns: 2022, M.Tech starts at VIT Vellore; 2023, web intern at WorxWide; July 2026, AI intern at Bosch; and now, six projects built and tested. It is reaching for a lantern that isn't lit yet: July 2027, free for a full-time role.">
  </picture>
</a>

<p align="center">
<a href="https://github.com/agreeablestructure95/deepfake-detector"><picture><source media="(max-width: 700px)" srcset="https://raw.githubusercontent.com/agreeablestructure95/agreeablestructure95/art/unmask-tall.svg"><img src="https://raw.githubusercontent.com/agreeablestructure95/agreeablestructure95/art/unmask-wide.svg" alt="Unmask"></picture></a>
<a href="https://github.com/agreeablestructure95/tripwire"><picture><source media="(max-width: 700px)" srcset="https://raw.githubusercontent.com/agreeablestructure95/agreeablestructure95/art/tripwire-tall.svg"><img src="https://raw.githubusercontent.com/agreeablestructure95/agreeablestructure95/art/tripwire-wide.svg" alt="Tripwire"></picture></a>
<a href="https://github.com/agreeablestructure95/normative"><picture><source media="(max-width: 700px)" srcset="https://raw.githubusercontent.com/agreeablestructure95/agreeablestructure95/art/normative-tall.svg"><img src="https://raw.githubusercontent.com/agreeablestructure95/agreeablestructure95/art/normative-wide.svg" alt="Normative"></picture></a>
<a href="https://github.com/agreeablestructure95/holocard-app"><picture><source media="(max-width: 700px)" srcset="https://raw.githubusercontent.com/agreeablestructure95/agreeablestructure95/art/holocard-tall.svg"><img src="https://raw.githubusercontent.com/agreeablestructure95/agreeablestructure95/art/holocard-wide.svg" alt="HoloCard"></picture></a>
<a href="https://github.com/agreeablestructure95/paceline"><picture><source media="(max-width: 700px)" srcset="https://raw.githubusercontent.com/agreeablestructure95/agreeablestructure95/art/paceline-tall.svg"><img src="https://raw.githubusercontent.com/agreeablestructure95/agreeablestructure95/art/paceline-wide.svg" alt="Paceline"></picture></a>
</p>

**[Portfolio](https://agreeablestructure95.github.io/)** · **[Résumé](https://agreeablestructure95.github.io/assets/Siddharth_Selvan_Resume.pdf)** · **[LinkedIn](https://www.linkedin.com/in/siddharth-thamarai-selvan-443687273/)** · **[Email](mailto:siddharth.selvan@gmail.com)**

Each sign opens a project. Its live demo is checked every morning, and if one doesn't answer, that sign goes dark and the chameleon goes grey until I fix it.

## Projects

Tap one for its code, how it works and where it falls short. Each number is measured on data the model never trained on, or by a test in the repository.

<a href="https://github.com/agreeablestructure95/deepfake-detector"><img src="cards/unmask.webp" width="410" alt="Unmask spots deepfakes and AI images, on your own device. 0.961 AUC on 658 face-swap videos it never trained on."></a>
<a href="https://github.com/agreeablestructure95/tripwire"><img src="cards/tripwire.webp" width="410" alt="Tripwire catches prompt injection before a model reads it. 23% false alarms on tricky harmless prompts, against 54% for ProtectAI's detector."></a>
<a href="https://github.com/agreeablestructure95/normative"><img src="cards/normative.webp" width="410" alt="Normative answers from the internet's own standards, quoted word for word. The exact section is in the top five for 48% of 577 unseen questions, up from 23%."></a>
<a href="https://github.com/agreeablestructure95/razorcut"><img src="cards/razorcut.webp" width="410" alt="Razorcut is a video editor you talk to, and it asks before it cuts. 500 edits in a row on a 70-minute recording with 95% of frames within 21 ms."></a>
<a href="https://github.com/agreeablestructure95/holocard-app"><img src="cards/holocard.webp" width="410" alt="HoloCard makes business cards that stand up in AR and stay up to date. Median tracking error of 1.3 pixels or less in all seven synthetic test poses."></a>
<a href="https://github.com/agreeablestructure95/paceline"><img src="cards/paceline.webp" width="410" alt="Paceline stops any 2026 Formula 1 race and forecasts the next ten laps. It beat 'nothing changes' in 21 of 23 races of a season it never saw."></a>

**Try them live:** [Unmask](https://agreeablestructure95.github.io/deepfake-detector/) · [Tripwire](https://agreeablestructure95.github.io/tripwire/) · [Normative](https://request-for-answers-six.vercel.app/) · [HoloCard](https://agreeablestructure95.github.io/holocard-app/) ([Android app](https://github.com/agreeablestructure95/holocard-app/releases/latest/download/HoloCard.apk)) · [Paceline](https://agreeablestructure95.github.io/paceline/)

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
