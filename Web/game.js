'use strict';
const T=THREE,$=q=>document.querySelector(q),scene=new T.Scene(),cam=new T.PerspectiveCamera(80,1,.05,160)
const gpu=new T.WebGLRenderer({antialias:true});document.body.prepend(gpu.domElement)
const heights=[3,4.8,2,3.6,1.6,4.4,2.7,5,3,1.5,3.2,5.2,2.3,4.7,2.5,1.3,3.5,5.1,2.2,4,5.3,2.2,4.6,1.5,3.8,2,5,1.6,4.7,3]
const names=['Neon Mile','Lantern Row','Red Mesa','Canopy','Snowfall','Deep Blue']
const skies=[0x473879,0xfac199,0xff9653,0x76d2e6,0x7088ba,0x00648a]
const mesh=(g,m,p=scene)=>{let o=new T.Mesh(g,m);p.add(o);return o}
const flat=color=>new T.MeshBasicMaterial({color,side:T.DoubleSide})
const V=T.Vector3,pi=Math.PI,clamp=T.MathUtils.clamp,groups=[]
const geo={Cube:new T.BoxGeometry(),Sphere:new T.SphereGeometry(.5,14,9),Cylinder:new T.CylinderGeometry(.5,.5,1,16),Cone:new T.ConeGeometry(.5,1,16)}
scene.add(new T.HemisphereLight(0xfff8fc,0xb3b4ff,1.65))
let sun=new T.DirectionalLight(0xffedcc,2.2);sun.position.set(-4,8,5);scene.add(sun)
for(let i=0;i<6;i++){
 let world=new T.Group();scene.add(world);groups.push(world)
 let batches={}
 for(let [j,kind,c,x,z,y,w,d,h,roll,pitch,yaw] of route){
  if(i!==j||z===-92)continue
  let a=new T.Object3D();a.position.set(x,y,z);a.scale.set(w,h,d)
  a.rotation.set(roll*pi/180,-yaw*pi/180,pitch*pi/180)
  a.updateMatrix();(batches[kind+':'+c.includes('_')]??=[]).push([a.matrix,new T.Color('#'+c.slice(0,6))])
 }
 for(let [key,items] of Object.entries(batches)){
  let [kind,glow]=key.split(':'),m=new T.InstancedMesh(geo[kind],glow==='true'?flat(0xffffff):new T.MeshLambertMaterial(),items.length)
  items.forEach(([mat,col],n)=>{m.setMatrixAt(n,mat);m.setColorAt(n,col)});world.add(m)
 }
}
const plane=new T.Group();scene.add(plane)
function fold(points,c){
 let g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(points,3));mesh(g,flat(c),plane)
}
fold([1.18,0,0,-.95,.64,-.7,-.47,0,0],0xd7eaff)
fold([1.18,0,0,-.47,0,0,-.7,-.38,0],0xff9955)
fold([1.18,0,0,-.47,0,0,-.98,.26,.85],0xfffefa)
fold([1.18,0,0,-.47,0,0,-.64,-.12,.06],0x87b7e9)
let trail=new T.Line(new T.BufferGeometry(),new T.LineBasicMaterial({color:0xfff9e5,transparent:true,opacity:.67}))
scene.add(trail);let wake=[]
const rings=heights.map((h,i)=>{
 let r=new T.Group();scene.add(r);r.position.set((2*i+1)*5,h,0)
 for(let [radius,tube,color] of [[1.15,.115,0x532f53],[1.15,.084,0xffbc35],[1.12,.034,0xfffada]]){
  let hoop=mesh(new T.TorusGeometry(radius,tube,10,64),flat(color),r);hoop.scale.x=.49;hoop.position.z=.13*r.children.length-.42
 }
 return r
})
const star=Array.from({length:18},()=>mesh(new T.OctahedronGeometry(.082),flat(0xffef7b)))
let t=0,y=3,v=0,hits=0,next=0,chain=0,flash=0,mode='menu',best=0,keys={},target=null,unit
const song=$('audio')
try{best=+localStorage.paperBest||0}catch{}
function resize(){
 gpu.setPixelRatio(Math.min(devicePixelRatio,2));gpu.setSize(innerWidth,innerHeight)
 unit=Math.min(innerWidth/20,innerHeight/9)
 cam.aspect=innerWidth/innerHeight;cam.fov=2*Math.atan(innerHeight/24/unit)*180/pi;cam.updateProjectionMatrix()
}
onresize=resize;resize()
function show(m){
 mode=m;$('article').hidden=m==='fly';$('header').hidden=m!=='fly';$('footer').hidden=m!=='fly'
 if(m==='fly'){song.play().catch(()=>{});return}
 song.pause();keys={};target=null
 $('h1').innerHTML=m==='pause'?'FLIGHT<br><i>PAUSED</i>':hits+' / 30<br><i>'+(hits===30?'PERFECT':'LANDED')+'</i>'
 $('p').textContent=m==='pause'?'Press P to resume.':'Personal best '+best+' / 30   ·   '+(hits===30?'Challenge a friend!':'Try to fly a clean route.')
 $('#go').textContent=m==='pause'?'Resume flight':'Fly again　↗'
}
function start(){
 t=v=hits=next=chain=flash=0;y=3;wake=[];song.currentTime=0;keys={};target=null;show('fly')
}
function pause(){if(mode==='fly')show('pause');else if(mode==='pause')show('fly')}
$('#go').onclick=()=>mode==='pause'?pause():start()
$('#mute').onclick=()=>{$('#mute').textContent=(song.muted=!song.muted)?'Muted':'Sound on'}
$('#pause').onclick=pause
onkeydown=e=>{
 if(['Space','ArrowUp','ArrowDown','Enter'].includes(e.code))e.preventDefault()
 if(e.repeat)return
 if(e.code==='KeyR')return start()
 if(e.code==='KeyP')return pause()
 if(mode!=='fly'&&['Enter','Space'].includes(e.code))return $('#go').click()
 keys[e.code]=1
}
onkeyup=e=>delete keys[e.code]
onblur=()=>{if(mode==='fly')show('pause')}
gpu.domElement.onpointerdown=e=>{if(mode==='fly'){gpu.domElement.setPointerCapture(e.pointerId);target=3.25+(innerHeight/2-e.clientY)/unit}}
onpointermove=e=>{if(target!==null)target=3.25+(innerHeight/2-e.clientY)/unit}
onpointerup=onpointercancel=()=>target=null
function step(dt){
 const input=target===null?Number(!!(keys.ArrowUp||keys.KeyW||keys.Space))-Number(!!(keys.KeyS||keys.ArrowDown)):clamp((target-y)*1.65,-1,1)
 while(dt>0){
  const h=Math.min(dt,1/120);dt-=h;t+=h;v+=(input*5-v)*h*7;y=clamp(y+v*h,.65,5.85);flash=Math.max(0,flash-h)
  if(next<30&&t>=next*2+1){
   if(Math.abs(y-heights[next])<=.92){hits++;chain++}else chain=0
   next++;flash=.65;$('#flash').textContent=chain?'✦   '+chain+' in a row':'Missed'
  }
 }
 if(t>=60){t=60;best=Math.max(best,hits);try{localStorage.paperBest=best}catch{}show('end')}
}
function draw(){
 let i=Math.min(5,Math.floor(t/10)),x=t*5,menu=mode==='menu'
 groups.forEach((g,j)=>{g.visible=i===j;g.position.x=j*50})
 scene.background=new T.Color(skies[i]);scene.fog=new T.FogExp2(skies[i],.016)
 cam.position.set(x+3,3.25,12);plane.position.set(x+(menu?6:0),menu?3.2+.26*Math.sin(performance.now()*.002):y,0)
 plane.rotation.set(.2+v*.05,0,menu?.22:v*.077)
 plane.scale.setScalar(menu?2.2:1)
 if(mode==='fly'){wake.push(new V(x-.6,y,0));wake=wake.filter(p=>p.x>x-4)}
 trail.visible=wake.length>1&&!menu
 if(trail.visible){trail.geometry.dispose();trail.geometry=new T.BufferGeometry().setFromPoints(wake)}
 rings.forEach((r,j)=>r.visible=!menu&&j>=next&&j<=next+1)
 star.forEach((s,j)=>{s.visible=flash>0&&chain>0;if(s.visible){
  let a=j*2.4,r=1+(.65-flash)*3;s.position.set(10*next-5+Math.cos(a)*r,heights[next-1]+Math.sin(a)*r,1);s.scale.setScalar(flash*2)}})
 $('#flash').style.opacity=flash*2;$('#zone').textContent='0'+(i+1)+'　/　'+names[i]
 $('#bar').style.width=t/60*100+'%';$('#points').textContent=hits+' / 30';$('#clock').textContent=Math.ceil(60-t)+'s'
 gpu.render(scene,cam)
}
let last=performance.now()
function animate(now){if(mode==='fly')step(Math.min(.1,(now-last)*.001));last=now;draw();requestAnimationFrame(animate)}
requestAnimationFrame(animate)
