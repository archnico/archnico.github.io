#!/usr/bin/env python3
"""H-5 current direction: registry, visual geometry and document consistency."""
import json
from pathlib import Path
T=Path(__file__).resolve().parents[1]
m=json.loads((T/'misure.json').read_text()); t=m['tower']; c=m['h5_r11']
assert t['module_count']==5 and c['node_order']==['n4','n5','n3','n2','n1']
assert t['base_mm']==c['base_mm']==[990,310]
assert t['module_pitch_mm']==c['pitch_mm']==200
assert t['module_envelope_study_mm']==c['carrier_envelope_mm']==[120,284,None]
assert t['module_heights_study_mm']==c['carrier_heights_mm']==[280,280,430,370,280]
assert c['max_height_from_inner_top_mm']==127+max(c['carrier_heights_mm'])==557
assert c['max_swept_height_from_inner_top_mm']==557+280
assert c['fujitsu_body_gap_compact_mm']==200-58.7
assert c['fujitsu_body_gap_wide_mm']==270-58.7
assert c['laptop_depth_reserve_total_mm']=={'n3':29,'n2':56}
assert t['guide_gap_mm']==c['guide_gap_mm']==200-138==62
assert c['carrier_gap_mm']==200-120==80
assert c['guide_footprint_margin_mm']==[95-69,(310-284)//2]
assert c['base_to_nominal_furniture_margin_mm']==[(1345-990)/2,(330-310)/2]
assert t['internal_hdd_count']==0 and t['manufacturer_max_top_load_kg']==20
assert t['loaded_mass_kg'] is None and not t['manufacturing_approved']
assert not c['thermal_compact_approved'] and not any(m['current_decision']['gates'].values())
assert m['historical_r81_tower_2026_11_24']['module_count']==7
s=(T/'assets/h5-hybrid-viewer.js').read_text()
assert 'length:990,depth:310,angle:Math.PI*0/180,pitch:200,first:95,cy:155' in s
assert "NODES=['n4','n5','n3','n2','n1']" in s
assert 'assets/h5-hybrid-viewer.js' in (T/'index.html').read_text()
for f in ['README.md','registro.html','index.html']:
 assert 'H5_R11_CANONE_2026-12-09.md' in (T/f).read_text()
assert m['model']=='H-5 R-11 C120 Hybrid'
assert c['n4_inventory']['ram_gb']==4 and c['n4_inventory']['storage']=='HGST HDD 500 GB'
assert not c['geometry_changed_from_r10'] and not c['n4_inventory']['physical_measurements_verified']
assert 'n5 presunto gemello: hardware e avvio non verificati.' in s
print('PASS H-5 canonical registry, viewer, docs; physical gates remain open')
