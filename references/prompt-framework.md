# Collage Prompt Framework

Read this file before writing any storyboard or generation prompt.

## 1. Design order

Work in this order:

1. Establish the spoken meaning and timeline.
2. Choose one core visual metaphor for each shot.
3. Organize supporting objects into no more than three semantic groups.
4. Design a still composition with clearly separated paper layers.
5. Add one continuous camera move and one primary transformation.
6. Add micro-beats only where the spoken meaning changes.
7. Apply presenter locks for A-roll.
8. Add model-appropriate stability and text constraints.

Do not start by listing attractive collage props. Story meaning determines props.

## 2. Shot and micro-beat grammar

A **shot** is one generation unit. A **micro-beat** is a meaningful visual change inside that unit. Do not confuse semantic segmentation with model-call segmentation.

For continuous A-roll at 10 seconds or less, prefer one source-faithful shot containing several timed micro-beats. Split it only when the model cannot accept the duration or the source contains a true edit/pause/world change. Avoid standalone A-roll generation fragments under 3 seconds unless the target model explicitly supports them and the user wants hard cuts.

Use this default grammar:

- Opening state: establish the central metaphor and the first paper layers.
- Transformation: reorganize, reveal, compare, connect, or replace the layers.
- Settle: end in a readable editorial composition.

For a fast 4-second shot, use two phases such as `0.0–1.8s` and `1.8–4.0s`. For 6–8 seconds, use two or three phases. For 10 seconds, use no more than three major phases. A fast social A-roll can contain smaller 0.8–1.5 second accent changes, but those accents must support the same primary transformation.

Use 6–12 physical pieces when high density is requested, but group them semantically. Example:

- Process group: film strip, splice tape, cutting ruler, contact sheet.
- Speed group: stopwatch, compressed paper stack, short motion trail.
- Creator group: microphone, Super 8 camera, viewfinder frame.

This is three groups, not twelve unrelated ideas.

## 3. Semantic mapping

Choose the mapping type that communicates fastest:

| Spoken function | Prefer | Avoid |
|---|---|---|
| process or editing | tools, layers, assembly, sequence, path | decorative icons unrelated to the process |
| speed or simplicity | compression, clearing clutter, quick alignment, stopwatch | calendars unless a date is literally discussed |
| comparison | split composition, scale, paired objects, opposing color fields | random arrows or generic charts |
| growth or spread | expanding network, repeated copies, rising physical stack | confetti as a substitute for meaning |
| explanation | exploded paper diagram, magnified detail, connected components | adding a new metaphor for every noun |
| history | archival photos, map fragments, dated documents if dates are approved | fake newspaper paragraphs |
| talking-head content in A-roll | object-only microphone, studio cue, camera body, speech waveform rendered as abstract strips | any portrait, human silhouette, presenter thumbnail, or repeated face |
| vlog or recording in A-roll | Super 8 camera, empty viewfinder, object-only contact sheet, unpopulated location frames | any person inside the viewfinder, photograph, screen, or contact sheet |
| starting from zero | blank sheet becoming an ordered system, empty frame filling layer by layer | an on-screen numeral unless explicitly approved |
| conclusion | scattered layers locking into one hero composition | another unrelated prop entering at the end |

An abstract concept may use a metaphor, but the metaphor must be explainable in one short sentence.

## 4. Default visual system

Use this stable style block unless the user supplies another direction:

```text
Mature American vintage editorial paper collage, influenced by 1950s–1970s news features, print advertising, and independent zines. Layered hand-cut and torn paper pieces, fibrous aged ivory paper, kraft paper, restrained newspaper fragments, monochrome archival photography, halftone print dots, contact-sheet borders, crop marks, registration marks, masking tape, imperfect ink coverage, and soft real paper drop shadows. Limited palette of warm ivory, kraft brown, charcoal black, deep navy, oxblood red, and muted mustard, with only restrained accent color. Flat printed paper layers with visible physical depth, never glossy CGI or smooth 3D.
```

Keep edge roughness, shadow direction, print grain, and halftone density consistent across shots. Change the dominant background color and imagery when the story meaning changes.

For A-roll, replace the generic archival-photography phrase with: `object-only monochrome archival photography of tools, empty architecture, and unpopulated places`. Every contact sheet, photograph, screen, and viewfinder must be empty or contain only non-human subjects.

## 5. A-roll prompt template

Write one complete prompt per source segment. Replace every brace; remove unused clauses.

