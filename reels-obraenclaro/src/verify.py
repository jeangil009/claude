import json,subprocess,glob,os,re
specs={r['id']:r for r in json.load(open('specs.json'))['reels']}
bad=0
for f in sorted(glob.glob('out/*.mp4')):
    i=os.path.basename(f)[:-4]
    j=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=codec_type,width,height,r_frame_rate,channels,duration','-of','json',f]))
    v=[s for s in j['streams'] if s['codec_type']=='video'][0]; a=[s for s in j['streams'] if s['codec_type']=='audio']
    vd=subprocess.run(['ffmpeg','-i',f,'-vn','-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr
    mx=re.search(r'max_volume: (-?[\d.]+) dB',vd)
    ok=(v['width']==1080 and v['height']==1920 and v['r_frame_rate']=='24/1' and abs(float(v['duration'])-specs[i]['dur'])<0.1
        and a and a[0]['channels']==2 and mx and -2.0<=float(mx.group(1))<=-0.3)
    if not ok: bad+=1; print('BAD',i,v['width'],v['height'],v['duration'],a and a[0]['channels'],mx and mx.group(1))
print('verificados',len(glob.glob('out/*.mp4')),'malos',bad)
