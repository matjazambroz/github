s = open('build_site.py').read()
a = s.index("// carousel")
b = s.index("// count-up")
new = r'''// carousel (neskoncna zanka)
var track=$('.cc > div'),orig=$$('.sl',track),n=orig.length,pos=1,lk=false,TR='transform .5s ease';
var cf=orig[0].cloneNode(true),cl=orig[n-1].cloneNode(true);
track.insertBefore(cl,orig[0]);track.appendChild(cf);
var all=$$('.sl',track);
function show(){track.style.transform='translateX('+(-pos*100)+'%%)';all.forEach(function(s,j){s.setAttribute('aria-hidden',j===pos?'false':'true')})}
track.style.transition='none';show();
function slide(d){if(lk)return;lk=true;pos+=d;track.style.transition=TR;show();setTimeout(function(){if(pos===0||pos===n+1){pos=pos===0?n:1;track.style.transition='none';show();void track.offsetWidth;}lk=false},520)}
$('[aria-label="Prejšnja zgodba"]').addEventListener('click',function(){slide(-1)});
$('[aria-label="Naslednja zgodba"]').addEventListener('click',function(){slide(1)});
'''
s = s[:a] + new + s[b:]
s = s.replace("root=fix(R['root'])", "root=fix(R['root']).replace('Več datotek hkrati je v redu.','Datotek je lahko več.')")
open('build_site.py', 'w').write(s)