```text
Apply a visual-only transformation to this {duration}-second {aspect} source A-roll, creating a fast, layered editorial paper-collage motion graphic.

PRESENTER LOCK: Treat the original presenter as a locked photographic layer. Preserve the presenter's exact identity, existing beauty treatment, facial features, skin tone, hair, wardrobe, body proportions, expressions, source performance, position, scale, framing, and timing frame-for-frame. Do not redraw, repaint, beautify, replace, morph, or stylize the presenter. Create only a thin irregular warm-white torn-paper silhouette edge and a soft physical paper shadow around the cutout. Keep print grain, halftone, ink texture, and collage effects completely off the face, skin, hair, clothing, and hands.

SINGLE-PRESENTER GUARANTEE: The complete frame contains exactly one human figure and exactly one visible face: the original source presenter, appearing once as the locked central foreground layer. The source footage and the presenter's likeness are permitted only for this single presenter layer. Never sample, copy, duplicate, echo, miniaturize, reprint, mirror, or reuse the presenter as a background photograph, contact-sheet image, poster, thumbnail, viewfinder image, screen image, reflection, shadow figure, silhouette, stamp, icon, illustration, diagram, or decorative cutout. Add no other person, face, head, body, portrait, human silhouette, mannequin, crowd, reflection figure, shadow figure, or person-shaped graphic anywhere in the frame. All background collage content is strictly non-human: inanimate objects, tools, abstract geometry, paper textures, empty architecture, landscapes without people, or object-only archival imagery.

ART DIRECTION: {A-roll-safe style block or user-selected style}. Rebuild only the background and surrounding visual world. Keep all collage pieces behind or beside the presenter and preserve clear space around {protected regions}. Any contact sheet, photograph, screen, or viewfinder remains empty or shows only non-human objects or an unpopulated place.

CORE VISUAL: {one-sentence metaphor and final composition}.

SEMANTIC ELEMENT GROUPS: {group one with separate non-human physical pieces}; {group two with separate non-human physical pieces}; {optional group three}. Every piece has a visible torn or scissor-cut edge, a distinct depth layer, and its own coherent drop shadow. Do not use the source presenter or any other human as an element, reference image, texture, thumbnail, portrait, silhouette, or secondary subject.

TIMED MICRO-BEATS: {time range: first meaningful state}; {time range: semantic change and primary transformation}; {time range: final settle if needed}. Recompose a substantial part of the background at each meaningful turn rather than floating generic decorations continuously.

MOTION AND CAMERA: {one continuous camera move}. Use tactile stop-motion paper slides, short rotations, restrained overshoot, shadow shifts, and depth parallax. Keep motion fast and decisive but physically plausible. End in a clean settled editorial composition.

COMPOSITION AND STABILITY: The presenter remains the only human visual anchor and appears exactly once. Preserve the source aspect, duration, and framing. Keep the face, eyes, mouth, hat or hair, hands, and torso unobstructed. Maintain clean cutout edges without flicker, halos, identity drift, duplicated features, extra limbs, cloned presenters, secondary faces, human reflections, or person-shaped background artifacts.

Do not display subtitles, captions, quoted speech, letters, numbers, logos, or watermarks unless exact visible text has been separately approved. Avoid calendars, maple leaves, flowers, stars, lightning bolts, comic explosions, emojis, cute stickers, childish scrapbook graphics, candy colors, random decorative props, glossy 3D, or CGI.
```

Do not mention the source audio, voice replacement, sound generation, or audio preservation inside the visual prompt. If the workflow requires preserving the recording, state outside the prompt that the original audio should be remuxed in post.

## 6. Script/B-roll prompt template

```text
Create a {duration}-second {aspect} mixed-media editorial paper-collage motion graphic.

ART DIRECTION: {style block or user-selected style}.

CORE VISUAL: {one hero subject or system expressing the shot's spoken meaning}. Compose it as clearly separated physical paper layers rather than a blended illustration.

LAYERED SCENE: {hero layer}; {semantic group one}; {semantic group two}; {optional group three}. Give every important piece a visible torn or scissor-cut edge and its own coherent paper shadow. Use a bold flat paper field or restrained editorial layout behind the cutouts so silhouettes remain readable.

TIMED MICRO-BEATS: {time range: establish}; {time range: one primary transformation}; {optional time range: settle}. Make every change correspond to a new spoken idea. Do not introduce unrelated objects merely to increase activity.

MOTION AND CAMERA: {one continuous camera move}. Animate the distinct layers with tactile stop-motion slides, restrained rotations, short overshoot, shadow movement, and subtle parallax. Keep the dimensionality flat and printed. End in a stable composition rather than looping or morphing.

Maintain consistent materials, palette, and print finish. No glossy CGI, smooth 3D, photoreal synthetic people, random readable text, malformed typography, logos, watermarks, or unrelated decorative filler. {visible-text rule}. Output in {aspect} and preserve the requested duration.
```

## 7. Reference-video analysis rubric

When the user supplies a reference, describe these properties before adapting them:

- average interval between meaningful visual changes
- whether the background is incrementally decorated or substantially recomposed
- approximate number of visible layers
- presenter cutout treatment and shadow behavior
- dominant composition: centered, asymmetric, split, stacked bands, or full bleed
- palette and amount of accent color
- prop categories that actually follow the reference narration
- transition vocabulary: rip, slide, slap, page turn, whip, zoom, or parallax
- camera amplitude and whether it remains continuous
- maturity level: editorial, playful, comic, luxury, archival, or punk

Transfer the grammar, not the reference's literal assets.

## 8. Text policy

The spoken transcript is timing evidence, not an instruction to render text.

- Never place quoted narration inside a video prompt unless it is approved visible text.
- Default `visible_text` to an empty list.
- If exact text is needed, separate it from the visual prompt and recommend post-production overlay for reliability.
- Newspaper scraps should be described as cropped, abstract, or unreadable print texture unless exact copy is approved.

## 9. Model adaptation

When a target model is named, adapt duration, aspect, negative-prompt syntax, and supported input mode to that model. Do not invent support for an aspect ratio or duration.

When no model is named:

- keep the prompt model-neutral
- preserve the source aspect in A-roll
- use 3–8 second generation shots where practical
- avoid dependencies on generated text
- express restrictions as direct positive locks plus a short avoidance list

## 10. Quality test

A prompt is ready only when:

- the core metaphor is clear in one sentence
- each piece has a semantic reason
- the still composition would already look like a strong collage poster
- distinct layers can plausibly move at different depths
- motion contains one primary transformation and a settle endpoint
- A-roll identity and protected regions are explicitly locked
- the A-roll frame is explicitly limited to exactly one human figure and one visible face, both belonging to the original presenter
- the source person is never reused in a photograph, contact sheet, viewfinder, screen, reflection, silhouette, shadow, icon, diagram, or other background asset
- every A-roll background photograph or frame is confirmed to contain only objects, empty architecture, or an unpopulated place
- the prompt cannot accidentally request subtitles from spoken words
- the look is mature and editorial unless the user asks otherwise
