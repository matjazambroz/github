s = open('build_site.py').read()
if '<main' not in s:
    s = s.replace("print('classes',n1,n2,n3)",
        "i1=root.index('<section'); i2=root.index('<footer')\n"
        "root=root[:i1]+'<main style=\"display:flex;flex-direction:column;width:100%;flex:1 0 auto\">'+root[i1:i2]+'</main>'+root[i2:]\n"
        "print('classes',n1,n2,n3)")
    s = s.replace('<meta name="robots" content="noindex,nofollow">',
        '<meta name="robots" content="noindex,nofollow">\n<meta name="description" content="Amidas d.o.o.: prevajanje, lektoriranje, tolmačenje in sodni prevodi v več kot 60 jezikov. Prevajamo v uspeh.">\n<link rel="icon" href="/favicon.svg" type="image/svg+xml">')
open('build_site.py', 'w').write(s)
open('site/favicon.svg', 'w').write(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><circle cx="32" cy="32" r="32" fill="#00ADEF"/>'
    '<text x="32" y="46" text-anchor="middle" font-family="Outfit,Arial,sans-serif" font-weight="800" font-size="44" fill="#fff">a</text></svg>')
