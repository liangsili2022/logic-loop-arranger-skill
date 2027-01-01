# Delivery Note Templates

Practical handoff shapes for [../scripts/create_delivery_notes.py](../scripts/create_delivery_notes.py). Each template is accompaniment-only. Logic Pro stays the listening and editing environment. These notes do not author chord tracks, plugin chains, or region edits from outside Logic.

Generate the note with the helper, then trim the fallback lines once the section map and stem list are real. Keep stems aligned from 0:00 at one sample rate and bit depth.

## Songwriting demo handoff

Use when a writer needs a believable bed and room to topline later.

```bash
python3 scripts/create_delivery_notes.py \
  --title "Night Drive Demo" \
  --tempo "92-98 BPM" \
  --key "D minor" \
  --sample-rate "48 kHz" \
  --bit-depth "24-bit" \
  --section "Intro: 0:00-0:08, keys and texture only" \
  --section "Verse: 0:08-0:32, soft drums, restrained bass" \
  --section "Hook: 0:32-0:48, wider drums, bass committed" \
  --section "Outro: 0:48-0:56, texture remains" \
  --stem "Night Drive Demo - Drums.wav" \
  --stem "Night Drive Demo - Bass.wav" \
  --stem "Night Drive Demo - Harmony.wav" \
  --stem "Night Drive Demo - Texture.wav" \
  --note "Leave the vocal range empty. No lead melody stem." \
  --out "Night Drive Demo - Logic Delivery Notes.md"
```

Session expectations: one stereo reference, four full-length stems, and a section map a writer can follow without reopening the original session.

## Producer collaboration package

Use when another producer will keep arranging. Include the source-loop context in an extra note. Do not assume they have the same private sample folder.

```bash
python3 scripts/create_delivery_notes.py \
  --title "Glass Room" \
  --tempo "100 BPM" \
  --key "F minor" \
  --section "Intro: 0:00-0:08, harmony loop only" \
  --section "Verse: 0:08-0:36, drum loop family enters" \
  --section "Pre: 0:36-0:44, texture motion" \
  --section "Hook: 0:44-1:00, same family, wider drum energy" \
  --stem "Glass Room - Drums.wav" \
  --stem "Glass Room - Bass.wav" \
  --stem "Glass Room - Harmony.wav" \
  --stem "Glass Room - Texture.wav" \
  --stem "Glass Room - FX.wav" \
  --note "Source loops are one family: drum role, electric-keys role, soft noise texture." \
  --note "Pitch treatment: harmony loop down 2 semitones. Tempo matched, not time-stretched by ear." \
  --out "Glass Room - Logic Delivery Notes.md"
```

Session expectations: stereo reference plus grouped stems, tempo, key, and enough loop-role notes to replace a part without guessing the palette.

## Sync-bed cue handoff

Use when the deliverable is an underscore with clean edit points. Keep the lead space empty and name the cut lengths in a note.

```bash
python3 scripts/create_delivery_notes.py \
  --title "North Window Cue" \
  --tempo "104 BPM" \
  --key "A minor" \
  --section "Bed in: 0:00-0:08, pulse only" \
  --section "Build: 0:08-0:30, percussion and bass enter" \
  --section "Hold: 0:30-0:45, stable energy for picture" \
  --section "Resolve: 0:45-1:00, thin to a button" \
  --stem "North Window Cue - Pulse.wav" \
  --stem "North Window Cue - Percussion.wav" \
  --stem "North Window Cue - Bass.wav" \
  --stem "North Window Cue - Texture.wav" \
  --note "Also deliver 0:15 and 0:30 picture cuts that end on the resolve." \
  --note "No lead hook. The cue must stay under dialogue or voiceover." \
  --out "North Window Cue - Logic Delivery Notes.md"
```

Session expectations: 60-second master, documented 15/30 cut points, and stems that still line up if an editor slips the picture.

## Stem-review package

Use when the recipient is checking alignment and naming, not rewriting the song. The note should make a bad export obvious.

```bash
python3 scripts/create_delivery_notes.py \
  --title "Lift Check" \
  --tempo "110 BPM" \
  --key "C major" \
  --section "Verse: 0:08-0:32" \
  --section "Hook: 0:32-0:48" \
  --stem "Lift Check - Stereo Reference.wav" \
  --stem "Lift Check - Drums.wav" \
  --stem "Lift Check - Bass.wav" \
  --stem "Lift Check - Harmony.wav" \
  --note "Every file starts at 0:00 and ends at 1:20, including silent intros." \
  --note "Sum the stems against the muted stereo reference before commenting on tone." \
  --out "Lift Check - Logic Delivery Notes.md"
```

Session expectations: same start, same length, same sample rate, and filenames that sort under the title. Review comments should name the stem, not a region color.

## What these templates do not do

- They do not claim a Logic Pro project file will be built automatically.
- They do not include lyric sheets, melody guides, or vocal-synth instructions.
- They do not replace the checklist in [stem-package-checklist.md](stem-package-checklist.md). Run that checklist before sending the folder.
