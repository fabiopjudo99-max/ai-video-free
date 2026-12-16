# Studio Architecture

## Final team (13 proposed -> 9; merges justified by token cost)
1. **Showrunner** (orchestrator + approver gate + bible keeper)
2. **Researcher** (trends/style; runs weekly, not per episode)
3. **Writer** (script + storyboard in one pass — same context, half the tokens)
4. **Art Director** (character sheets, style lock, keyframe prompts)
5. **Generator** (keyframes on ComfyUI/Kaggle, 2-3 candidates/shot)
6. **Animator** (Wan 2.2 I2V; HyperFrames fallback)
7. **Sound** (TTS, music/SFX, word-level subtitles)
8. **Editor** (HyperFrames/ffmpeg assembly, captions, exports)
9. **Critic+Compliance** (one review pass, two checklists; scores 1-10,
   REJECT <8 with named redo agent, max 2 rounds/stage, then escalate to Fabio)

Publisher/Analyst = Showrunner task after Fabio's explicit approval. Nothing
publishes without Fabio saying so.

## Orchestration
Plain Python supervisor (no framework yet): reads/writes the episode folder,
runs stages in order, parallel where independent (Sound || Animator after
keyframes approved; metadata || final render). State = files, so any stage
can rerun alone. LangGraph later only if branching outgrows this.

Checkpoints (Fabio approves): 1) script+storyboard 2) keyframes 3) final cut.
Every decision/cost/prompt -> review_log.md. Fail-safe: missing tool ->
propose fallback in review_log, continue with fallback, flag at checkpoint.

## Episode folder: project/<episode_id>/
brief.json, research.md, script.md, storyboard.json, characters/, assets/,
clips/, audio/, cut_v1.mp4..., review_log.md, approval.json
Template in project/_template/. storyboard.json shot fields: id, duration_s,
framing, camera, action, narration, on_screen_text, sfx, keyframe_prompt, seed.

## Series Bible: bible/
characters.md, style.md, voice.md, gags.md, lore.md — every agent reads
style.md + relevant character entry before working; only Showrunner edits.
