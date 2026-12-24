<p align="center"><a href="https://salman-khan.dev"><img src="assets/v2/intro-banner.svg" width="100%" alt="Salman Khan, Forward Deployed Engineer and AI Engineer. I take AI from a real problem to a system people use. Open to FDE roles."/></a></p>

<p align="center"><a href="https://salman-khan.dev"><img src="assets/v2/terminal.svg" width="100%" alt="Profile: Salman Khan, Forward Deployed Engineer and AI Engineer in Islamabad, focused on AI agents, BS AI at NUML, open to FDE roles"/></a></p>

I take AI agents from a real problem to a system people can use. That means working out what is actually needed, building the model, API and interface around it, then deploying it where the work happens.

At DevRolin I worked on voice agents handling live calls and helped cut response latency from 500 ms to 300 ms. For my final year project I led a team of three building retail surveillance designed to run entirely on local hardware, so no footage leaves the shop.

<br/>

<h3><a href="#readme"><img src="assets/v2/s-how.svg" width="100%" alt="How I work"/></a></h3>

<p align="center"><a href="https://salman-khan.dev"><img src="assets/v2/loop.svg" width="100%" alt="How I work: discover the real problem, build the model, API and interface, deploy to cloud, edge or live calls, measure real use, then feed what I learn back in"/></a></p>

<br/>

<h3><a href="#readme"><img src="assets/v2/s-work.svg" width="100%" alt="Selected work"/></a></h3>

<p align="center"><a href="https://surveillixai.com"><img src="assets/v2/p-surveillix.svg" width="100%" alt="Surveillix AI: edge AI, multi-agent retail security"/></a></p>

<p align="center">
  <a href="https://surveillixai.com"><img src="assets/v2/b-site.svg" width="30%" alt="Surveillix website"/></a>
  <a href="https://www.kaggle.com/datasets/codewithsalty/intrusion-surveillix-master-dataset-v3"><img src="assets/v2/b-data.svg" width="30%" alt="Surveillix dataset on Kaggle"/></a>
</p>

<p align="center">
  <a href="https://github.com/codewithsalty/Suraksha-AI"><img src="assets/v2/p-suraksha.svg" width="49%" alt="Suraksha AI"/></a>
  <a href="https://github.com/codewithsalty/aqi-predictor"><img src="assets/v2/p-aqi.svg" width="49%" alt="Pearls AQI"/></a>
  <br/>
  <a href="https://github.com/codewithsalty/Suraksha-AI"><img src="assets/v2/b-code.svg" width="24%" alt="Suraksha AI code on GitHub"/></a>
  <a href="https://suraksha-ai-pakistan.netlify.app"><img src="assets/v2/b-live.svg" width="24%" alt="Open Suraksha AI live"/></a>
  <a href="https://github.com/codewithsalty/aqi-predictor"><img src="assets/v2/b-code.svg" width="24%" alt="Pearls AQI code on GitHub"/></a>
  <a href="https://pearls-aqi.vercel.app"><img src="assets/v2/b-live.svg" width="24%" alt="Open Pearls AQI live"/></a>
</p>

<p align="center">
  <a href="https://github.com/codewithsalty/Taleem-AI"><img src="assets/v2/p-taleem.svg" width="49%" alt="Taleem AI"/></a>
  <a href="https://callrolin.com/"><img src="assets/v2/p-callrolin.svg" width="49%" alt="CallRolin"/></a>
  <br/>
  <a href="https://github.com/codewithsalty/Taleem-AI"><img src="assets/v2/b-code.svg" width="24%" alt="Taleem AI code on GitHub"/></a>
  <a href="https://taleem-ai.vercel.app"><img src="assets/v2/b-live.svg" width="24%" alt="Open Taleem AI live"/></a>
  <a href="https://callrolin.com/"><img src="assets/v2/b-wsite.svg" width="49%" alt="CallRolin website"/></a>
</p>

