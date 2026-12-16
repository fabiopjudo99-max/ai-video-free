# Tool Map — audited 2026-12-16

Honest note: this repo (`fabiopjudo99-max/ai-video-free`, master) contains only
README + Colab/Kaggle notebooks + Wan/Hunyuan scripts. No OpenMontage and no
`goblin-video/` were found in the clone or workspace — if they live elsewhere,
point me to them and I will fold them in. README links still point at
`hukkebuk7-spec/ai-video-free` / branch `main`; fix before sharing links.

## Repos available
| Repo | Class | Status | Use |
|---|---|---|---|
| ai-video-free (this) | image-to-video, 3D | cloned | Wan 2.2 TI2V-5B notebooks (Colab quick / Kaggle long, 480p, 49f), ComfyUI-on-Kaggle, Hunyuan3D-2GP. Free T4 GPUs; ~30 Kaggle GPU-h/week |
| hyperframes (fork, workspace) | editing/rendering, animation | cloned, used before | HTML/GSAP -> MP4 1080x1920, captions, camera moves, compositing. Main editor |
| Open-Generative-AI (fork, workspace) | image/video front-end | cloned | NOT free: front-end for paid MuAPI models (Kling/Veo/Seedance). Parked unless Fabio approves spend |
| superpowers (obra, workspace) | orchestration skills | installed | planning/review discipline for agents; keep on-demand (token cost) |
| rtk (workspace/tools) | token saver | installed v1.3.0 | prefix all dev commands |
| Vibe-Trading, claude-ads, FinceptTerminal (account forks) | unrelated | not cloned | ignore for studio |

## Installed here (no GPU, ~7GB RAM)
ffmpeg 8.1, Python 3.12 + PIL, Node 24. NOT installed: moviepy, whisper,
edge-tts, piper, langgraph, crewai (all pip-installable, CPU-ok).

## Per-agent tools
| Agent | Tool | Cost |
|---|---|---|
| Researcher | web/social search, this repo's notes | free |
| Showrunner | Muse + Experiential Labs gateway (324 models) for bulk LLM calls | free tier |
| Scriptwriter | LLM via gateway; script.md | free |
| Storyboard | LLM -> storyboard.json (schema in ARCHITECTURE) | free |
| Character/Art | bible/ style lock + reference stills | free |
| Image Gen | ComfyUI on Kaggle (Flux/SD open weights) via kaggle/comfyui_kaggle.ipynb; Muse image tool for hero keyframes only | free / capped |
| Animator | Wan 2.2 I2V on Kaggle/Colab (this repo); HyperFrames parallax/camera moves as fallback | free GPU quota |
| Sound | edge-tts or Piper (pip, CPU) narration; music/SFX: gap (see below) | free |
| Editor | HyperFrames + ffmpeg, burned captions, safe margins | free |
| Critic/QA | LLM scoring + frame grabs via ffmpeg | free |
| Compliance | checklist in ARCHITECTURE; AI-disclosure labels | free |
| Publisher | Instagram connector (connected); YouTube: manual upload from phone (no connector) | free |

## Gaps
1. Music/SFX: no free generator wired. Options: royalty-free libraries, or
   MusicGen/AudioGen on Kaggle. Decide at episode 1.
2. TTS quality: free Piper/edge-tts is serviceable, not character acting.
   Gossip Goblin uses human voices — biggest quality gap vs. reference.
3. Image consistency: no LoRA/IP-Adapter setup yet; ComfyUI notebook is the path.
4. Orchestration: LangGraph not installed; start with plain Python state
   machine + files (cheaper, debuggable), add LangGraph only if loops grow.
5. YouTube publishing/analytics: manual until a connector/API key exists.
