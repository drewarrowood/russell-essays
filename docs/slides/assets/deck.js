/* Minimal single-file deck runner: arrows / space / PageUp-Down / Home-End, click halves, #N deep links, ?print */
(function(){
  var slides=[].slice.call(document.querySelectorAll('.slide'));
  var i=0;
  function fit(){var s=Math.min(window.innerWidth/1280,window.innerHeight/720);document.documentElement.style.setProperty('--scale',s);}
  function show(n){
    i=Math.max(0,Math.min(slides.length-1,n));
    slides.forEach(function(s,k){s.classList.toggle('active',k===i);});
    if(location.hash!=='#'+(i+1)) history.replaceState(null,'','#'+(i+1));
  }
  function fromHash(){var m=/^#(\d+)$/.exec(location.hash);show(m?parseInt(m[1],10)-1:0);}
  if(/[?&]print/.test(location.search)){document.documentElement.classList.add('print');slides.forEach(function(s){s.classList.add('active')});return;}
  window.addEventListener('resize',fit);
  window.addEventListener('hashchange',fromHash);
  document.addEventListener('keydown',function(e){
    var k=e.key;
    if(k==='ArrowRight'||k==='PageDown'||k===' '||k==='n'){show(i+1);e.preventDefault();}
    else if(k==='ArrowLeft'||k==='PageUp'||k==='p'){show(i-1);e.preventDefault();}
    else if(k==='Home'){show(0);}else if(k==='End'){show(slides.length-1);}
    else if(k==='f'){if(document.fullscreenElement)document.exitFullscreen();else document.documentElement.requestFullscreen();}
  });
  document.addEventListener('click',function(e){
    if(e.target.closest('a')||String(window.getSelection())) return;
    show(e.clientX>window.innerWidth/3?i+1:i-1);
  });
  // fit pass: shrink code until each slide's content clears the footer and no line overflows
  function fitCode(){
    slides.forEach(function(s){
      var pres=s.querySelectorAll('pre'); if(!pres.length) return;
      var was=s.classList.contains('active'); s.classList.add('active');
      var foot=s.querySelector('.foot'); var limit=foot?foot.offsetTop-14:706;
      function bottom(){var m=0;[].forEach.call(s.children,function(c){if(c!==foot) m=Math.max(m,c.offsetTop+c.offsetHeight);});return m;}
      function wide(){return [].some.call(pres,function(p){return p.scrollWidth>p.clientWidth+1;});}
      var guard=0;
      while((bottom()>limit||wide())&&guard++<60){
        [].forEach.call(pres,function(p){var f=parseFloat(getComputedStyle(p).fontSize);if(f>12)p.style.fontSize=(f-0.5)+'px';});
      }
      if(!was) s.classList.remove('active');
    });
  }
  var ff=['400 20px "IBM Plex Mono"','600 20px "IBM Plex Mono"','20px "DejaVu Sans Mono Deck"','400 30px "EB Garamond"','600 30px "EB Garamond"','italic 30px "EB Garamond"'];
  if(document.fonts&&document.fonts.load){Promise.all(ff.map(function(f){return document.fonts.load(f,'ℕ→∀a');})).then(function(){return document.fonts.ready;}).then(function(){fitCode();show(i);document.documentElement.classList.add('fitted');});}else{fitCode();}
  window.deck={show:show,count:slides.length,get index(){return i;}};
  fit();fromHash();
})();
