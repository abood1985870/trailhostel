// إعدادات قاعدة البيانات (Supabase) — المفتاح العام فقط، آمن للنشر
window.SB={url:"https://mkdbgacutdrqisphwrcu.supabase.co",key:"sb_publishable_79SNmdGGAnIsT6xwWrw7dA_n99NdY3m"};
window.sbFetch=(path,opt={})=>fetch(SB.url+path,{...opt,headers:{apikey:SB.key,"Content-Type":"application/json",...(opt.headers||{})}});
window.loadBooked=async slug=>{
  if(SB.url){try{const r=await sbFetch(`/rest/v1/booked_days?slug=eq.${slug}&select=day`);if(r.ok)return(await r.json()).map(x=>x.day)}catch(e){}}
  try{const r=await fetch('booked.json?'+Date.now());if(r.ok)return(await r.json()).booked||[]}catch(e){}
  return[];
};
