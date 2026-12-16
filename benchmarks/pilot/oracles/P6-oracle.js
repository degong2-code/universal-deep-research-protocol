// Synthetic P6 oracle; no dependencies, network, or external execution.
// Run with node P6-oracle.js. All ranking comparisons use exact BigInt fractions.
const B=40,R=[20,150];
const score=(a,c,h,p,r)=>[(100n+4n*BigInt(a))*(100n+BigInt(Math.min(100,10+4*c)))*BigInt(Math.floor(12*(100+3*h)/100)),12n*BigInt(100+Math.max(0,r-5*p))];
const cmp=(x,y)=>x[0]*y[1]-y[0]*x[1];
const all=[], reduced=[];
for(let a=0;a<=B;a++)for(let c=0;c<=B-a;c++)for(let h=0;h<=B-a-c;h++)all.push([a,c,h,B-a-c-h]);
for(let c=0;c<=B;c++)for(let p=0;p<=B-c;p++){
  let prev=-1;
  for(let h=0;h<=B-c-p;h++){
    const n=Math.floor(12*(100+3*h)/100);
    if(n!==prev){reduced.push([B-c-p-h,c,h,p]);prev=n;}
  }
}
const max=(xs,f)=>xs.reduce((b,v)=>cmp(f(v),f(b))>0n?v:b,xs[0]);
const opt=R.map(r=>max(all,v=>score(...v,r)));
const ref=R.map((r,i)=>score(...opt[i],r));
const robust=v=>R.map((r,i)=>{const s=score(...v,r);return[s[0]*ref[i][1],s[1]*ref[i][0]];}).reduce((a,b)=>cmp(a,b)<0n?a:b);
const rbest=max(all,robust);
const ties=(xs,f,b)=>xs.filter(v=>cmp(f(v),f(b))===0n);
const gcd=(a,b)=>b===0n?a:gcd(b,a%b);
const fmt=s=>{const g=gcd(s[0],s[1]);return String(s[0]/g)+"/"+String(s[1]/g);};
const greedy=r=>{let v=[0,0,0,0];for(let i=0;i<B;i++)v=max(v.map((x,j)=>v.map((z,k)=>z+(j===k?1:0))),w=>score(...w,r));return{v,dps:fmt(score(...v,r))};};
const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
const red=R.map(r=>max(reduced,v=>score(...v,r)));
const rr=max(reduced,robust);
const checks=[
 all.length===12341,reduced.length===4598,
 same(opt,[[16,14,6,4],[6,4,0,30]]),
 same(ref.map(fmt),["23821/75","3906/25"]),
 same(rbest,[14,12,14,0]),fmt(robust(rbest))==="17459/19530",
 same(opt,red),same(rbest,rr),
 R.every((r,i)=>ties(all,v=>score(...v,r),opt[i]).length===1),
 ties(all,robust,rbest).length===1,
 R.every((r,i)=>cmp(score(...greedy(r).v,r),ref[i])<0n)
];
if(!checks.every(Boolean))throw Error("P6 oracle failed: "+JSON.stringify(checks));
console.log(JSON.stringify({checks:checks.length,all:all.length,reduced:reduced.length,opt,dps:ref.map(fmt),rbest,worst:fmt(robust(rbest)),robustDps:R.map(r=>fmt(score(...rbest,r))),greedy:R.map(greedy)},null,2));
