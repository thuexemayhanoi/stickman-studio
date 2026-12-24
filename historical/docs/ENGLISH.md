# English films, 12-15 minutes (Stickman Historical Cinema)

The owner approved on 2026-12-23: all 40 films in English, 12-15 minutes each, with MP4, SRT, JPG thumbnail and JSON SEO data. Nobody uploads anything to YouTube.

One film = one module, `historical/english/films/<era>_<nn>.py` (`WW2-10` -> `ww2_10.py`). The finished example is `ww1_01.py`: read it first, it shows every tool below. Toolkit: `historical/english/kit.py` (about 130 lines, read it all).

## Steps for one film

```bash
python3 -m historical.english.brief WW2-10        # story, facts, the assets made for this film with place marks, Vietnamese outline
grep -i "HC-BG" historical/english/CATALOG.txt     # every asset, one line each; names are Vietnamese. Never read the whole file
python3 -m historical.english.check WW2-10         # length (estimated), words, voices, assets, SEO
python3 -m historical.pipeline.rehearse EN-WW2-10 --scenes S1 S2 S3 --cols 6 --jobs 1 --out <scratchpad>/x.jpg   # one picture per shot: LOOK at every scene
```

Do not record voices, do not render, do not commit: the main session does that. Draw at most 8 scenes per rehearse call and use `--jobs 1`: the machine has 4 cores and is rendering finished films.

## Writing

- 24-28 scenes, **1,550-1,750 words** spoken in total. That gives 12.5-14 minutes. `check` must say PASS with 12.3-14.5 minutes.
- Not a translation. Keep the story, the turns, the humour and the twist of the outline, but write English that a native speaker would say aloud. Short sentences. Concrete things. Dry humour. No speeches, no moral at the end, no clichés ("little did he know", "a testament to").
- First 15 seconds: a hook that raises a question, then the title card. No "welcome to", no introduction of the channel or the narrator.
- The narrator (`KE`) sets time and place and says what a picture cannot. About 25-35 % of the words. People carry the story by talking to each other.
- Pay off the twist late (last quarter). Plant two or three clues before it.
- Never say the name of the narrator or of a voice. Characters may say each other's names. Replace names an English listener will mishear (Thìn sounds like "thin": we used Thien). No Vietnamese diacritics anywhere, spoken or on screen. Use `say=` when a foreign word must be respelled for the voice.
- Digits are fine in `text` (they are spoken as words). Four digits from 1000 to 2099 are read as years; write other numbers with a comma (1,797) or in words. Years BC: `text` "259 BC".
- Facts stay as in the brief. World War III films never name a real country, army or year. No gore, no weapon handling, no tactics, no slurs, no real flags or hate symbols.

## Directing with the kit

- `s = Sc('S1', 'Title', 'HC-BG-105', 'trung_tinh', 'yard')`. Spaces for the voice echo: room, hut, office, yard, outdoor, store, station, hall if it exists in `historical/audio/dsp.py` SPACES.
- Looks (light and colour), usable in any era: cq_dem_vay (night, cold), cq_kho_thoc (dim store), cq_ngay_gio (windy day), cq_som_mai (morning), med_lang_chieu (golden afternoon), trung_tinh (neutral), ww1_ben_cang (grey fog), ww1_binh_minh (pink dawn), ww1_lan_dem (warm lamp night), ww1_nha_may (dusty), ww1_van_phong (indoor day), ww2_pho_mua (rain), ww3_ga_dem, ww3_khan_cap, ww3_mat_dien, ww3_phong_day.
- `s.who(KEY, chr, x, face, base, voice)`: x is a mark of the place (`'gieng+120'`) or a number 0-1920. face 1 looks right, -1 left. Two people talking stand 230-330 px apart and face each other. Seated: put a seat under them (HC-PRP-006 is a crate) or use a mark that has one.
- `s.tell(text, 'WS', on=[...], cam=PUSH)` narrator; `s.talk(...)` conversation; `s.hush('CU', KEY, 2.5, emo='sad')` silence; `s.crowd(...)` groups; `s.prop(code, x, y)`; `s.place('Berlin, 1917')` caption; `s.card(...)` title; `s.cut('ink')` transition (about one scene in three; otherwise hard cuts).
- Camera: leave `cam=None` (locked) for most shots, it looks calm and renders 5 times faster. PUSH, PULL, SLIDE, CRANE_* for at most one shot in four. Never HC-CAM-006, 007 (slow).
- Give emotions (`emo`, `hear`) wherever the feeling changes. Give silence: `post=1.5` after a line that hurts.
- Use the assets made for the film (brief) so each film looks like itself: at least 6 different places, its own characters, its props, its music code. One or two scenes with a crowd.
- Sound in every scene: one or two `s.amb(code, gain)` beds (gain 0 to -8). Music in about half of the scenes with `s.music(code, -2 to -5)`, and silence where it hurts most. End music through `score=`.
- Last shot: hold 6 seconds, text THE END, then the line "Fictional characters, real history. AI-generated voices." (WW3: "Entirely fictional. AI-generated voices.").
- Voices: `historical/audio/english.py` VOICES. EN-01 is the narrator only. One voice per person, no two people in a film with the same voice. Prefer EN-02, 03, 05, 09, 17, 18, 19, 20, 21, 25 for leads: they are the clearest.

## Thumbnail and SEO (in the same module)

- `THUMB = dict(scene='S13', at=9., text='HE WROTE FOR|A DEAD MAN', side='left', zoom=1.0, dx=250, dy=0)`: a moment with one big face and a clear feeling, the face on the side without text. 3-5 words, two or three lines split by `|`. Render it with `python3 -c "from historical.english.make import preview; preview('WW2-10', '<scratchpad>/t.jpg')"` and look at it.
- `SEO`: title 45-70 characters, curiosity without lying, a searchable word in it or in alt_titles. Description 900-1,800 characters: the first two sentences sell the story and hold the main keyword, no spoiler of the twist. 12-18 keywords mixing broad (ww2 story, animated short film, history animation) and exact ones. 3-5 hashtags. A pinned comment that asks a question worth answering. Chapters, sources, AI and fiction notices are added by `make`.
- `chapters=`: 7-10 marks, names without spoilers.

## What to check in the pictures

Nobody hidden behind furniture or cut by the frame edge, nobody floating or sunk in the floor, people look at each other, props the right size and in the hand, no two people overlapping, text not on a face, no Vietnamese writing visible, the place fits the story. Fix, then look again.

## Handing over a film

When `check` says PASS and every scene has been looked at after its last change: `mkdir -p out/english/ready && touch out/english/ready/WW2-10`. The render queue (`python3 -m historical.english.queue`) picks it up. After that, do not edit the module any more; report a problem instead.
