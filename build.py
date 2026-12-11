#!/usr/bin/env python3
"""Builds game.html from game.template.html by injecting the detector logic from index.html."""
import re
idx=open('index.html').read()
logic=re.search(r'// ==LOGIC-START==(.*?)// ==LOGIC-END==',idx,re.S).group(1)
t=open('game.template.html').read()
assert '/*__LOGIC__*/' in t
open('game.html','w').write(t.replace('/*__LOGIC__*/',logic))
print('built game.html')
