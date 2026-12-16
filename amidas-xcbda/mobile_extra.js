(function(){
var tb=[].slice.call(document.querySelectorAll('[role=tab]')),list=tb[0].parentElement;
var sel=document.createElement('select');sel.className='tsel';sel.setAttribute('aria-label','Izberite panogo');
tb.forEach(function(b,i){var o=document.createElement('option');o.value=i;o.textContent=b.textContent;sel.appendChild(o)});
list.parentElement.insertBefore(sel,list);
sel.addEventListener('change',function(){tb[+sel.value].click()});
tb.forEach(function(b,i){b.addEventListener('click',function(){sel.value=i})});
})();
