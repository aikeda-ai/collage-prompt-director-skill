---
name: collage-prompt-director
description: Guide the user through choosing a talking-head/A-roll or topic/script workflow, reference-style inputs, and target shot duration, then analyze the supplied material, split it into semantic shots and micro-beats, and write model-ready prompts for fast layered paper-collage videos. Use when the user wants a Vox-like collage prompt pack, presenter-preserving collage A-roll, a storyboard derived from spoken content, or per-shot video-generation prompts without asking Codex to generate the final video.
---

# Collage Prompt Director

Create the storyboard and prompt pack. Do not call a video-generation model unless the user separately asks for generation.

Read `references/prompt-framework.md` completely before designing shots or prompts.

## First-use onboarding gate

Before inspecting source media, drafting narration, designing shots, or writing prompts, collect the following three decisions. Present all three questions and their options together in one compact onboarding message, then ask the user to answer all three in a single reply. Do not ask the questions sequentially. Do not begin production work until all three answers are known.

Label the choices clearly so the user can reply in a compact format such as `1A, 2B, 3C`, while also accepting natural-language answers. Do not repeat a question when the user has already answered it clearly in the current conversation; include only the unanswered choices in the onboarding message. Treat attached files as evidence, but ask when it is unclear whether a file is the source or only a style reference.

### Question 1: choose the source mode

Ask whether the user will:

- **1A:** upload a talking-head video containing a visible presenter speaking to camera; or
- **1B:** work without a presenter video and provide a topic, outline, script, transcript, or SRT.

If the user chooses a talking-head video but has not attached it, ask them to upload it after receiving the combined answers. If the user chooses the topic/script route, ask them to provide the topic or text after receiving the combined answers. Request only the missing material; do not repeat the onboarding questions.

### Question 2: collect style references

Ask whether the user has a reference video or reference images for pacing, composition, palette, texture, density, transitions, or camera language.

- **2A — Yes:** ask them to upload the files or provide accessible links after receiving the combined answers.
- **2B — No:** state that the default mature American vintage editorial collage direction will be used.

Do not treat the source A-roll as a style reference unless the user explicitly says it is one.

### Question 3: choose target generation-shot duration

Ask the user to choose one option:

- **3A — Smart semantic pacing (recommended):** usually 3–8 seconds per generation shot, with boundaries following meaning, pauses, edits, and model limits.
- **3B — About 4 seconds per shot:** fast social pacing.
- **3C — About 6 seconds per shot:** balanced pacing.
- **3D — About 8 seconds per shot:** slower editorial pacing.
- **3E — Custom:** the user supplies another duration or a target model's fixed duration options.

Clarify that this choice controls the preferred generation-shot length, not the frequency of micro-beats. Treat the selected duration as a target rather than a reason to cut through a sentence or meaningful action. In A-roll mode, preserve exact source timing: never stretch, shorten, or round source segments merely to hit the preference. The source timeline, true edits, semantic boundaries, and target-model limits take priority.

After all three answers and any required source or reference materials are collected, summarize the selected mode, reference plan, and shot-duration preference in one short confirmation, then begin the appropriate workflow without asking for redundant approval.

## Route the input

Choose exactly one mode:

- **A-roll mode:** the user supplies a video containing a visible presenter speaking to camera.
- **Script mode:** the user supplies only a topic, outline, narration, transcript, or SRT, with no presenter video.

If a reference video or reference images are also supplied, analyze them only for visible pacing, composition, palette, texture, element density, transitions, and camera language. Do not copy distinctive characters, logos, exact layouts, or unrelated props.

## A-roll mode

### 1. Inspect the source

Use `scripts/inspect_video.py` as the deterministic first pass:

```bash
python3 <skill-dir>/scripts/inspect_video.py <source-video> --work-dir <temporary-work-dir> --transcribe auto
```

The script uses `ffprobe` for metadata, `ffmpeg` for audio and representative frames, and local Whisper only when an already-cached model is available. It writes `analysis.json` plus extracted frames and audio.

Then:

1. Read `analysis.json`.
2. Inspect every extracted frame with the available image-viewing tool.
3. Check presenter position, face size, gestures, foreground occlusion, background complexity, and usable negative space.
4. Use the transcript and word/segment timestamps when available. If transcription is unavailable, use another local transcription tool or ask for the spoken script only when no safe fallback exists.
5. Preserve the source timeline, including meaningful pauses.

