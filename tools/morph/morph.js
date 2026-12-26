// MORPH ENGINE - one object lives for the whole video and changes shape at every scene change.
// S = [{t, x, y, w, h, r, bg, html, up(t,el), d}]  t = when the change starts, d = length (0.8 s)
const _hx=c=>{const m=/^#(..)(..)(..)$/.exec(c);return m.slice(1).map(v=>parseInt(v,16))};
const _lc=(a,b,p)=>{const A=_hx(a),B=_hx(b);return`rgb(${A.map((v,i)=>Math.round(mix(v,B[i],cl(p)))).join()})`};
// soft spring: fast start, tiny overshoot, no bounce
const mo=x=>{x=Math.max(0,x);return x>=1.6?1:1-Math.exp(-6.4*x)*(Math.cos(3.6*x)+1.78*Math.sin(3.6*x))};
function HERO(S,o={}){
 const e=document.createElement("div");e.className="a";e.style.cssText=`left:0;top:0;overflow:hidden;z-index:${o.z||5};visibility:hidden;box-shadow:0 44px 100px rgba(30,40,70,.22),0 6px 20px rgba(30,40,70,.09),0 0 0 1px rgba(0,0,0,.05)`;
 e.innerHTML=S.map(s=>`<div class="l" style="position:absolute;left:50%;top:50%;width:${s.w}px;height:${s.h}px;margin:${-s.h/2}px 0 0 ${-s.w/2}px;opacity:0">${s.html||""}</div>`).join("");
 $("stage2").append(e);const L=[...e.children];
 // geometry at any time; every property follows the same object, so nothing ever jumps
 const at=t=>{let g={...S[0]};for(let i=1;i<S.length;i++){const s=S[i],D=s.d||.8,x=(t-s.t)/D;if(x<=0)break;
   const big=s.w*s.h>g.w*g.h,p=mo(x),pw=mo(big?x:x*1.12),ph=mo(big?x*.92:x*1.25),from=g;
   const mid=Math.sin(Math.PI*cl(x));g={x:mix(from.x,s.x,p),y:mix(from.y,s.y,p)-mid*(s.arc??0),w:Math.max(8,mix(from.w,s.w,pw)),h:Math.max(8,mix(from.h,s.h,ph)),bgA:from.bgC||from.bg,bg:s.bg,r:mix(from.r,s.r,cl(p))};
   g.r+=mid*Math.min(g.w,g.h)*.16;g.i=i;g.x0=x}
  g.r=Math.min(g.r,Math.min(g.w,g.h)/2);return g};
 const api={at,e};
 EL.push({e,fn(t){const a=o.a??S[0].t,b=o.b??1e9;if(t<a||t>b){e.style.display="none";return}e.style.display="block";
  const g=at(t);let I=0;for(let i=1;i<S.length;i++)if(t>=S[i].t)I=i;const s=S[I],P=S[I-1],x=I?(t-s.t)/(s.d||.8):9,In=o.in===0?1:cl((t-a)/.25);
  e.style.visibility="visible";e.style.opacity=In*(1-cl((t-(b-.25))/.25)*(o.fade?1:0));
  e.style.width=g.w+"px";e.style.height=g.h+"px";e.style.borderRadius=g.r+"px";e.style.transform=`translate(${g.x-g.w/2}px,${g.y-g.h/2}px) scale(${I?1:mix(.9,1,mo((t-a)/.8))})`;
  e.style.background=I?_lc(P.bg,s.bg,(x-.1)/.5):s.bg;
  L.forEach((l,i)=>{let q=0;if(i==I)q=I?eio((x-.28)/.55):1;else if(i==I-1)q=1-eio(x/.42);
   if(I&&s.win&&P.win){if(i==I)q=eio((x-.12)/.6);else if(i==I-1)q=x<.75?1:0;}   // window into window: the new picture covers the old one, no white flash
   if(q<.004){l.style.visibility="hidden";return}l.style.visibility="inherit";l.style.opacity=q;
   const k=Math.max(g.w/S[i].w,g.h/S[i].h);l.style.transform=`scale(${k})`;l.style.filter=q<.98?`blur(${(1-q)*10}px)`:"none";S[i].up&&S[i].up(t,l)})}});
 return api}
// a helper item that is BORN from the hero and goes BACK into it (no fade-in from nowhere)
function EMIT(H,o){const {a,b,x,y}=o,mv0=o.mv;const el=add({...o,a:a-.001,b:b+.6,fx:"none",z:o.z||4,d:0,mv:t=>{const p=mo((t-a)/.8),q=eio((t-b)/.45),k=p*(1-q),g=H.at(t);return{x:(g.x-x)*(1-k),y:(g.y-y)*(1-k),s:mix(.12,1,k),o:cl(Math.min((t-a)/.2,(b+.45-t)/.18)),b:(1-cl(k))*8}}});return el}
// what the hero can be
const WIN=(id,t,x,y,W,o={})=>{const c=CL[id],s=W/c.w,H=c.h*s;return{t,x,y,w:W,h:H+46,r:30,win:1,bg:"#ffffff",...o,html:`<div class="bar" style="background:#fff"><b></b><b></b><b></b><span style="position:absolute;left:0;right:0;text-align:center;font-size:21px;font-weight:600;color:#6e6e73">${o.title||""}</span></div><img style="position:absolute;left:0;top:46px;width:${W}px;height:${H}px">${(o.hl||[]).map(h=>`<div class="hl" style="position:absolute;left:${h[0]*s-6}px;top:${46+h[1]*s-6}px;width:${h[2]*s+12}px;height:${h[3]*s+12}px;opacity:0"></div>`).join("")}`,
 up(tt,l){const n=Math.max(1,Math.min(c.n,Math.floor((tt-(o.t0??t))*25+1e-4)+1)),im=l.querySelector("img");if(im.dataset.n!=n){im.dataset.n=n;im.src=`c/${id}/${String(n).padStart(4,"0")}.jpg`}(o.hl||[]).forEach((h,i)=>{const m=l.querySelectorAll(".hl")[i];m.style.opacity=cl((tt-h[4])/.2)*(1-cl((tt-h[5])/.2));m.style.transform=`scale(${mix(1.15,1,mo((tt-h[4])/.7))})`})}}};
const BALL=(icon,t,x,y,s,bg,o={})=>({t,x,y,w:s,h:s,r:s/2,bg,...o,html:`<div style="width:100%;height:100%;display:flex;align-items:center;justify-content:center">${icon?ic(icon,s*.5,"#fff",7):""}</div>`});
const CARD=(html,t,x,y,w,h,o={})=>({t,x,y,w,h,r:52,bg:"#ffffff",...o,html});
