/* Shows an "Install app" button inside BizFlow / DownFlow when the browser offers installation (beforeinstallprompt).
   Nothing is shown where the browser cannot install the app; the download pages explain the manual steps for those browsers. */
(function(){var ev=null,btn=null,biz=location.pathname.indexOf('/bizflow/')>-1;
function en(){try{return localStorage.getItem('cuder_app_lang')=='en'}catch(e){return false}}
function standalone(){return window.matchMedia&&matchMedia('(display-mode: standalone)').matches||navigator.standalone===true}
function mk(){if(!ev||standalone())return;var sb=document.getElementById('sbf');if(!sb||(btn&&sb.contains(btn)))return;
 var lab=en()?'Install app':'نصب برنامه';btn=document.createElement('button');btn.type='button';btn.className=biz?'nv':'fb2';btn.title=lab;
 btn.innerHTML='<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12m0 0l-4-4m4 4l4-4M5 21h14"/></svg><span>'+lab+'</span>';
 btn.onclick=function(){if(!ev)return;ev.prompt();ev.userChoice.then(function(){ev=null;if(btn){btn.remove();btn=null}},function(){})};sb.insertBefore(btn,sb.firstChild)}
window.addEventListener('beforeinstallprompt',function(e){e.preventDefault();ev=e;mk()});
window.addEventListener('appinstalled',function(){ev=null;if(btn){btn.remove();btn=null}});
setInterval(mk,1500)})();
