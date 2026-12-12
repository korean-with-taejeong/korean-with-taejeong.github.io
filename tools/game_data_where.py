#!/usr/bin/env python3
"""Writes lessons/11-where-game.json (vocabulary + scenes + sentences) for the position-words game.
Run:  python3 tools/game_data_where.py   then make audio, then  python3 tools/build_game.py lessons/11-where-game.json
"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def has_batchim(s):
    c = ord(s[-1]) - 0xAC00
    return 0 <= c < 11172 and c % 28 != 0

# position words: id, ko, roman, German meaning, 에-form pronunciation (only when it changes)
POS = [
 ('up',    '위',    'wi',        'oben · auf · über',          '위에',   '',          'wie'),
 ('down',  '아래',  'arae',      'unten · unter',              '아래에', '',          'araee'),
 ('under', '밑',    'mit',       'unter · direkt darunter',    '밑에',   '[미테]',    'mite'),
 ('front', '앞',    'ap',        'vor · vorne',                '앞에',   '[아페]',    'ape'),
 ('back',  '뒤',    'dwi',       'hinter · hinten',            '뒤에',   '',          'dwie'),
 ('side',  '옆',    'yeop',      'neben',                      '옆에',   '[여페]',    'yeope'),
 ('in',    '안',    'an',        'in · drin · innen',          '안에',   '[아네]',    'ane'),
 ('between','사이', 'sai',       'zwischen',                   '사이에', '',          'saie'),
 ('left',  '왼쪽',  'oenjjok',   'links',                      '왼쪽에', '[왼쪼게]',  'oenjjoge'),
 ('right', '오른쪽','oreunjjok', 'rechts',                     '오른쪽에','[오른쪼게]','oreunjjoge'),
]
OBJ = {  # key: ko, roman, roman+particle, German
 'book':('책','chaek','chaegi','das Buch'), 'cup':('컵','keop','keobi','die Tasse'), 'ball':('공','gong','gongi','der Ball'),
 'bag':('가방','gabang','gabangi','die Tasche'), 'apple':('사과','sagwa','sagwaga','der Apfel'), 'hat':('모자','moja','mojaga','die Mütze'),
 'cat':('고양이','goyangi','goyangiga','die Katze'), 'clock':('시계','sigye','sigyega','die Uhr'), 'glasses':('안경','angyeong','angyeongi','die Brille'),
 'key':('열쇠','yeolsoe','yeolsoega','der Schlüssel'), 'phone':('휴대폰','hyudaepon','hyudaeponi','das Handy'), 'umbrella':('우산','usan','usani','der Regenschirm'),
}
REF = {'box':('상자','sangja','die Kiste'), 'table':('책상','chaeksang','der Tisch'), 'chair':('의자','uija','der Stuhl')}

# (relation id, position word id, ref(s), object, side)  side: 'L'/'R' for beside/left/right; between: refs = (leftRef, rightRef)
SC = [
 ('up','up',('table',),'book',None), ('up','up',('chair',),'cat',None), ('up','up',('table',),'apple',None),
 ('down','down',('table',),'cat',None), ('down','down',('chair',),'ball',None), ('down','under',('table',),'bag',None),
 ('front','front',('box',),'cat',None), ('front','front',('box',),'ball',None), ('front','front',('box',),'hat',None),
 ('back','back',('box',),'umbrella',None), ('back','back',('box',),'bag',None), ('back','back',('box',),'clock',None),
 ('side','side',('box',),'ball','R'), ('side','side',('table',),'cat','L'), ('side','side',('chair',),'bag','R'),
 ('in','in',('box',),'cat',None), ('in','in',('box',),'ball',None), ('in','in',('box',),'apple',None),
 ('between','between',('box','chair'),'ball',None), ('between','between',('chair','box'),'cat',None), ('between','between',('box','chair'),'phone',None),
 ('left','left',('box',),'cat','L'), ('left','left',('table',),'ball','L'), ('left','left',('chair',),'hat','L'),
 ('right','right',('box',),'bag','R'), ('right','right',('table',),'umbrella','R'), ('right','right',('chair',),'clock','R'),
]
pos = {p[0]: p for p in POS}
scenes = []
for i, (rel, pw, refs, obj, side) in enumerate(SC, 1):
    p = pos[pw]; o = OBJ[obj]
    sub = o[0] + ('이' if has_batchim(o[0]) else '가')
    osub = o[2] if False else None
    if rel == 'between':
        a, b = REF[refs[0]][0], REF[refs[1]][0]
        ref_ko = a + ('과' if has_batchim(a) else '와') + ' ' + b
        ref_r = REF[refs[0]][1] + ('gwa' if has_batchim(a) else 'wa') + ' ' + REF[refs[1]][1]
    else:
        ref_ko = REF[refs[0]][0]; ref_r = REF[refs[0]][1]
    ko = f'{ref_ko} {p[1]}에 {sub} 있어요.'
    rom = f'{ref_r} {p[6]} {o[2]} isseoyo'
    scenes.append({'id': f's{i:02d}', 'rel': rel, 'pos': pw, 'refs': list(refs), 'obj': obj, 'side': side, 'ko': ko, 'r': rom,
                   'obj_ko': sub, 'ref_ko': ref_ko})
out = {
 'id': '11-where-game', 'kind': 'game',
 'num': {'en': 'Game', 'de': 'Spiel', 'ko': '게임'},
 'title': {'en': 'Where is it?', 'de': 'Wo ist es?', 'ko': '어디에 있어요?'},
 'level': 'A1–A2', 'xl': 'de', 'voice': 'Danbi', 'model': 'eleven_v4',
 'focus': {'de': 'Ortswörter 위 · 아래/밑 · 앞 · 뒤 · 옆 · 안 · 사이 · 왼쪽 · 오른쪽 + Dinge', 'ko': '위치 말 + 사물 어휘'},
 'pos': [{'id': p[0], 'ko': p[1], 'r': p[2], 'de': p[3], 'ko_e': p[4], 'pron': p[5], 'r_e': p[6]} for p in POS],
 'objs': {k: {'ko': v[0], 'r': v[1], 'rp': v[2], 'de': v[3], 'sub': v[0] + ('이' if has_batchim(v[0]) else '가')} for k, v in OBJ.items()},
 'refs': {k: {'ko': v[0], 'r': v[1], 'de': v[2]} for k, v in REF.items()},
 'scenes': scenes,
}
dest = os.path.join(ROOT, 'lessons', '11-where-game.json')
json.dump(out, open(dest, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', dest, len(scenes), 'scenes')
for s in scenes: print(s['id'], s['ko'])
