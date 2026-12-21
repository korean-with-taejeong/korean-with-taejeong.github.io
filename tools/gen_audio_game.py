#!/usr/bin/env python3
"""Make Danbi clips for a game JSON that has a "clips" dict ({key: {ko, tts}}).
Usage:  ELEVEN_KEY=<key> python3 tools/gen_audio_game.py lessons/14-dates-game.json
Writes audio/<id>/<key>.mp3 (silence trimmed at both ends, mean loudness about -22 dB, mono 64k). Existing files are skipped.
The key is read from the environment only; never put it in the repository.
"""
import json, os, subprocess, sys, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = os.environ['ELEVEN_KEY']; VOICE = 'CYbONFCmQ856BE6N5Cqt'
g = json.load(open(sys.argv[1], encoding='utf-8'))
out = os.path.join(ROOT, 'audio', g['id']); os.makedirs(out, exist_ok=True)
raw = os.path.join('/tmp', 'raw-' + g['id']); os.makedirs(raw, exist_ok=True)
total = 0
for key, c in g['clips'].items():
    dest = f'{out}/{key}.mp3'
    if os.path.exists(dest): continue
    req = urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{VOICE}?output_format=mp3_44100_128',
        data=json.dumps({'text': c['tts'], 'model_id': 'eleven_v4'}).encode(), headers={'xi-api-key': K, 'Content-Type': 'application/json'})
    data = None
    for attempt in range(3):
        try: data = urllib.request.urlopen(req, timeout=60).read(); break
        except Exception as e: print('retry', key, e, flush=True)
    if data is None: print('FAILED', key, flush=True); continue
    open(f'{raw}/{key}.mp3', 'wb').write(data); total += len(c['tts'])
    af = 'silenceremove=start_periods=1:start_threshold=-48dB,areverse,silenceremove=start_periods=1:start_threshold=-48dB,areverse,adelay=40|40,apad=pad_dur=0.08'
    tmp = f'{raw}/{key}.trim.mp3'
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{raw}/{key}.mp3','-af',af,'-ac','1','-ar','44100','-c:a','libmp3lame','-b:a','64k',tmp], check=True)
    m = subprocess.run(['ffmpeg','-v','info','-i',tmp,'-af','volumedetect','-f','null','-'], capture_output=True, text=True).stderr
    mean = float(m.split('mean_volume:')[1].split('dB')[0]); gain = max(0, min(12, -22 - mean))
    subprocess.run(['ffmpeg','-v','error','-y','-i',tmp,'-af',f'volume={gain:.1f}dB,alimiter=limit=0.95','-ac','1','-ar','44100','-c:a','libmp3lame','-b:a','64k',dest], check=True)
    d = float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',dest]).decode())
    print(key, c['tts'], round(d, 2), flush=True)
print('chars sent', total, 'clips', len(g['clips']))
