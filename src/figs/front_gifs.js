// Options for the front-page animation (drafts for the author's review), in the look of tools/relay/explain.html.
//   figures/front_a_collapse.gif : a graceful tree drops onto the line; its edge labels become lengths
//   figures/front_b_slide.gif    : on the line, two nodes exchange places and a clash of lengths goes away
//   figures/front_c_whole.gif    : both in one: tree with a clash -> line -> exchange -> graceful
// Each shows the running tally of node and edge labels. Captions are sentences from the explainer.
// Run: node src/figs/front_gifs.js      (needs playwright with chromium, and ffmpeg)
const { chromium } = require("playwright");
const { execFileSync } = require("child_process");
const fs = require("fs"), os = require("os"), path = require("path");

const PAGE = `<!doctype html><meta charset="utf-8"><style>
html,body{margin:0;background:#fff}svg{display:block}
text{font-family:"Liberation Serif","Times New Roman",serif;fill:#111}
</style><svg id="s" width="800" height="600" viewBox="0 0 800 600"></svg><script>
const E=[["e","b"],["a","d"],["a","c"],["f","b"],["a","b"]];
const GOOD={a:5,b:0,c:2,d:3,e:1,f:4}, BAD={a:4,b:0,c:2,d:3,e:1,f:5};
const PL={b:[300,235],a:[500,235],e:[205,140],f:[205,330],c:[595,140],d:[595,330]};
const LY=400, X=k=>150+100*k, RED="#d0021b", YEL="#ffe98a";
const cl=x=>Math.max(0,Math.min(1,x)), ez=x=>{x=cl(x);return x*x*(3-2*x)}, seg=(t,a,b)=>ez((t-a)/(b-a));
const OPT={
 a:{dur:9.5,l0:GOOD,l1:GOOD,lab:[1,2.6],col:[4,6],sw:null,
    cap:t=>t<1?"":t<4.3?"Label every edge with the difference between the nodes it connects.":t<7?"Edge labels now represent the actual distance between two nodes.":"A graceful tree"},
 b:{dur:9,l0:BAD,l1:GOOD,lab:[0,0],col:null,sw:[3.6,5.6],
    cap:t=>t<2.6?"Not graceful":t<6.2?"If we slide around the nodes, then we can arrive at a graceful labelling.":"A graceful tree"},
 c:{dur:15,l0:BAD,l1:GOOD,lab:[1,2.6],col:[4.6,6.6],sw:[9.6,11.6],
    cap:t=>t<1?"":t<3?"Label every edge with the difference between the nodes it connects.":t<4.4?"Not graceful":t<8.6?"Edge labels now represent the actual distance between two nodes.":t<12.2?"If we slide around the nodes, then we can arrive at a graceful labelling.":"A graceful tree"}
};
function draw(key,t){
 const o=OPT[key], p=o.col?seg(t,o.col[0],o.col[1]):1, s=o.sw?seg(t,o.sw[0],o.sw[1]):0;
 const L=s>=1?o.l1:o.l0, moving=s>0&&s<1;
 const pos=v=>{const k=o.l0[v]+(o.l1[v]-o.l0[v])*s, q=PL[v];return [q[0]+(X(k)-q[0])*p, q[1]+(LY-q[1])*p]};
 const val=E.map(([u,v])=>Math.abs(L[u]-L[v]));
 const dup=val.map(x=>val.filter(y=>y===x).length>1);
 const nlab=E.length, shown=i=>o.lab[1]>o.lab[0]?cl((t-(o.lab[0]+(o.lab[1]-o.lab[0])*i/nlab))/0.35):1;
 let h="";
 if(p>0) h+='<line x1="110" x2="690" y1="'+LY+'" y2="'+LY+'" stroke="#bbb" stroke-width="1.5" opacity="'+p+'"/>';
 if(o.sw&&s>0&&s<1||o.sw&&t>o.sw[0]-1.2&&s<1){const a=cl((t-(o.sw[0]-1.2))/0.4)*(1-cl((s-0.85)/0.15));
   for(const k of [4,5]) h+='<circle cx="'+X(k)+'" cy="'+LY+'" r="27" fill="'+YEL+'" opacity="'+a+'"/>';}
 E.forEach(([u,v],i)=>{const P=pos(u),Q=pos(v),r=Math.abs(P[0]-Q[0])/2,hh=p*4/3*r,col=dup[i]&&shown(i)>0?RED:"#111";
   h+='<path d="M'+P[0]+' '+P[1]+' C'+P[0]+' '+(P[1]-hh)+' '+Q[0]+' '+(Q[1]-hh)+' '+Q[0]+' '+Q[1]+'" fill="none" stroke="'+col+'" stroke-width="2.6"/>';});
 E.forEach(([u,v],i)=>{const a=shown(i)*((moving&&o.l0[u]+o.l0[v]!==o.l1[u]+o.l1[v])?0:1); if(a<=0)return;
   const P=pos(u),Q=pos(v),r=Math.abs(P[0]-Q[0])/2,mx=(P[0]+Q[0])/2,my=(P[1]+Q[1])/2-0.75*p*4/3*r,col=dup[i]?RED:"#111";
   h+='<g opacity="'+a+'"><circle cx="'+mx+'" cy="'+my+'" r="13" fill="#fff"/><text x="'+mx+'" y="'+(my+7)+'" text-anchor="middle" font-size="21" font-style="italic" fill="'+col+'" style="fill:'+col+'">'+val[i]+'</text></g>';});
 const slots=p>=1&&o.sw;
 for(const v in PL){const k=slots?null:L[v]; const c=slots?null:pos(v);
   if(!slots) h+='<circle cx="'+c[0]+'" cy="'+c[1]+'" r="19" fill="#fff" stroke="#111" stroke-width="2.2"/><text x="'+c[0]+'" y="'+(c[1]+7)+'" text-anchor="middle" font-size="21">'+k+'</text>';}
 if(slots) for(let k=0;k<6;k++) h+='<circle cx="'+X(k)+'" cy="'+LY+'" r="19" fill="#fff" stroke="#111" stroke-width="2.2"/><text x="'+X(k)+'" y="'+(LY+7)+'" text-anchor="middle" font-size="21">'+k+'</text>';
 h+='<text x="400" y="478" text-anchor="middle" font-size="22">'+o.cap(t)+'</text>';
 // tally
 h+='<text x="250" y="531" text-anchor="end" font-size="21">Nodes:</text>';
 for(let k=0;k<6;k++) h+='<circle cx="'+(280+k*38)+'" cy="524" r="14" fill="#fff" stroke="#111" stroke-width="1.5"/><text x="'+(280+k*38)+'" y="530" text-anchor="middle" font-size="18">'+k+'</text>';
 h+='<text x="250" y="573" text-anchor="end" font-size="21">Edges:</text>';
 const order=val.map((x,i)=>[x,i]).sort((a,b)=>a[0]-b[0]||a[1]-b[1]);
 const done=!val.some((x,i)=>dup[i])&&!moving&&(o.sw?s>=1:t>o.lab[1]+0.4);
 if(done){const a=cl((t-(o.sw?o.sw[1]:o.lab[1]+0.4))/0.4);h+='<rect x="262" y="552" width="'+(38*5-2)+'" height="30" rx="3" fill="'+YEL+'" opacity="'+a+'"/>';}
 order.forEach(([x,i],j)=>{const a=moving?0.25:shown(i); if(a<=0)return; const col=dup[i]?RED:"#111";
   h+='<text x="'+(280+j*38)+'" y="573" text-anchor="middle" font-size="21" font-style="italic" opacity="'+a+'" style="fill:'+col+'">'+x+'</text>';});
 document.getElementById("s").innerHTML=h;
}
</script>`;

