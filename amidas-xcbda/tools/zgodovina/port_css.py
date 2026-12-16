import re
P = '/tmp/claude-0/s/927281050278/scratchpad/'
f = P + 'claude-0/a/00000000-0000-0000-0000-000000000000/scratchpad/artifact-files/8e3205d9-9349-467a-9aba-eb65ae80d26d/project/Main.dc.html'
src = open(f).read()
css = open(P + 'mobile_extra.css').read()
new_block = css[css.index('@media(max-width:760px){'):].rstrip()
a = src.index('@media(max-width:760px){\n#zakaj{padding:28px 20px 16px')
end_marker = '.sl > div:last-child{gap:6px !important}\n}'
b = src.index(end_marker, a) + len(end_marker)
src = src[:a] + new_block + src[b:]
open(P + 'Main_new.dc.html', 'w').write(src)
print(len(src), src.count('100svh'))
