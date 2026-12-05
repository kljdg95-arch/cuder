/* Loads Inter + Vazirmatn from Google Fonts WITHOUT blocking the page.
   The stylesheet is added after the page has loaded; until then (or if the host is slow or blocked) the system font stack is used. */
(function(){function go(){if(document.getElementById('vzf'))return;var l=document.createElement('link');l.id='vzf';l.rel='stylesheet';l.href='https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Vazirmatn:wght@400;500;600;700;800&display=swap';document.head.appendChild(l)}
if(document.readyState==='complete')setTimeout(go,50);else addEventListener('load',function(){setTimeout(go,50)})})();
