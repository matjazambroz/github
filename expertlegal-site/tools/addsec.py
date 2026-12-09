#!/usr/bin/env python3
"""Vstavi razdelke pred 'Kako začeti' v članek (po path) v data/extend/*.py. Uporaba: addsec.py file.py add.py (add.py: ADD={path:[(h,[p..])]})"""
import sys, runpy
f, a = sys.argv[1], runpy.run_path(sys.argv[2])['ADD']
s = open(f).read()
parts = s.split("dict(path='")
out = [parts[0]]
for part in parts[1:]:
    path = part.split("'")[0]
    if path in a:
        k = "   ('Kako začeti', ["
        assert k in part, path
        new = ''.join("   (%r, [\n%s]),\n" % (h, ",\n".join("     %r" % x for x in ps)) for h, ps in a[path])
        part = part.replace(k, new + k, 1)
    out.append(part)
open(f, 'w').write("dict(path='".join(out))
