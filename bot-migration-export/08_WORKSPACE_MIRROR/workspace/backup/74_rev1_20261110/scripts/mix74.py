# voice + CC0 synth music bed (ducked, ~-30 dBFS under voice) + CC0 SFX on beat changes/motion cues (~-24 dBFS peak)
import json,sys,numpy as np,soundfile as sf
from scipy.signal import resample_poly
D=sys.argv[1];A='/workspace/instagram/pipeline/assets/';SR=48000
P=json.load(open(D+'/work/props.json'));B=P['beats'];total=P['dur']+1.8
v,vsr=sf.read(D+'/work/vo.wav');v=resample_poly(v,SR,vsr) if vsr!=SR else v
N=int(total*SR)+SR//10;voice=np.zeros(N);voice[:len(v)]=v[:N]
# normalise voice to -16 dBFS RMS over speech
act=np.abs(voice)>0.01;voice*=10**(-16/20)/np.sqrt(np.mean(voice[act]**2))
ld=lambda f:sf.read(A+f)[0]
m=ld('music/synth_pulse_118bpm.wav');mus=np.tile(m,int(np.ceil(N/len(m))))[:N]
# envelope follower for ducking
h=480;env=np.array([np.sqrt(np.mean(voice[i:i+h]**2)) for i in range(0,N,h)]);env=np.convolve(env,np.ones(15)/15,'same')
duck=np.where(env>0.01,10**(-6/20),1.0);duck=np.convolve(duck,np.ones(25)/25,'same');duck=np.repeat(duck,h)[:N]
mus*=10**(-30/20)/np.sqrt(np.mean(mus**2))*duck
fi=int(1.5*SR);mus[-fi:]*=np.linspace(1,0,fi);mus[:int(.05*SR)]*=np.linspace(0,1,int(.05*SR))
sfx=np.zeros(N);ev=[]
def put(f,t,pk=-24):
    a=ld(f);a=a/np.max(np.abs(a))*10**(pk/20);i=int(t*SR);j=min(N,i+len(a));sfx[i:j]+=a[:j-i];ev.append((round(t,2),f.split('/')[-2]+'/'+f.split('/')[-1]))
c=lambda b,i:b['t']+b['w'][max(0,min(i,len(b['w'])-1))][0]
for k,b in enumerate(B):
    if k: put('sfx_v4/classic/cut.wav',b['t']-0.02,-25)
    L=b['layout']
    if L=='count5':[put('sfx_v4/digital/tick.wav',b['t']+0.05+i*0.19,-27) for i in range(5)]
    if L=='singleton_routes':[put('sfx_v4/classic/pop.wav',c(b,1)-0.1+i*0.22+0.6,-26) for i in range(3)]
    if L=='editor_same':put('sfx_v4/classic/typing.wav',b['t']+0.05,-30);put('sfx_v4/classic/good.wav',c(b,8)-0.1)
    if L=='factory_machine':put('sfx_v4/classic/pop.wav',c(b,7)-0.15);put('sfx_v4/classic/good.wav',c(b,9),-27)
    if L=='editor_checkout':[put('sfx_v4/digital/tick.wav',b['t']+0.35+i*0.6,-27) for i in range(3)]
    if L=='observer_fanout':put('sfx_v4/digital/reveal.wav',c(b,1)-0.05,-26);[put('sfx_v4/digital/tick.wav',c(b,5)+0.25+i*0.18,-26) for i in range(3)]
    if L=='phone_notify':put('sfx_v4/classic/tick.wav',b['t']+0.15,-26);put('sfx_v4/classic/pop.wav',c(b,3)-0.1);put('sfx_v4/classic/pop.wav',c(b,5)-0.1,-27);put('sfx_v4/classic/pop.wav',c(b,5)+0.25,-27)
    if L=='strategy_toggle':put('sfx_v4/digital/tick.wav',c(b,1)-0.1);put('sfx_v4/digital/tick.wav',c(b,4)-0.05)
    if L=='maps_route':[put('sfx_v4/digital/tick.wav',c(b,i)-0.1,-26) for i in (3,4,6)]
    if L=='adapter_plug':put('sfx_v4/classic/stamp.wav',c(b,5)-0.1+0.45,-27);put('sfx_v4/classic/good.wav',c(b,7)-0.05)
    if L=='xml_to_json':put('sfx_v4/digital/reveal.wav',c(b,5)-0.1,-27);put('sfx_v4/classic/good.wav',c(b,9)-0.1,-27)
    if L=='book_dots':put('sfx_v4/classic/good.wav',c(b,6)-0.1,-27)
    if L=='summary_stack':[put('sfx_v4/classic/pop.wav',c(b,i)-0.12,-26) for i in range(5)]
    if L=='poll_quiz':put('sfx_v4/classic/pop.wav',c(b,7)-0.1,-27);put('sfx_v4/classic/good.wav',c(b,9)-0.05)
put('sfx_v4/classic/reveal.wav',P['dur']+0.05,-26);put('sfx_v4/classic/tick.wav',P['dur']+0.95,-24)
mix=voice+mus+sfx;pk=np.max(np.abs(mix));mix=mix/pk*0.89 if pk>0.89 else mix
sf.write(D+'/work/mix.wav',np.stack([mix,mix],1).astype(np.float32),SR)
db=lambda x:round(20*np.log10(np.sqrt(np.mean(x**2))+1e-12),1)
rep={'voice_rms_dbfs_active':db(voice[act]),'music_rms_dbfs':db(mus),'music_rms_dbfs_under_voice':db(mus[act]),'sfx_peak_dbfs':round(20*np.log10(np.max(np.abs(sfx))),1),'sfx_events':ev,'note':'pre-loudnorm levels; final file normalised to -14 LUFS integrated (relative balance kept)'}
json.dump(rep,open(D+'/evidence/audio_mix.json','w'),indent=1);print({k:v for k,v in rep.items() if k!='sfx_events'},len(ev),'sfx events')