<p align="center">
  <a href="https://github.com/codewithsalty/PakistanSecurityMonitor"><img src="assets/v2/p-psm.svg" width="49%" alt="Pakistan Security Monitor"/></a>
  <a href="https://github.com/codewithsalty/NeuroAssist-Ai"><img src="assets/v2/p-neuroassist.svg" width="49%" alt="NeuroAssist AI"/></a>
  <br/>
  <a href="https://github.com/codewithsalty/PakistanSecurityMonitor"><img src="assets/v2/b-code.svg" width="24%" alt="Pakistan Security Monitor code on GitHub"/></a>
  <a href="https://paksecuritymonitor.streamlit.app"><img src="assets/v2/b-live.svg" width="24%" alt="Open Pakistan Security Monitor live"/></a>
  <a href="https://github.com/codewithsalty/NeuroAssist-Ai"><img src="assets/v2/b-code.svg" width="24%" alt="NeuroAssist AI code on GitHub"/></a>
  <a href="https://neuroassistai.vercel.app"><img src="assets/v2/b-live.svg" width="24%" alt="Open NeuroAssist AI live"/></a>
</p>

<p align="center">
  <a href="https://salman-khan.dev/ai-ml"><img src="assets/v2/p-medguardian.svg" width="49%" alt="MedGuardian AI"/></a>
  <a href="https://github.com/codewithsalty/Internship-Tasks-ElevvoPathways--AIML"><img src="assets/v2/p-elevvo.svg" width="49%" alt="Elevvo ML Lab"/></a>
  <br/>
  <a href="https://salman-khan.dev/ai-ml"><img src="assets/v2/b-wport.svg" width="49%" alt="Open portfolio"/></a>
  <a href="https://github.com/codewithsalty/Internship-Tasks-ElevvoPathways--AIML"><img src="assets/v2/b-code.svg" width="24%" alt="Elevvo ML Lab code on GitHub"/></a>
  <a href="https://students-score-predictor.streamlit.app"><img src="assets/v2/b-live.svg" width="24%" alt="Open Elevvo ML Lab live"/></a>
</p>

<details>
<summary><b>More about Surveillix AI, my final year project</b></summary>
<br/>

Retail surveillance for shops that cannot afford commercial AI platforms or rely on a steady connection. Detection runs on an NVIDIA Jetson Orin Nano fed by five cameras. A LangGraph agent layer on a local laptop then cross-checks other camera angles before it raises an alert. Nothing leaves the building.

The dataset work mattered as much as the model:

- We merged 29 public sources, and a teacher model proposed about 62,000 missing person boxes.
- Our audit found that up to 47% of validation images came from the same sources as the training images, so we split the whole dataset again by source.

| Model | Trained on | Precision | Recall | mAP@50 |
|---|---:|---:|---:|---:|
| Intrusion, YOLO11n | 47,044 images, 6 classes | 0.687 | 0.609 | 0.637 |
| Shoplifting, YOLO26s | 16,547 images | 0.688 | 0.560 | 0.578 |

These are test-set scores. The shoplifting data was re-split by source video, so no video appears in both training and test. That model runs at about 91 FPS on recorded video with TensorRT FP16.

</details>

<details>
<summary><b>Smaller repos</b></summary>
<br/>

