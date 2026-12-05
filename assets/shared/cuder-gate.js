/* CUDER app gate: BizFlow and DownFlow require a signed-in CUDER account.
   With no stored session the visitor is sent to the login page at once. With one, the app opens immediately and the server confirms the session in the background (auth.getUser); a rejected session signs the user out.
   Honest scope: this is a client-side gate on static files. The server-side enforcement is Supabase itself
   (BizFlow cloud data is protected by row-level security); DownFlow data never leaves the device.
   Offline: if the server cannot be reached, a previously stored session is accepted so installed apps keep working. */
(function(){
var C=window.CUDER_CFG||{},sb=C.supabase||{},de=document.documentElement,KEY='';
try{KEY='sb-'+new URL(sb.url).hostname.split('.')[0]+'-auth-token'}catch(e){}
var app=location.pathname.indexOf('/downflow/')>-1?'downflow':'bizflow';
var loginUrl=new URL('../../login.html',location.href).href+'?next='+app;
var st=document.createElement('style');
st.textContent='html.cg body{visibility:hidden}html.cg{background:#0d1612}html.cg::after{content:"";position:fixed;left:50%;top:50%;width:30px;height:30px;margin:-15px 0 0 -15px;border:3px solid rgba(246,245,241,.15);border-top-color:#8DC29A;border-radius:50%;animation:cgs .8s linear infinite}@keyframes cgs{to{transform:rotate(360deg)}}';
document.head.appendChild(st);de.classList.add('cg');
var left=false;function go(){if(left)return;left=true;de.classList.add('cg');try{window.stop()}catch(e){}location.replace(loginUrl)}
function show(){de.classList.remove('cg')}
var has=false;try{var v=JSON.parse(localStorage.getItem(KEY)||'null');has=!!(v&&v.refresh_token)}catch(e){}
if(!has){go();return}
function offline(e){var st=e&&e.status;return!navigator.onLine||st>=500||(!st&&/^lib-|fetch|network|load failed|abort|timeout/i.test(String(e&&e.message||'')))}
var A=window.CuderAuth;
/* A stored session exists: open the app immediately and confirm it with the server in the background,
   so a slow or blocked connection never keeps the user waiting on a blank screen. */
show();
if(A){A.ready().then(function(c){return c.auth.getUser()}).then(function(r){
 if(r&&r.data&&r.data.user){A.onChange(function(ev,s){if(ev=='SIGNED_OUT'||(!s&&ev!='INITIAL_SESSION'))go()});return}
 if(r&&r.error&&offline(r.error))return;            /* server unreachable: keep the stored session usable */
 A.signOut().catch(function(){}).then(go)           /* no user, or the server rejected the session */
}).catch(function(e){if(!offline(e))A.signOut().catch(function(){}).then(go)})}
window.CuderGate={signOut:function(){return(A?A.signOut():Promise.resolve()).then(go)}};
})();
