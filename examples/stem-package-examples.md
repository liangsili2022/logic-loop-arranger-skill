# Stem Package Examples

Concrete ways to apply [../references/stem-package-checklist.md](../references/stem-package-checklist.md). Loop names below are illustrative role labels for the handoff note. They are not a claim that a specific Apple Loop ships with Logic Pro, and they do not point at a private sample library.

Every package uses one sample rate, one bit depth, and full-length files that start together at 0:00.

## Topline writing package

Intent: give a songwriter a playable bed and leave the vocal range empty.

File names:

```text
Harbor Light - Stereo Reference.wav
Harbor Light - Drums.wav
Harbor Light - Bass.wav
Harbor Light - Harmony.wav
Harbor Light - Texture.wav
Harbor Light - Logic Delivery Notes.md
```

Section map:

```text
Intro: 0:00-0:08 - harmony and texture only
Verse: 0:08-0:32 - drums enter, bass restrained
Hook: 0:32-0:48 - wider drums, bass committed, no lead line
Outro: 0:48-0:56 - texture remains
```

Source loop references:

```text
Muted drum-pocket role - drums - verse and hook - tempo matched - essential groove
Warm keys role - harmony - full song - original pitch - replaceable if the color stays minor
Soft noise role - texture - intro and outro - filtered, no melody - replaceable
```

## Producer mix handoff

Intent: let another producer keep arranging from grouped stems and a known palette.

File names:

```text
Glass Room - Stereo Reference.wav
Glass Room - Drums.wav
Glass Room - Bass.wav
Glass Room - Harmony.wav
Glass Room - Texture.wav
Glass Room - FX.wav
Glass Room - Logic Delivery Notes.md
```

Section map:

```text
Intro: 0:00-0:08 - harmony loop alone
Verse: 0:08-0:36 - drum family enters
Pre: 0:36-0:44 - texture motion, bass still held back
Hook: 0:44-1:00 - same family, wider drum energy
Final hook: 1:16-1:32 - restore the hook plus one FX hit
```

Source loop references:

```text
Dry kit role - drums - verse through final hook - tempo matched - essential
Electric keys role - harmony - full song - down 2 semitones - essential color
Noise bed role - texture - pre and hooks - high cut - replaceable
One-shot hit role - FX - final hook downbeat only - original pitch - optional
```

## Sync cue package

Intent: deliver a 60-second underscore that also cuts to 15 and 30 seconds.

File names:

```text
North Window Cue - Stereo Reference.wav
North Window Cue - 15s.wav
North Window Cue - 30s.wav
North Window Cue - Pulse.wav
North Window Cue - Percussion.wav
North Window Cue - Bass.wav
North Window Cue - Texture.wav
North Window Cue - Logic Delivery Notes.md
```

Section map:

```text
Bed in: 0:00-0:08 - pulse only, legal cut start
Build: 0:08-0:30 - percussion and bass enter, 30-second version can end at 0:30
Hold: 0:30-0:45 - stable energy under picture
Resolve: 0:45-1:00 - thin to a button, 60-second end
```

Source loop references:

```text
Soft pulse role - pulse - full cue - tempo matched - essential
Light shaker role - percussion - build and hold - original tempo - replaceable
Warm bass role - bass - build through hold - follows the pulse key - essential
Air texture role - texture - full cue - no tonal hook - replaceable
```

The 15-second file keeps the pulse and ends on a short resolve. It is a picture cut, not a new arrangement.

## Revision round package

Intent: send a chorus-lift revision without making the recipient guess what changed.

File names:

```text
Lift Check - Stereo Reference.wav
Lift Check - Drums.wav
Lift Check - Bass.wav
Lift Check - Harmony.wav
Lift Check - Texture.wav
Lift Check - Revision Notes.md
Lift Check - Logic Delivery Notes.md
```

Section map:

```text
Verse: 0:08-0:32 - unchanged from the previous bounce
Hook: 0:32-0:48 - revision: wider drums, bass printed hotter, one new texture
Final hook: 1:04-1:20 - same hook lift, no third new loop
```

Source loop references:

```text
Original kit role - drums - verse - unchanged - essential
Open kit role - drums - hook only - revision, same family - essential
Bass role - bass - hook - level up, same notes - essential
New air role - texture - hook - added this round - removable if the lift is already clear
```

Revision notes should say what stayed, what changed, and which stem carries the change. Do not include a new lead melody.