| Repo | What is inside |
|---|---|
| [Voice-Based-Weather-App](https://github.com/codewithsalty/Voice-Based-Weather-App) | Ask for a city, hear the weather |
| [RoboSpeaker](https://github.com/codewithsalty/RoboSpeaker-MiniProject-python) | Text to speech for macOS in one file |
| [Python-Projects](https://github.com/codewithsalty/Python-Projects) | PDF merger and image resizer |
| [CodAlpha_Python](https://github.com/codewithsalty/CodAlpha_Python) | Pattern chatbot and hangman |
| [CodAlpha_Java](https://github.com/codewithsalty/CodAlpha_Java) | Console banking and grade tracker |
| [CODSOFT](https://github.com/codewithsalty/CODSOFT) | Calculator, password generator, to-do list |

</details>

<br/>

<h3><a href="#readme"><img src="assets/v2/s-agents.svg" width="100%" alt="Agent workflows"/></a></h3>

<p align="center">
  <a href="https://salman-khan.dev/project/langgraph-based-resume-screener"><img src="assets/v2/a-screener.svg" width="49%" alt="Resume Screener"/></a>
  <a href="https://salman-khan.dev/project/data-analyst"><img src="assets/v2/a-analyst.svg" width="49%" alt="Data Analyst"/></a>
</p>

<p align="center">
  <a href="https://salman-khan.dev/project/ai-sales-outreach-automation"><img src="assets/v2/a-outreach.svg" width="49%" alt="Sales Outreach"/></a>
  <a href="https://salman-khan.dev/project/ticket-triage"><img src="assets/v2/a-triage.svg" width="49%" alt="Ticket Triage"/></a>
</p>

<br/>

<h3><a href="#readme"><img src="assets/v2/s-stack.svg" width="100%" alt="Tech stack"/></a></h3>

<p align="center"><a href="https://github.com/codewithsalty?tab=repositories"><img src="assets/v2/stack.svg" width="100%" alt="Tech stack: Python, PyTorch, TensorFlow, OpenCV, YOLO, scikit-learn, Hugging Face, LangChain, TypeScript, JavaScript, React, Next.js, Tailwind, FastAPI, Django, Flask, PostgreSQL, MongoDB, MySQL, Redis, Firebase, Pandas, NumPy, Streamlit, Docker, AWS, GCP, Azure, Linux, Git, GitHub, GitHub Actions"/></a></p>

<br/>

<h3><a href="#readme"><img src="assets/v2/s-experience.svg" width="100%" alt="Experience"/></a></h3>

<p align="center"><a href="https://www.linkedin.com/in/s4lmankhan"><img src="assets/v2/timeline.svg" width="100%" alt="Freelance AI and Full Stack Developer since 2024; 10Pearls, Data Science Intern, March to June 2026; DevRolin, AI Engineer Intern, September to December 2025; Elevvo Pathways, Machine Learning Intern, September to November 2025; NUML Summer Program, AI Engineer Intern, 2025"/></a></p>

<br/>

<h3><a href="#readme"><img src="assets/v2/s-wins.svg" width="100%" alt="Wins"/></a></h3>

<p align="center"><a href="https://www.linkedin.com/in/s4lmankhan"><img src="assets/v2/wins.svg" width="100%" alt="First of 54 teams at VisioSpark 2025, URAAN Techathon Stage 2 leading a team of four, CEH v13 with 112 of 125 points, 89.7th percentile in the HEC national skills test"/></a></p>

I am also Campus Organizer for Google Developer Groups on Campus NUML, where I have hosted sessions on Flutter and on building AI agents with CrewAI.

<br/>

<h3><a href="#readme"><img src="assets/v2/s-live.svg" width="100%" alt="Live signal"/></a></h3>

<p align="center"><a href="https://github.com/codewithsalty"><img src="https://raw.githubusercontent.com/codewithsalty/codewithsalty/output/stats.svg" width="100%" alt="Live GitHub stats"/></a></p>

<p align="center"><a href="https://github.com/codewithsalty"><img src="https://raw.githubusercontent.com/codewithsalty/codewithsalty/output/snake.svg" width="100%" alt="A snake eating my GitHub contributions from the last 12 months"/></a></p>

<br/>

<h3><a href="#readme"><img src="assets/v2/s-connect.svg" width="100%" alt="Connect"/></a></h3>

<p align="center">
  <a href="mailto:codewithsalty@gmail.com"><img src="assets/v2/b-email.svg" width="23%" alt="Email"/></a>
  <a href="https://www.linkedin.com/in/s4lmankhan"><img src="assets/v2/b-linkedin.svg" width="23%" alt="LinkedIn"/></a>
  <a href="https://salman-khan.dev"><img src="assets/v2/b-portfolio.svg" width="23%" alt="Portfolio"/></a>
  <a href="https://x.com/codewithsalty"><img src="assets/v2/b-x.svg" width="23%" alt="X"/></a>
</p>

<p align="center"><a href="https://salman-khan.dev"><img src="assets/v2/footer.svg" width="100%" alt="Build. Ship. Evolve."/></a></p>
