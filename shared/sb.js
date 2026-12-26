// إعدادات قاعدة البيانات (Supabase) — المفتاح العام فقط، آمن للنشر
window.SB={url:"https://mkdbgacutdrqisphwrcu.supabase.co",key:"sb_publishable_79SNmdGGAnIsT6xwWrw7dA_n99NdY3m"};
window.sbFetch=(path,opt={})=>fetch(SB.url+path,{...opt,headers:{apikey:SB.key,"Content-Type":"application/json",...(opt.headers||{})}});
window.loadBooked=async slug=>{
  if(SB.url){try{const r=await sbFetch(`/rest/v1/booked_days?slug=eq.${slug}&select=day`);if(r.ok)return(await r.json()).map(x=>x.day)}catch(e){}}
  try{const r=await fetch('booked.json?'+Date.now());if(r.ok)return(await r.json()).booked||[]}catch(e){}
  return[];
};
// الأسعار: موسم > ويكند > أساسي
window.DEFAULT_PRICING={base:500,weekend_price:null,weekend_days:[4,5],weekday_prices:{},rules:[]};
window.loadPricing=async slug=>{
  if(SB.url){try{const r=await sbFetch('/rest/v1/rpc/get_pricing',{method:'POST',body:JSON.stringify({p_slug:slug})});if(r.ok){const j=await r.json();if(j&&j.base)return j}}catch(e){}}
  return {...DEFAULT_PRICING};
};
window.dayKey=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
window.priceInfo=(d,P)=>{
  const k=dayKey(d);let rule=null;
  for(const r of (P.rules||[]))if(r.start<=k&&k<=r.end&&(!rule||r.start>=rule.start))rule=r;
  if(rule)return{price:rule.price,kind:'season',label:rule.label||'موسم'};
  const wp=(P.weekday_prices||{})[d.getDay()];if(wp)return{price:+wp,kind:'weekend',label:'سعر خاص'};
  if(P.weekend_price&&(P.weekend_days||[]).includes(d.getDay()))return{price:P.weekend_price,kind:'weekend',label:'ويكند'};
  return{price:P.base,kind:'base',label:''};
};
window.minPrice=P=>Math.min(P.base,...(P.weekend_price?[P.weekend_price]:[]),...Object.values(P.weekday_prices||{}).map(Number),...(P.rules||[]).map(r=>r.price));
// الاشتراك
window.subStatus=P=>{if(!P.active_until)return{expired:false,daysLeft:null};
  const t=new Date((P.today||dayKey(new Date()))+'T00:00'),u=new Date(P.active_until+'T00:00');
  const d=Math.round((u-t)/864e5);return{expired:d<0,daysLeft:d+1,until:u}};
window.RENEW_PRICE=49;
