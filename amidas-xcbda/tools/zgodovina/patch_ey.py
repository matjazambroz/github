s = open('build_site.py').read()
if 'Od leta 1991' not in s:
    s = s.replace("print('classes',n1,n2,n3)",
        "root,n4=re.subn(r'<div class=\"ey\" style=\"color: rgb\\(26, 25, 25\\);\">Od leta 1991[^<]*</div>','',root)\n"
        "print('classes',n1,n2,n3,'ey',n4)", 1)
    s = s.replace("'Od leta 1991'", "'Od leta 1991'")
open('build_site.py', 'w').write(s)
