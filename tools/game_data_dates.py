#!/usr/bin/env python3
"""Writes lessons/14-dates-game.json: vocabulary, clips (text for the voice) for the dates/time game.
Run:  python3 tools/game_data_dates.py ; make audio: ELEVEN_KEY=... python3 tools/gen_audio_game.py lessons/14-dates-game.json ;
      build: python3 tools/build_game.py lessons/14-dates-game.json
Clip text for the voice is spelled out in Hangul (tts) so numbers are read exactly as intended.
"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DOWS = [  # Sunday first (like the calendar page)
 ('sun','일요일','iryoil','Sonntag','[이료일]','Sonne','일'), ('mon','월요일','woryoil','Montag','[워료일]','Mond','월'),
 ('tue','화요일','hwayoil','Dienstag','','Feuer','화'), ('wed','수요일','suyoil','Mittwoch','','Wasser','수'),
 ('thu','목요일','mogyoil','Donnerstag','[모교일]','Holz','목'), ('fri','금요일','geumyoil','Freitag','[그묘일]','Metall / Gold','금'),
 ('sat','토요일','toyoil','Samstag','','Erde','토'),
]
MONTHS = [('Januar','irwol','[이뤌]','일월'),('Februar','iwol','','이월'),('März','samwol','[사뭘]','삼월'),('April','sawol','','사월'),
 ('Mai','owol','','오월'),('Juni','yuwol','','유월'),('Juli','chirwol','[치뤌]','칠월'),('August','parwol','[파뤌]','팔월'),
 ('September','guwol','','구월'),('Oktober','siwol','','시월'),('November','sibirwol','[시비뤌]','십일월'),('Dezember','sibiwol','[시비월]','십이월')]
SINO = ['','일','이','삼','사','오','육','칠','팔','구']
SR = {'일':'il','이':'i','삼':'sam','사':'sa','오':'o','육':'yuk','칠':'chil','팔':'pal','구':'gu','십':'sip'}
def sino(n):
    if n < 10: return SINO[n]
    t, u = divmod(n, 10)
    return ('' if t == 1 else SINO[t]) + '십' + SINO[u]
HOURS = [('한','han',''),('두','du',''),('세','se',''),('네','ne',''),('다섯','daseot','[다섣씨]'),('여섯','yeoseot','[여섣씨]'),
 ('일곱','ilgop','[일곱씨]'),('여덟','yeodeol','[여덜씨]'),('아홉','ahop','[아홉씨]'),('열','yeol',''),('열한','yeolhan',''),('열두','yeoldu','')]

clips = {}
dows = []
for i, (id_, ko, r, de, pron, el, ini) in enumerate(DOWS):
    dows.append({'id': id_, 'ko': ko, 'r': r, 'de': de, 'pron': pron, 'el': el, 'ini': ini})
    clips[f'dw-{i}'] = {'ko': ko, 'tts': ko}
    clips[f'ds-{i}'] = {'ko': ko + '이에요.', 'tts': ko + '이에요.'}
months = []
for n, (de, r, pron, tts) in enumerate(MONTHS, 1):
    months.append({'n': n, 'ko': f'{n}월', 'r': r, 'de': de, 'pron': pron})
    clips[f'mw-{n}'] = {'ko': f'{n}월', 'tts': tts}
    clips[f'ms-{n}'] = {'ko': f'{n}월이에요.', 'tts': tts + '이에요.'}
days = []
for n in range(1, 32):
    h = sino(n) + '일'
    days.append({'n': n, 'ko': f'{n}일', 'r': '-'.join(SR[c] for c in h)})
    clips[f'dd-{n}'] = {'ko': f'{n}일', 'tts': h}
    clips[f'dn-{n}'] = {'ko': f'{n}일이에요.', 'tts': h + '이에요.'}
hours = []
for n, (w, r, pron) in enumerate(HOURS, 1):
    hours.append({'n': n, 'w': w, 'r': r, 'pron': pron})
    clips[f'h-{n}'] = {'ko': f'{n}시', 'tts': f'{w} 시'}
    clips[f't-am-{n}'] = {'ko': f'오전 {n}시예요.', 'tts': f'오전 {w} 시예요.'}
    clips[f't-pm-{n}'] = {'ko': f'오후 {n}시예요.', 'tts': f'오후 {w} 시예요.'}
vocab = [  # key, ko, de, example ko, example de, note
 ('date','날짜','das Datum','오늘 날짜가 며칠이에요?','Welches Datum ist heute?',''),
 ('when','언제','wann','생일이 언제예요?','Wann hast du Geburtstag?','생일이 [생이리] 연음'),
 ('month','월','der Monat (hinter der Zahl: 1월 = Januar)','1월이에요.','Es ist Januar.',''),
 ('day','일','der Tag (hinter der Zahl: 27일 = der 27.)','27일이에요.','Es ist der 27.',''),
 ('weekend','주말','das Wochenende','주말은 학교에 안 가요.','Am Wochenende gehe ich nicht zur Schule.','주말은 [주마른] 연음 · 학교에 [학꾜에] 경음화'),
 ('am','오전','vormittags (a.m., vor 12 Uhr mittags)','오전 11시예요.','Es ist 11 Uhr vormittags.',''),
 ('pm','오후','nachmittags / abends (p.m., nach 12 Uhr mittags)','오후 5시예요.','Es ist 5 Uhr nachmittags (17 Uhr).',''),
]
vocab_clips = {'date':'날짜','when':'언제','month':'월','day':'일','weekend':'주말','am':'오전','pm':'오후'}
ex_clips = {'date':'오늘 날짜가 며칠이에요?','when':'생일이 언제예요?','month':'일월이에요.','day':'이십칠일이에요.','weekend':'주말은 학교에 안 가요.','am':'오전 열한 시예요.','pm':'오후 다섯 시예요.'}
ex_ko_disp = {'date':'오늘 날짜가 며칠이에요?','when':'생일이 언제예요?','month':'1월이에요.','day':'27일이에요.','weekend':'주말은 학교에 안 가요.','am':'오전 11시예요.','pm':'오후 5시예요.'}
for k, v in vocab_clips.items():
    clips[f'v-{k}'] = {'ko': v, 'tts': v}
    clips[f'vx-{k}'] = {'ko': ex_ko_disp[k], 'tts': ex_clips[k]}
exprs = [  # key, question ko/de, answer ko/de, pron note
 ('date','며칠이에요?','Der Wievielte ist es? / Welches Datum ist es?','25일이에요.','Es ist der 25.','며칠이에요 [며치리에요] 연음'),
 ('dow','무슨 요일이에요?','Welcher Wochentag ist es?','토요일이에요.','Es ist Samstag.','요일이에요 [요이리에요] 연음'),
 ('month','몇 월이에요?','Welcher Monat ist es?','7월이에요.','Es ist Juli.',''),
 ('time','몇 시예요?','Wie spät ist es?','오전 11시예요.','Es ist 11 Uhr vormittags.',''),
]
clips['e-date'] = {'ko':'며칠이에요?','tts':'며칠이에요?'}; clips['e-date-a'] = {'ko':'25일이에요.','tts':'이십오일이에요.'}
clips['e-dow'] = {'ko':'무슨 요일이에요?','tts':'무슨 요일이에요?'}; clips['e-dow-a'] = {'ko':'토요일이에요.','tts':'토요일이에요.'}
clips['e-month'] = {'ko':'몇 월이에요?','tts':'몇 월이에요?'}; clips['e-month-a'] = {'ko':'7월이에요.','tts':'칠월이에요.'}
clips['e-time'] = {'ko':'몇 시예요?','tts':'몇 시예요?'}; clips['e-time-a'] = {'ko':'오전 11시예요.','tts':'오전 열한 시예요.'}
clips['e-today-date'] = {'ko':'오늘이 며칠이에요?','tts':'오늘이 며칠이에요?'}
clips['e-today-dow'] = {'ko':'오늘이 무슨 요일이에요?','tts':'오늘이 무슨 요일이에요?'}
clips['e-weekend2'] = {'ko':'주말은 토요일과 일요일이에요.','tts':'주말은 토요일과 일요일이에요.'}
clips['l-dow'] = {'ko':'월요일, 화요일, 수요일, 목요일, 금요일, 토요일, 일요일.','tts':'월요일, 화요일, 수요일, 목요일, 금요일, 토요일, 일요일.'}
clips['l-dow2'] = {'ko':'일요일, 월요일, 화요일, 수요일, 목요일, 금요일, 토요일.','tts':'일요일, 월요일, 화요일, 수요일, 목요일, 금요일, 토요일.'}
clips['l-m1'] = {'ko':'1월, 2월, 3월, 4월, 5월, 6월.','tts':'일월, 이월, 삼월, 사월, 오월, 유월.'}
clips['l-m2'] = {'ko':'7월, 8월, 9월, 10월, 11월, 12월.','tts':'칠월, 팔월, 구월, 시월, 십일월, 십이월.'}
out = {
 'id': '14-dates-game', 'kind': 'game', 'template': 'dates-game-template.html',
 'num': {'en': 'Game', 'de': 'Spiel', 'ko': '게임'},
 'title': {'en': 'When is it?', 'de': 'Wann ist es?', 'ko': '날짜와 시간'},
 'level': 'A1–A2', 'xl': 'de', 'voice': 'Danbi', 'model': 'eleven_v4',
 'dows': dows, 'months': months, 'days': days, 'hours': hours,
 'vocab': [{'k': k, 'ko': ko, 'de': de, 'ex': exk, 'exde': exd, 'note': note, 'r': ''} for k, ko, de, exk, exd, note in vocab],
 'exprs': [{'k': k, 'q': q, 'qde': qd, 'a': a, 'ade': ad, 'note': n} for k, q, qd, a, ad, n in exprs],
 'clips': clips,
}
dest = os.path.join(ROOT, 'lessons', '14-dates-game.json')
json.dump(out, open(dest, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', dest, len(clips), 'clips,', sum(len(c['tts']) for c in clips.values()), 'chars')