Treat automatic transcription as a timing draft, not ground truth. Reconcile uncertain names and terms against any script supplied by the user, and flag uncertainty instead of silently inventing corrections.

Do not treat metadata extraction as visual understanding. The agent must inspect the frames.

### 2. Build the A-roll storyboard

Distinguish a **semantic beat** from a **generation shot**. A semantic turn normally becomes a micro-beat inside a continuous generation shot; it does not automatically justify cutting the source into another model call.

- If the entire A-roll is 10 seconds or shorter and the target model supports its duration, keep it as one generation shot and place all semantic turns inside it as timed micro-beats.
- Split into multiple generation shots only for a real edit, a strong pause, a major visual-world change, or the target model's duration limit.
- When no model is specified, prefer 3–8 seconds per generation shot, never exceed 10 seconds, and merge a fragment shorter than 3 seconds with a compatible neighbor.
- Do not round or stretch an A-roll source segment; preserve its exact source duration.

Inside each shot, create **micro-beats**:

- Fast social pacing: one meaningful change about every 0.8–1.5 seconds.
- Normal editorial pacing: one meaningful change about every 1.5–3 seconds.
- Do not add a change merely to fill time.

For every shot define:

- source start and end
- spoken meaning, paraphrased rather than quoted in the generation prompt
- presenter position and protected regions
- one core visual metaphor
- 6–12 physical collage pieces organized into no more than three semantic groups
- micro-beat timing
- one continuous camera move
- one primary transformation with a clear settle state

### 3. Write A-roll prompts

Use the A-roll template in `references/prompt-framework.md`.

Always require:

- the presenter remains photographic and frame-faithful
- the source presenter appears exactly once in the entire frame and is the only human figure and only visible face
- identity, existing beauty treatment, face, skin, hair, wardrobe, proportions, expressions, performance, position, framing, and timing remain unchanged
- only the silhouette edge, background, and surrounding props become collage
- paper texture and halftone never touch face, skin, hair, clothing, or hands
- collage pieces remain behind or beside the presenter and never obscure protected regions
- the original aspect and shot duration remain unchanged

### 4. Enforce the single-presenter firewall

Treat the uploaded person and source footage as a protected foreground anchor, never as a reusable creative asset.

- Use the source person's likeness exactly once: as the original centered presenter.
- Never sample, copy, duplicate, echo, miniaturize, reprint, mirror, or reuse the presenter in a background photograph, contact sheet, poster, thumbnail, viewfinder, screen, reflection, shadow, silhouette, stamp, icon, illustration, diagram, or decorative cutout.
- Add no second person of any kind. Prohibit every other face, head, body, portrait, human silhouette, mannequin, crowd, reflection figure, shadow figure, or person-shaped graphic, even when it does not resemble the presenter.
- Restrict every background asset to non-human content: inanimate objects, tools, abstract geometry, paper textures, empty architecture, landscapes without people, or object-only archival imagery.
- For A-roll, describe contact sheets, photographs, screens, and viewfinders as empty or as containing only approved non-human objects or unpopulated places. Remove them when this cannot be guaranteed.
- When the narration refers to talking-head content, represent it with object-only studio equipment such as a microphone, camera, cue card, or abstract waveform. Never use another portrait or presenter image.

Include the exact single-presenter guarantee from `references/prompt-framework.md` in every A-roll prompt. Do not weaken it to phrases such as "avoid synthetic people" or "do not duplicate features"; those do not forbid reusing the real presenter as background media.

Do not place the transcript or quoted spoken sentences inside the final video prompt. Use timestamps and semantic descriptions. Do not add instructions about modifying, generating, replacing, or preserving audio; this skill writes visual prompts only.

## Script mode

### 1. Prepare narration

- For a complete script, preserve its facts, wording, and tone unless the user asks for rewriting.
- For SRT, preserve all timestamps and known blank intervals.
- For a topic or outline, draft a concise narration before storyboarding. Verify current or factual claims when accuracy depends on recent information; never invent statistics.
- Estimate untimed narration at roughly 220–240 Chinese characters per minute or 130–150 English words per minute, including pauses.