(async () => {
  const FPS = 20, tmp = fs.mkdtempSync(path.join(os.tmpdir(), "frontgif-"));
  const b = await chromium.launch(), pg = await b.newPage({ viewport: { width: 800, height: 600 } });
  await pg.setContent(PAGE);
  const names = { a: "front_a_collapse", b: "front_b_slide", c: "front_c_whole" };
  for (const key of Object.keys(names)) {
    const dur = await pg.evaluate(k => OPT[k].dur, key), dir = path.join(tmp, key);
    fs.mkdirSync(dir);
    for (let i = 0; i < dur * FPS; i++) {
      await pg.evaluate(([k, t]) => draw(k, t), [key, i / FPS]);
      await pg.screenshot({ path: path.join(dir, String(i).padStart(4, "0") + ".png") });
    }
    execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-framerate", String(FPS), "-i", path.join(dir, "%04d.png"),
      "-vf", "split[a][b];[a]palettegen=max_colors=48[p];[b][p]paletteuse=dither=none", "-loop", "0",
      "figures/" + names[key] + ".gif"]);
    fs.copyFileSync(path.join(dir, String(dur * FPS - 1).padStart(4, "0") + ".png"), path.join(tmp, key + "_last.png"));
    for (const f of [0.3, 0.5, 0.7]) fs.copyFileSync(path.join(dir, String(Math.floor(dur * FPS * f)).padStart(4, "0") + ".png"), path.join(tmp, key + "_" + f + ".png"));
  }
  await b.close(); console.log(tmp);
})();
