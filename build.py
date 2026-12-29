"""Package local research assets for the static site."""
from pathlib import Path
import json, subprocess
from PIL import Image

site=Path(__file__).resolve().parent
root=site.parent
media=site/'media'
media.mkdir(exist_ok=True)
from shutil import copy2
for clip in (root/'assets/videos').glob('MixWorld_Slide_*_Synced.mp4'):
    copy2(clip,media/clip.name)
    number=clip.stem.split('_')[2]
    subprocess.run(['ffmpeg','-v','error','-y','-ss','3','-i',str(clip),'-frames:v','1',
                    '-vf','scale=600:-2',str(media/f'slide{number}.jpg')],check=True)
out=root/'outputs'

def pack(path,name,width=1600):
    with Image.open(path) as im:
        im.thumbnail((width,width))
        im.save(media/(name+'.webp'),quality=93)

pack(out/'method_capabilities_trial/method_capabilities_trial_ral.png','teaser',4296)
data={}
for case in ['A03','A19']:
    folder=next((root/'data/bestofn_judge_examples').glob(case+'_*'))
    for view in ['wrist','exo_right']:
        for state in ['before','after']:
            pack(folder/f'real_frames/{state}_{view}.jpg',f'{case}-{view}-{state}')
    for clip in (folder/'imagined_rollouts').glob('cand*.mp4'):
        i=int(clip.stem[4])
        if 'chosen' in clip.stem:
            data[case]=i
        subprocess.run(['ffmpeg','-loglevel','error','-y','-i',str(clip),'-frames:v','4',
                        '-start_number','0','-q:v','2',str(media/f'{case}-{i}-%d.jpg')],check=True)
import numpy as np
from itertools import product
geometry=json.loads((out/'callout_frustum_geometry.json').read_text())
points=np.array([v for group in geometry.values() for marker in group for v in marker['world_vertices']]
                +list(product([-1,.2],[-.4,.4],[-.085,-.005])))

def project(position):
    # Match the shared orthographic fit in blender/render_scene.py.
    result=[]
    for y,z in [(.38,4.2),(4.75,.001)]:
        basis=np.array([[1,0,0],[0,y/np.hypot(y,z),z/np.hypot(y,z)]])
        xy=points@basis.T
        center=(xy.max(0)+xy.min(0))/2
        aspect=900/1100
        height=max((np.ptp(xy,axis=0)+.05)/[aspect,1])*1.04
        uv=50+100*(basis@position-center)/[height*aspect,-height]
        assert ((uv>0)&(uv<100)).all()
        result.append(uv.tolist())
    return result

for ds,items in json.loads((out/'stages/04_simulation_dynamics/deformable_camera_manifest.json').read_text()).items():
    pack(out/f'{ds}_main.png',ds)
    for view in ['side','birdeye']:
        pack(out/f'auxiliary_native/{ds}/render_{view}.png',ds+view,1100)
    data[ds]=[]
    for i,item in enumerate(items):
        pack(root/item['frame_path'],ds+str(i),600)
        video=root.parent/'data_double_check'/ds/'videos/val'/str(item['episode'])/f"{item['camera']}.mp4"
        codec=subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0',
            '-show_entries','stream=codec_name,pix_fmt','-of','csv=p=0',str(video)],text=True).strip()
        opts=['-c:v','copy'] if codec=='h264,yuv420p' else ['-c:v','libx264','-pix_fmt','yuv420p','-crf','17']
        subprocess.run(['ffmpeg','-v','error','-y','-i',str(video),'-map','0:v:0',*opts,
                        '-movflags','+faststart',str(media/f'{ds}{i}.mp4')],check=True)
        x,y=item['anchor_xy']
        data[ds].append([100*x/1143,100*y/856,item['episode'],item['annotation'],project(item['marker_pose'][:3])])
for p in (root/'assets/simulation_dynamics').glob('*.png'):
    pack(p,p.stem,560)
for d in (root/'assets/teaesr_figure').iterdir():
    if d.is_dir():
        for key in ['gt','ctrlworld','our']:
            pack(next(p for p in d.glob(key+'*.png') if not p.stem.endswith('0')),d.name+key)
for name,p in [('policy','policy_evaluation/policy_evaluation.png'),
               ('search','best_of_n_results/four_tasks/iclr_wide/best_of_n_results.png'),
               ('arena','worldarena/worldarena.png'),('method','method_figure_wide/method_figure_wide_transparent_history_ral.png')]:
    pack(out/p,name,2200)
(site/'data.js').write_text('const dataset = '+json.dumps(data)+';\n')
