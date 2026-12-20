(function(){
var d=document,r=d.documentElement,K='xcbda-espell-theme';
try{var t=localStorage.getItem(K);if(t)r.setAttribute('data-theme',t)}catch(e){}
function ready(f){d.readyState==='loading'?d.addEventListener('DOMContentLoaded',f):f()}
ready(function(){
 var hd=d.getElementById('hd'),tt=d.getElementById('tt'),mt=d.getElementById('mt');
 var ly=window.scrollY||0;
 function sc(){var y=window.scrollY||0;d.body.classList.toggle('scroll-y',y>40);
  if(hd.classList.contains('open')||hd.querySelector('.has-sub.open')||y<=80){hd.classList.remove('away')}
  else if(y>ly+4){hd.classList.add('away')}else if(y<ly-4){hd.classList.remove('away')}
  ly=y}
 sc();window.addEventListener('scroll',sc,{passive:true});
 function dark(){var a=r.getAttribute('data-theme');return a?a==='dark':window.matchMedia('(prefers-color-scheme: dark)').matches}
 function ps(){tt.setAttribute('aria-pressed',dark()?'true':'false')}ps();
 tt.addEventListener('click',function(){var n=dark()?'light':'dark';r.setAttribute('data-theme',n);try{localStorage.setItem(K,n)}catch(e){}ps()});
 mt.addEventListener('click',function(){var o=hd.classList.toggle('open');mt.setAttribute('aria-expanded',o?'true':'false')});
 var subs=[].slice.call(d.querySelectorAll('.has-sub'));
 subs.forEach(function(li){
  li.addEventListener('mouseenter',function(){if(window.innerWidth>=1280){subs.forEach(function(x){x.classList.remove('open')});li.classList.add('open')}});
  li.addEventListener('focusin',function(){if(window.innerWidth>=1280){subs.forEach(function(x){x.classList.remove('open')});li.classList.add('open')}});
  li.addEventListener('focusout',function(e){if(!li.contains(e.relatedTarget)){li.classList.remove('open')}});
  li.querySelector('a').addEventListener('click',function(e){if(window.innerWidth>=1280&&li.querySelector('.sub-menu')&&this.getAttribute('href')==='/espell/#panoge'&&!li.classList.contains('open')){e.preventDefault();li.classList.add('open')}});
 });
 hd.addEventListener('mouseleave',function(){subs.forEach(function(x){x.classList.remove('open')})});
 d.addEventListener('keydown',function(e){if(e.key==='Escape'){hd.classList.remove('open');subs.forEach(function(x){x.classList.remove('open')})}});
 d.querySelectorAll('.menu a[href^="#"],.menu a[href^="/"]').forEach(function(a){a.addEventListener('click',function(){hd.classList.remove('open')})});
});
})();
