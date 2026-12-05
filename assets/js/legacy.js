/* Old public URLs (/about.html, /bizflow/features.html, /bizflow/app/ ...) now live under /assets/.
   GitHub Pages serves 404.html for them; this script forwards visitors (and Supabase email links, which
   carry tokens in the query/hash) to the new location, keeping ?query and #hash. */
(function(){
  var p=location.pathname.replace(/\/{2,}/g,'/'),to=null,m;
  if(/^\/assets\//.test(p)) return;
  if(m=p.match(/^\/(about|account|changelog|compare|contact|faq|forgot|legal|login|products|resources|reviews|roadmap|search|signup|support)\.html$/)) to='/assets/'+m[1]+'.html';
  else if(m=p.match(/^\/(bizflow|downflow)\/?$/)) to='/assets/'+m[1]+'/index.html';
  else if(m=p.match(/^\/(bizflow|downflow)\/(index|features|pricing|download|docs|faq|changelog)\.html$/)) to='/assets/'+m[1]+'/'+m[2]+'.html';
  else if(m=p.match(/^\/(bizflow|downflow)\/app\/?(index|guide)?(\.html)?$/)) to='/assets/'+m[1]+'/app/'+(m[2]||'index')+'.html';
  if(to) location.replace(to+location.search+location.hash);
})();
