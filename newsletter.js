const dialog=document.querySelector('.letters-dialog');
let shown=false; try {shown=sessionStorage.getItem('areum-letters-shown')==='yes';} catch(e){}
function dismiss(){dialog.close();}
dialog.querySelectorAll('.letters-close,.letters-later').forEach(b=>b.addEventListener('click',dismiss));
dialog.addEventListener('click',e=>{if(e.target===dialog)dismiss();});
if(!shown && typeof dialog.showModal==='function'){
 let elapsed=0; let last=performance.now();
 const timer=setInterval(()=>{const now=performance.now(); if(!document.hidden)elapsed+=Math.min(now-last,1000); last=now; if(elapsed>=10000){clearInterval(timer); dialog.showModal(); try{sessionStorage.setItem('areum-letters-shown','yes');}catch(e){} }},250);
}