Choose a narrative arc that fits the material instead of forcing a fixed template:

- hook → misconception → reveal → payoff
- problem → escalation → solution
- how it works
- comparison
- timeline
- transformation

### 2. Build the script storyboard

Split by semantic function. Prefer 3–8 second shots unless the target model dictates fixed durations. For models restricted to 4/6/8/10 seconds, round each shot upward to the smallest supported duration that covers the narration, never downward.

For every shot define the same semantic and motion fields used in A-roll, but design the entire frame rather than protecting a presenter.

Use one hero subject or system, up to three supporting semantic groups, one principal transformation, and one continuous camera move. Vary adjacent camera moves when it improves rhythm.

### 3. Write script-mode prompts

Use the B-roll template in `references/prompt-framework.md`. Describe every important object as a separate cut-paper layer with a visible edge and its own shadow so the generation model can create parallax.

## Semantic relevance gate

Before accepting any element, finish this sentence internally:

> This element represents ___ in the current spoken idea.

Remove the element if the blank cannot be filled clearly. Prefer literal objects, causal diagrams, process tools, archival imagery, or restrained metaphors that a viewer can understand without explanation.

Do not reuse calendar pages, maple leaves, flowers, stars, lightning bolts, comic explosions, emojis, or cute stickers as generic energy fillers. Add them only when the narration literally requires them and the user permits the tone.

## Default art direction

Unless the user specifies another style, use mature American vintage editorial collage:

- 1950s–1970s editorial, advertising, newsprint, or zine influence
- aged ivory, kraft, charcoal, deep navy, oxblood red, and muted mustard
- restrained accent colors rather than candy colors
- torn/scissor-cut edges, tape, halftone, print grain, registration marks, contact sheets, archival photographs, and real paper shadows
- flat printed paper layers, not glossy 3D or CGI

Maintain one consistent material language across all shots while allowing the dominant background color and imagery to change with meaning.

In A-roll mode, contact sheets and archival photographs must contain only non-human objects, empty architecture, or landscapes without people. Never use a human image as background texture.

## Visible text

Default to no generated on-screen text. Do not assume quoted narration is a title.

Only include visible text when the user explicitly requests it. List exact approved strings separately and keep them short. For models that distort text, recommend adding critical text in post rather than asking the video model to render it.

## Output

Lead with a concise Chinese analysis:

- selected mode
- source duration and aspect when known
- shot boundaries and pacing rationale
- reference traits adopted, if any

Then output a storyboard table. For a short continuous A-roll, list its semantic changes as micro-beats within one Shot instead of presenting every phrase as a separate generation clip:

| Shot | Time / duration | Spoken meaning | Core visual | Semantic element groups | Micro-beats | Camera |
|---|---|---|---|---|---|---|

Then output one complete English video-generation prompt per shot in separate code blocks. Make each prompt independently usable.

When the user requests machine-readable output, also return JSON containing:

```json
{
  "mode": "aroll_or_script",
  "aspect_ratio": "16:9",
  "shots": [
    {
      "shot_id": "01",
      "source_start": 0.0,
      "source_end": 4.0,
      "duration_seconds": 4.0,
      "spoken_meaning": "paraphrased meaning",
      "core_visual": "one visual metaphor",
      "element_groups": ["group one", "group two"],
      "micro_beats": ["0.0–1.2s: ..."],
      "camera": "one continuous move",
      "visible_text": [],
      "visual_prompt": "complete English prompt"
    }
  ]
}
```

## Final checks

Verify before delivery:

1. Every shot boundary follows meaning or a real pause.
2. Every element has an explicit semantic reason.
3. Element density is high but organized into at most three semantic groups.
4. Each shot has one primary transformation and a settle state.
5. Adjacent shots do not feel mechanically repeated.
6. A-roll prompts preserve the presenter and do not mention audio operations.
7. Spoken sentences are not accidentally requested as on-screen text.
8. Aspect, source timing, and model limits are respected.
9. The final prompts are immediately copyable and contain no internal commentary.
10. Every A-roll prompt states that the complete frame contains exactly one human figure and one visible face: the original presenter.
11. No A-roll background group contains a person, portrait, human silhouette, mannequin, crowd, reflection figure, shadow figure, or reused image of the presenter.
