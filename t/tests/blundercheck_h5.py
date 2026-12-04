#!/usr/bin/env python3
"""Audit H-5 viewer solids: 2 OEM envelopes + 3 PCB proxies; not real CAD."""
from pathlib import Path
import blundercheck_fb1 as old
T=Path(__file__).resolve().parents[1]
old.JS=T/'assets/h5-viewer.js'; old.HTML=T/'index.html'
for scene,focus,wings in [('tower',0,False),('rear',0,False),('thermal',0,False),('standalone',0,False),('standalone',0,True)]+[('module',i,False) for i in range(5)]:
 boxes=old.recorded_boxes(scene,focus,wings)
 movable=[x for x in boxes if x['bay'] is not None and x['group'] not in ('FBGUIDE','FBCRADLE')]
 fixed=[x for x in boxes if x['group'] in old.structural_groups()]
 assert all(x['bay'] in range(5) for x in movable)
 for x in movable:
  assert abs(x['angle'])<1e-9
  obs=fixed+[o for o in movable if o['bay']!=x['bay']]
  assert not any(old.intersects({**x,'h':x['h']+280},o) for o in obs), ('sweep',scene,x)
 oem=[x for x in boxes if x['name'].startswith('Fujitsu OEM · dima')]
 boards=[x for x in boxes if x['name'].startswith('Scheda madre illustrativa')]
 if scene=='module':
  assert len(oem)==int(focus<2) and len(boards)==int(focus>=2)
 else:
  assert len(oem)==2 and len(boards)==3
  assert [b['bay'] for b in oem]==[0,1] and [b['bay'] for b in boards]==[2,3,4]
  assert all(b['w']==65 and b['d']==195 and b['h']==190 for b in oem)
  assert len([b for b in boxes if b['group']=='FBGUIDE'])==40
 if scene=='tower':
  for i in range(5):
   b=[x for x in boxes if x['bay']==i]
   assert b and all(x['x']-x['w']/2>=0 and x['x']+x['w']/2<=990 and x['y']-x['d']/2>=0 and x['y']+x['d']/2<=310 for x in b)
  feet=[x for x in boxes if x['group']=='LIGHTPAD']
  assert len(feet)==6 and all(0<=x['x'] and x['x']+x['w']<=990 for x in feet)
 if scene=='standalone':
  assert len([x for x in boxes if x['group']=='STANDJOINT'])==6
  assert len([x for x in boxes if x['group']=='STANDPAD'])==(4 if wings else 0)
 print('OK 280 mm illustrative sweep',scene,focus,wings)
print('PASS H5 visual audit; OEM vents, support contact, wiring and physical strength unverified')
