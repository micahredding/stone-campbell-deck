/* Edit mode for a chapter deck, loaded only when the deck is served by decks/edit.py (never in the built or published file).
   Esc (or e) on a slide: its text and notes become editable. Esc again (or Cmd-S): save; the server writes the chapter's
   slide file, rebuilds and the page reloads on the same slide. Discard: reload without saving. Text only: pictures,
   figures and charts are not editable. See decks/EDIT_MODE.md. */
(function(){
  var q=new URLSearchParams(location.search);
  if(q.get('presenter')||q.get('preview'))return;
  var B=document.body,on=false,sec=null,recs=[],busy=false;
  var css=document.createElement('style');
  css.textContent=
    'body.editing #deck .slide.on{outline:2px dashed rgba(201,162,74,.65);outline-offset:-8px;caret-color:#c9a24a}'+
    'body.editing #deck .slide.on *{cursor:text}'+
    'body.editing #deck .slide.on [contenteditable=false],body.editing #deck .slide.on [contenteditable=false] *{cursor:default}'+
    'body.editing #deck .slide.on .frag{opacity:1!important;transform:none!important}'+
    'body.editing #deck .slide.on :focus{outline:none}'+
    'body.editing #deck .slide.on aside.notes{display:block!important;position:fixed;left:3vw;right:3vw;bottom:2vh;max-height:28vh;overflow:auto;'+
      'background:rgba(18,14,11,.96);color:#ede4d3;font:17px/1.45 -apple-system,system-ui,sans-serif;text-align:left;padding:12px 16px;'+
      'border:1px solid #c9a24a;border-radius:6px;z-index:60;opacity:1;visibility:visible;transform:none;text-shadow:none}'+
    'body.editing #deck .slide.on aside.notes:before{content:"NOTES";display:block;font-size:11px;letter-spacing:.12em;color:#c9a24a;margin-bottom:4px}'+
    '#editbar{position:fixed;top:0;left:0;right:0;z-index:70;display:none;align-items:center;gap:14px;padding:8px 16px;'+
      'background:#c9a24a;color:#1a140f;font:600 14px/1.3 -apple-system,system-ui,sans-serif}'+
    'body.editing #editbar{display:flex}'+
    '#editbar button{font:600 13px -apple-system,system-ui,sans-serif;border:1px solid #1a140f;background:#ede4d3;color:#1a140f;border-radius:4px;padding:3px 10px;cursor:pointer}'+
    '#editbar .grow{flex:1;font-weight:400}'+
    '#editmsg{position:fixed;top:50px;left:50%;transform:translateX(-50%);z-index:80;max-width:min(760px,90vw);display:none;'+
      'background:#ede4d3;color:#1a140f;font:15px/1.45 -apple-system,system-ui,sans-serif;padding:14px 18px;border-radius:6px;box-shadow:0 6px 30px rgba(0,0,0,.6)}'+
    '#editmsg b{font-weight:700}#editmsg ul{margin:6px 0 0 18px;padding:0}#editmsg .x{margin-top:8px;font-size:12px;opacity:.7}'+
    '#notepanel{position:fixed;top:48px;right:16px;width:min(460px,92vw);z-index:75;display:none;background:#ede4d3;color:#1a140f;'+
      'font:14px/1.4 -apple-system,system-ui,sans-serif;padding:12px 14px;border-radius:6px;box-shadow:0 6px 30px rgba(0,0,0,.6)}'+
    '#notepanel textarea{width:100%;box-sizing:border-box;height:90px;font:15px/1.4 -apple-system,system-ui,sans-serif;padding:6px;border:1px solid #c9a24a;border-radius:4px;resize:vertical}'+
    '#notepanel .sel{font-style:italic;margin:4px 0 6px;color:#5a4a33}#notepanel .row{display:flex;gap:8px;justify-content:flex-end;margin-top:8px;align-items:center}'+
    '#notepanel .row span{flex:1;font-size:12px;opacity:.7}#notepanel button{font:600 13px -apple-system,system-ui,sans-serif;border:1px solid #1a140f;background:#c9a24a;color:#1a140f;border-radius:4px;padding:3px 10px;cursor:pointer}'+
    '#notepanel ul{margin:8px 0 0 16px;padding:0;font-size:12px;color:#5a4a33}#editnotecount{font-weight:400;font-size:12px}'+
    '#edithint{position:fixed;left:12px;top:8px;z-index:40;font:12px -apple-system,system-ui,sans-serif;color:#c9a24a;opacity:.75;transition:opacity 1s}';
  document.head.appendChild(css);
  var bar=document.createElement('div');bar.id='editbar';
  bar.innerHTML='<span id=editwhere>Editing</span><span class=grow>Click text to change it &middot; Esc or &#8984;S saves &middot; &#8984;Z undoes</span>'+
    '<span id=editnotecount></span><button id=editnote title="A request in words, for Claude to carry out">Note to Claude</button><button id=editsave>Save</button><button id=editdiscard>Discard</button>';
  var msg=document.createElement('div');msg.id='editmsg';
  var hint=document.createElement('div');hint.id='edithint';hint.textContent='Edit mode ready: Esc or e edits this slide';
  var np=document.createElement('div');np.id='notepanel';
  np.innerHTML='<b>Note to Claude</b> about this slide<div class=sel id=notesel></div>'+
    '<textarea id=notetext placeholder="e.g. make this text larger; put Campbell&rsquo;s portrait at the side; split this into two slides"></textarea>'+
    '<div class=row><span>&#8984;Enter sends &middot; Esc closes</span><button id=notesend>Send</button></div><ul id=notelist></ul>';
  B.appendChild(bar);B.appendChild(msg);B.appendChild(hint);B.appendChild(np);
  setTimeout(function(){hint.style.opacity='0'},5000);
  function show(html,sticky){msg.innerHTML=html+(sticky?'<div class=x>Click or press any key to close</div>':'');msg.style.display='block'}
  function hide(){msg.style.display='none'}
  function esc(t){return String(t).replace(/&/g,'&amp;').replace(/</g,'&lt;')}

  function current(){return document.querySelector('#deck .slide.on')}
  function texts(root){
    var out=[],w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,{acceptNode:function(n){
      var p=n.parentElement;if(!p||p.closest('svg,script,style,[contenteditable=false]'))return NodeFilter.FILTER_REJECT;
      return /\S/.test(n.nodeValue)?NodeFilter.FILTER_ACCEPT:NodeFilter.FILTER_SKIP}});
    while(w.nextNode())out.push(w.currentNode);return out}
  function block(n){var p=n.parentElement;return p.closest('h1,h2,h3,h4,p,li,aside,.sub,.cite,.eyebrow,div')||p}
  function flags(el){return {notes:!!el.closest('aside.notes'),qzone:!!el.closest('.bigquote,.q,.cite')}}

  function enter(){
    if(B.classList.contains('mapon')||B.classList.contains('docon'))return;
    sec=current();if(!sec)return;
    sec.querySelectorAll('img,svg,video,canvas,iframe,picture,.bgl,.bg,[style*="background-image"]').forEach(function(e){e.setAttribute('contenteditable','false')});
    sec.setAttribute('contenteditable','true');sec.spellcheck=true;
    recs=texts(sec).map(function(n){var b=block(n);return {n:n,t:n.nodeValue,b:b,bt:b.textContent}});
    var slides=[].slice.call(document.querySelectorAll('#deck .slide'));
    document.getElementById('editwhere').textContent='Editing slide '+(slides.indexOf(sec)+1);
    on=true;B.classList.add('editing');hide();hint.style.opacity='0';refreshNotes();
  }
  function collect(){
    var edits=[],broken=new Set(),known=new Set(recs.map(function(r){return r.n}));
    recs.forEach(function(r){if(!r.n.isConnected||!sec.contains(r.n))broken.add(r.b)});
    texts(sec).forEach(function(n){if(!known.has(n))broken.add(block(n))});
    var seen=new Set();
    recs.forEach(function(r){
      if(broken.has(r.b)){if(!seen.has(r.b)){seen.add(r.b);var f=flags(r.b);
          edits.push({old:r.bt,new:r.b.isConnected&&sec.contains(r.b)?r.b.textContent:'',notes:f.notes,qzone:f.qzone})}
        return}
      if(r.n.nodeValue!==r.t){var f2=flags(r.n.parentElement);edits.push({old:r.t,new:r.n.nodeValue,notes:f2.notes,qzone:f2.qzone})}
    });
    return edits}
  function leave(){on=false;B.classList.remove('editing');if(sec){sec.removeAttribute('contenteditable')}sec=null;recs=[]}
  function save(){
    if(busy)return;var edits=collect();
    if(!edits.length){leave();return}
    var slides=[].slice.call(document.querySelectorAll('#deck .slide')),n=slides.indexOf(sec)+1;
    var title=(sec.querySelector('h1,h2,.bigquote')||sec).innerText.replace(/\s+/g,' ').trim().slice(0,80);
    post({chapter:window.EDIT_CHAPTER,slide:n,title:title,edits:edits,ctx:recs.map(function(r){return r.t}).filter(function(t){return t.trim().length>=12})});
  }
  var lastReq=null,asks=[];
  function post(req){
    lastReq=req;busy=true;show('<b>Saving and rebuilding&hellip;</b> (a few seconds)');
    fetch('/__edit/save',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(req)})
    .then(function(r){return r.json()}).then(function(r){
      busy=false;var h='';asks=r.ask||[];
      if(r.error)h+='<b>Not saved.</b> '+esc(r.error)+'<br>';
      else if(r.saved)h+='<b>Saved '+r.saved+' change'+(r.saved>1?'s':'')+'.</b> '+esc(r.commit||'')+'<br>';
      if(r.held&&r.held.length)h+='<b>On the review list instead</b> (EDITS_PENDING.md):<ul>'+
        r.held.map(function(x){return '<li>&ldquo;'+esc(x.text)+'&rdquo;: '+x.why+'</li>'}).join('')+'</ul>';
      asks.forEach(function(a,k){   // the same words in more than one place: which one did you mean?
        h+='<div style="margin-top:8px"><b>&ldquo;'+esc(a.text)+'&rdquo;:</b> these words appear in '+a.choices.length+' places in the slide file. Which one is this slide?'+
          a.choices.map(function(c,i){return '<div><button class=pick data-k="'+k+'" data-i="'+i+'" style="margin:4px 0;text-align:left;font:13px -apple-system,system-ui,sans-serif;'+
            'background:#fff;border:1px solid #c9a24a;border-radius:4px;padding:4px 8px;cursor:pointer;max-width:100%">line '+c.line+': '+esc(c.snippet)+'</button></div>'}).join('')+'</div>'});
      if(asks.length)h+='<div class=x>Closing this drops the edit above</div>';
      var sticky=!!(r.error||(r.held&&r.held.length)||asks.length);
      if(r.reload&&!sticky){show(h);setTimeout(function(){location.reload()},700);return}
      leave();show(h,sticky&&!asks.length);
      msg.dataset.reload=r.reload||r.error||(r.held&&r.held.length)||asks.length?'1':'';
    }).catch(function(e){busy=false;show('<b>Could not reach the edit server.</b> Is <code>python3 decks/edit.py</code> still running? Your edits are still on the page; press Esc to try again.',true)});
  }
  msg.addEventListener('click',function(e){var b=e.target.closest('button.pick');if(!b)return;e.stopPropagation();
    var a=asks[+b.dataset.k],c=a.choices[+b.dataset.i];
    post({chapter:lastReq.chapter,slide:lastReq.slide,title:lastReq.title,ctx:lastReq.ctx,edits:[Object.assign({},a.edit,{pick:c.pick})]})});
  function closeMsg(){if(msg.style.display==='block'&&!busy){hide();if(msg.dataset.reload){msg.dataset.reload='';location.reload()}return true}return false}

  window.addEventListener('keydown',function(e){
    if(!on&&closeMsg()){e.preventDefault();e.stopImmediatePropagation();return}
    if(!on){
      if((e.key==='Escape'||((e.key==='e'||e.key==='E')&&!e.metaKey&&!e.ctrlKey&&!e.altKey))&&!B.classList.contains('mapon')&&!B.classList.contains('docon')){
        e.preventDefault();e.stopImmediatePropagation();enter()}
      return}
    e.stopImmediatePropagation();   // while editing, keys type: the deck does not move
    if(np.style.display==='block'){
      if(e.key==='Escape'){e.preventDefault();closeNote()}
      else if(e.key==='Enter'&&(e.metaKey||e.ctrlKey)){e.preventDefault();sendNote()}
      return}
    if(e.key==='Escape'||((e.metaKey||e.ctrlKey)&&(e.key==='s'||e.key==='S'))){e.preventDefault();save();return}
    if(e.key==='Enter')e.preventDefault();   // one line stays one line
  },true);
  ['click','touchend','touchstart','mousedown'].forEach(function(t){
    window.addEventListener(t,function(e){
      if(!on&&t==='click'&&!e.target.closest('#editmsg button')&&closeMsg()){e.stopImmediatePropagation();return}
      if(on&&!e.target.closest('#editbar,#notepanel'))e.stopImmediatePropagation()},true)});
  document.addEventListener('paste',function(e){if(!on||e.target.closest&&e.target.closest('#notepanel'))return;e.preventDefault();
    document.execCommand('insertText',false,(e.clipboardData||window.clipboardData).getData('text/plain').replace(/\s*\n\s*/g,' '))},true);
  document.addEventListener('drop',function(e){if(on)e.preventDefault()},true);
  // ---- notes to Claude: saved to the chapter's NOTES_FOR_CLAUDE.md, for a Claude session to carry out ----
  var noteSel='';
  function slideNo(){return [].slice.call(document.querySelectorAll('#deck .slide')).indexOf(sec)+1}
  function refreshNotes(list){
    function show_(l){var mine=l.filter(function(x){return x.slide===slideNo()});
      document.getElementById('editnotecount').textContent=mine.length?(mine.length+' note'+(mine.length>1?'s':'')+' waiting for Claude'):'';
      document.getElementById('notelist').innerHTML=mine.map(function(x){return '<li>'+esc(x.line)+'</li>'}).join('')}
    if(list){show_(list);return}
    fetch('/__edit/notes').then(function(r){return r.json()}).then(show_).catch(function(){})}
  function openNote(){
    var t=(window.getSelection()?String(window.getSelection()):'').replace(/\s+/g,' ').trim();
    noteSel=sec&&t&&sec.textContent.replace(/\s+/g,' ').indexOf(t)>=0?t.slice(0,300):'';
    document.getElementById('notesel').textContent=noteSel?'About: \u201c'+noteSel+'\u201d':'';
    np.style.display='block';var ta=document.getElementById('notetext');ta.focus()}
  function closeNote(){np.style.display='none'}
  function sendNote(){
    var ta=document.getElementById('notetext'),text=ta.value.trim();if(!text)return;
    var title=(sec.querySelector('h1,h2,.bigquote')||sec).innerText.replace(/\s+/g,' ').trim().slice(0,80);
    fetch('/__edit/note',{method:'POST',headers:{'Content-Type':'application/json'},
      body:JSON.stringify({chapter:window.EDIT_CHAPTER,slide:slideNo(),title:title,sel:noteSel,text:text})})
    .then(function(r){return r.json()}).then(function(r){
      if(r.error){show('<b>Note not saved.</b> '+esc(r.error),true);return}
      ta.value='';closeNote();refreshNotes(r.notes);
      show('<b>Note saved for Claude.</b> '+esc(r.commit||'')+' Ask a Claude session to &ldquo;do the deck notes&rdquo;.');setTimeout(hide,2500)})
    .catch(function(){show('<b>Could not reach the edit server.</b> Your note is still in the box.',true)})}
  document.getElementById('editnote').addEventListener('mousedown',function(e){e.preventDefault()});   // keep the slide's selection
  document.getElementById('editnote').addEventListener('click',function(e){e.stopPropagation();np.style.display==='block'?closeNote():openNote()});
  document.getElementById('notesend').addEventListener('click',function(e){e.stopPropagation();sendNote()});
  document.getElementById('editsave').addEventListener('click',function(e){e.stopPropagation();save()});
  document.getElementById('editdiscard').addEventListener('click',function(e){e.stopPropagation();location.reload()});
})();
