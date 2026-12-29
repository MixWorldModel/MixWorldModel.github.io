const $=id=>document.getElementById(id)
const src=name=>'media/'+name+'.webp'
const reduced=matchMedia('(prefers-reduced-motion: reduce)').matches
function tabs(id,labels,change){
  const buttons=labels.map((label,i)=>{
    const btn=document.createElement('button')
    btn.textContent=label
    btn.onclick=()=>{
      buttons.forEach(b=>{b.classList.toggle('active',b===btn);b.setAttribute('aria-pressed',b===btn)})
      change(i)
    }
    $(id).append(btn)
    return btn
  })
  buttons[0].click()
}
for(const [episode,title] of [['A19','Approach'],['A03','Grasp']]){
  const card=$('rollout').content.firstElementChild.cloneNode(true)
  $('demo').append(card)
  card.querySelector('h4').textContent=title
  const find=name=>card.querySelector('.'+name)
  let frameIndex=0
  const tiles=Array.from({length:4},(_,i)=>{
    const b=document.createElement('div')
    b.innerHTML='<img alt="Exo-right"><img alt="Wrist"><em></em>'
    b.lastChild.textContent=i
    if(i===dataset[episode]){
      b.className='chosen'
      b.lastChild.textContent=i+' · Selected'
      b.lastChild.setAttribute('aria-label','Selected candidate '+i)
    }
    find('candidates').append(b)
    return b
  })
  function frame(){
    tiles.forEach((b,i)=>{
      for(const im of b.querySelectorAll('img'))
        im.src='media/'+episode+'-'+i+'-'+frameIndex+'.jpg'
    })
  }
  function reset(){
    for(const state of ['before','after']){
      find(state).replaceChildren(...['exo_right','wrist'].map(view=>{
        const im=new Image()
        im.src=src(episode+'-'+view+'-'+state)
        im.alt=view+' '+state+' execution'
        return im
      }))
    }
    frame()
  }
  reset()
  setInterval(()=>{
    if(!reduced&&!document.hidden&&card.getBoundingClientRect().bottom>0&&card.getBoundingClientRect().top<innerHeight){
      frameIndex=(frameIndex+1)%4
      frame()
    }
  },650)
}
function renderScenes(){
  for(const ds of ['droid','molmobot']){
    const fig=document.createElement('figure')
    const title=ds==='droid'?'DROID · Real':'MolmoBot · Simulation'
    fig.innerHTML='<figcaption>'+title+'</figcaption><div class="scene"><img alt="'+title+' camera distribution" src="'+src(ds)+'"></div><div class="aux"></div><div class="sample"></div>'
    for(const [view,label] of [['side','Side view'],['birdeye','Top view']]){
      const sub=document.createElement('figure')
      sub.innerHTML='<img src="'+src(ds+view)+'" alt="'+title+' '+label+'">'
      const marker=document.createElement('span')
      marker.className='projection'
      sub.append(marker)
      fig.querySelector('.aux').append(sub)
    }
    fig.querySelector('figcaption').append(ds==='droid'?' · 95k Trajectories':' · 550k Trajectories')
    $('scenes').append(fig)
    const scene=fig.querySelector('.scene')
    dataset[ds].forEach(([x,y,ep,task,views],i)=>{
      const pin=document.createElement('button')
      pin.className='pin'
      pin.textContent=i+1
      pin.style.left=x+'%'
      pin.style.top=y+'%'
      pin.setAttribute('aria-label',title+' episode '+ep)
      const selectView=()=>{
        if(pin.classList.contains('active'))return
        fig.querySelectorAll('.projection').forEach((marker,j)=>{
          marker.style.left=views[j][0]+'%'
          marker.style.top=views[j][1]+'%'
          marker.textContent=i+1
        })
        scene.querySelectorAll('button').forEach(b=>b.classList.toggle('active',b===pin))
        const sample=fig.querySelector('.sample')
        sample.querySelector('video')?.pause()
        const video=document.createElement('video')
        video.muted=video.defaultMuted=true
        video.controls=false
        video.disablePictureInPicture=true
        video.autoplay=video.loop=video.playsInline=true
        video.poster=src(ds+i)
        video.setAttribute('aria-label',title+' episode '+ep+' · '+task)
        video.onerror=()=>{
          const still=new Image()
          still.src=video.poster
          still.alt='Video unavailable, episode '+ep
          video.replaceWith(still)
        }
        sample.replaceChildren(video,document.createTextNode('Episode '+ep+' · '+task))
        video.src='media/'+ds+i+'.mp4'
      }
      pin.onpointerenter=e=>{if(e.pointerType!=='touch')selectView()}
      pin.onfocus=pin.onclick=selectView
      scene.append(pin)
      if(!i)selectView()
    })
  }
}
renderScenes()
function panel(id,label,name){
  const fig=document.createElement('figure')
  fig.innerHTML='<img alt="'+label+'" src="'+src(name)+'"><figcaption>'+label+'</figcaption>'
  $(id).append(fig)
  return fig.firstChild
}
const clips=['Missed grasp','Collision','Slip'].map((label,i)=>panel('dynamics',label,i+'-0'))
let tick=0
setInterval(()=>{
  if(reduced||document.hidden)return
  tick=(tick+1)%4
  clips.forEach((im,i)=>im.src=src(i+'-'+Math.min(tick,2)))
},850)
for (const [title, slides] of [
  ['Interaction dynamics',['06','07']],
  ['Randomized viewpoint',['13']],
  ['Missed grasp',['10']]
]) {
  const heading=document.createElement('h3')
  heading.textContent=title
  const recordings=document.createElement('div')
  recordings.className='recordings'
  for(const number of slides){
    const video=document.createElement('video')
    video.src='media/MixWorld_Slide_'+number+'_Synced.mp4'
    video.poster='media/slide'+number+'.jpg'
    video.preload='none'
    video.loop=video.muted=video.defaultMuted=video.playsInline=true
    video.controls=false
    video.disablePictureInPicture=true
    video.setAttribute('aria-label',title+' · Ground truth, Ctrl-World and MixWorld (LoRA) across three views')
    recordings.append(video)
    if(!reduced)new IntersectionObserver(([entry])=>{
      if(entry.isIntersecting)video.play().catch(()=>video.pause())
      else video.pause()
    }).observe(video)
  }
  const group=document.createElement('div')
  group.append(heading,recordings)
  $('comparison').append(group)
}
