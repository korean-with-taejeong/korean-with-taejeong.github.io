#!/usr/bin/env python3
"""Build a game page (position words, dates and time, ...). The JSON names its template ("template", default where-game).

Usage:  python3 tools/build_game.py lessons/11-where-game.json
Reads   template/where-game-template.html, the game JSON and audio/<id>/*.mp3 (w-<pos>, n-<thing>, sNN).
Writes  lessons/<id>.html (one self-contained page, audio inside) and rebuilds index.html.
"""
import base64, glob, html, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as lesson_build

ROOT = lesson_build.ROOT

def build_game(path):
    g = json.load(open(path, encoding='utf-8'))
    tpl = open(os.path.join(ROOT, 'template', g.get('template', 'where-game-template.html')), encoding='utf-8').read()
    audio = {}
    for p in sorted(glob.glob(os.path.join(ROOT, 'audio', g['id'], '*.mp3'))):
        audio[os.path.splitext(os.path.basename(p))[0]] = 'data:audio/mpeg;base64,' + base64.b64encode(open(p, 'rb').read()).decode()
    data = json.dumps(g, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    aud = json.dumps(audio, separators=(',', ':'))
    out = (tpl.replace('/*__DATA__*/\n', '')
              .replace('/*__TITLE__*/', html.escape(g['num']['ko'] + ' · ' + g['title']['ko']))
              .replace('/*__GAME__*/{}', data)
              .replace('/*__AUDIO__*/{}', aud))
    for ph in ('/*__TITLE__*/', '/*__GAME__*/', '/*__AUDIO__*/', '/*__DATA__*/'):
        assert ph not in out, ph
    dest = os.path.join(ROOT, 'lessons', g['id'] + '.html')
    open(dest, 'w', encoding='utf-8').write(out)
    print('wrote', os.path.relpath(dest, ROOT), len(out) // 1024, 'KB,', len(audio), 'clips')

if __name__ == '__main__':
    for p in sys.argv[1:]:
        build_game(p)
    lesson_build.build_index()
