(function(){
var d=document,r=d.documentElement,K='xcbda-espell-theme';
try{var t=localStorage.getItem(K);if(t)r.setAttribute('data-theme',t)}catch(e){}
function ready(f){d.readyState==='loading'?d.addEventListener('DOMContentLoaded',f):f()}
ready(function(){
 var hd=d.getElementById('hd'),tt=d.getElementById('tt'),mt=d.getElementById('mt');
 function sc(){d.body.classList.toggle('scroll-y',(window.scrollY||0)>40)}
 sc();window.addEventListener('scroll',sc,{passive:true});
 function dark(){var a=r.getAttribute('data-theme');return a?a==='dark':window.matchMedia('(prefers-color-scheme: dark)').matches}
 tt.addEventListener('click',function(){var n=dark()?'light':'dark';r.setAttribute('data-theme',n);try{localStorage.setItem(K,n)}catch(e){}});
 mt.addEventListener('click',function(){var o=hd.classList.toggle('open');mt.setAttribute('aria-expanded',o?'true':'false')});
 var subs=[].slice.call(d.querySelectorAll('.has-sub'));
 subs.forEach(function(li){
  li.addEventListener('mouseenter',function(){if(window.innerWidth>=1280){subs.forEach(function(x){x.classList.remove('open')});li.classList.add('open')}});
  li.addEventListener('mouseleave',function(){if(window.innerWidth>=1280)li.classList.remove('open')});
  li.querySelector('a').addEventListener('click',function(e){if(window.innerWidth>=1280&&li.querySelector('.sub-menu')&&this.getAttribute('href')==='#panoge'&&!li.classList.contains('open')){e.preventDefault();li.classList.add('open')}});
 });
 d.addEventListener('keydown',function(e){if(e.key==='Escape'){hd.classList.remove('open');subs.forEach(function(x){x.classList.remove('open')})}});
 d.querySelectorAll('.menu a[href^="#"],.menu a[href^="/"]').forEach(function(a){a.addEventListener('click',function(){hd.classList.remove('open')})});
});
})();
