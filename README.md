# Korean with Taejeong · 태정쌤 한국어

Pronunciation and expression practice apps for Korean learners.
Students open: https://korean-with-taejeong.github.io/

## Structure
- `index.html` — lesson list (generated)
- `lessons/<id>.json` — lesson content: words with timings, pronunciation [ ], tags, segments, parts, notes (explanation language / Korean). `"xl": "de"` = German explanations and German app text; without it, English.
- `lessons/<id>.html` — the app students open (generated, audio inside)
- `audio/<id>.mp3` — model audio from ElevenLabs (eleven_v4, with timestamps)
- `template/practice-template.html` — the app template
- `tools/build.py` — `python3 tools/build.py lessons/<id>.json` builds the lesson page and the index
- `vendor/lame.min.js` — MP3 encoder (LAME, LGPL, lame.sourceforge.net) for phones that can't record m4a
- `lessons/11-where-game.*` — position-words game ("Wo ist es?"): `.json` = vocabulary and 27 scenes with sentences, `.html` = the game (SVG pictures, audio inside)
- `template/where-game-template.html` — the game template (3 games: picture → word, drag the thing, build the sentence)
- `tools/game_data_where.py` — writes the game JSON · `tools/build_game.py lessons/11-where-game.json` — builds the game page and the index
- `audio/11-where-game/` — Danbi clips (`w-` position words, `n-` things, `sNN` sentences)
- `test/mic.html` — microphone test page

Recordings stay on the student's device; nothing is uploaded.
