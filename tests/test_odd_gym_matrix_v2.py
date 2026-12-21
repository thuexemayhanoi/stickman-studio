import csv
import json
from collections import Counter
import unittest

from openpyxl import load_workbook

from assets.odd_gym_250 import catalog as v1_catalog
from assets.odd_gym_v2 import art, audio, catalog, layers, render
from assets.odd_gym_v2.qa import COUNTS, contact_locked, cycle_closes, layer_check
from scripts.odd_gym_matrix.workbook import MATRIX, PRODUCTION, ROOT, SEO, records, versioned


def read_json(path):
    return json.loads(path.read_text(encoding='utf8'))


LOT_A_TECHNICAL={'F':'Đạt','I':'Đạt','K':'{1}/{0}/QA.json','P':'{1}/{0}/{0}.mp4'}
TIMELINES={**{p.stem:'out/lot-a' for p in (ROOT/'beats').glob('OG-*.json')},
           **{p.stem:'out/lot-bc' for p in (ROOT/'beats/lot-bc').glob('OG-*.json')}}


def lot_a_technical_cells(ws):
    """Expected QA_200 render cells for each Lot A film that has a render receipt (CP-LOT-A)."""
    cells={}
    for row in range(7,ws.max_row+1):
        code=ws.cell(row,2).value
        if not (code in TIMELINES and ws[f'O{row}'].value):
            continue
        receipt=ROOT/TIMELINES[code]/str(code)/'QA.json'
        for col,value in LOT_A_TECHNICAL.items():
            cells[f'{col}{row}']=value.format(code,TIMELINES[code])
        cells[f'O{row}']=read_json(receipt)['sha256'] if receipt.exists() else ws[f'O{row}'].value
        cells[f'Q{row}']=ws[f'Q{row}'].value
    return cells


class OddGymMatrixV2Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.assets = catalog()
        cls.index = {a['id']:a for a in v1_catalog()+cls.assets}
        cls.production = load_workbook(versioned(PRODUCTION),data_only=True)
        cls.seo = load_workbook(versioned(SEO),data_only=True)
        cls.episodes = {p.stem:read_json(p) for p in (ROOT/'beats').glob('OG-*.json')}

    def test_additive_catalog(self):
        self.assertEqual(len(self.index),250+sum(COUNTS.values()))
        self.assertEqual(Counter(a['kind'] for a in self.assets),COUNTS)
        self.assertEqual(self.assets,read_json(ROOT/'assets/odd_gym_v2/catalog.json'))
        self.assertTrue(all(a['license']=='LicenseRef-StudioOriginal' for a in self.assets))
        for actor in ('A','B'):
            chars=[a['params'] for a in self.assets if a['kind']=='character' and a['params']['rig']==actor]
            self.assertEqual({a['expression'] for a in chars if a['view']=='front'},set(art.EXPRESSIONS))
            self.assertEqual({a['view'] for a in chars},{'front','side','back'})

    def test_motion_closes_and_planted_feet_stay_in_world_space(self):
        for asset in self.assets:
            if asset['kind']=='motion':
                with self.subTest(id=asset['id']):
                    self.assertTrue(cycle_closes(asset))
                    self.assertTrue(contact_locked(asset))

    def test_audio_loop_seam_and_peak(self):
        counts=Counter()
        for asset in self.assets:
            if asset['kind']!='sfx':
                continue
            with self.subTest(id=asset['id']):
                p=asset['params']
                samples=audio.synth(asset)
                counts[p['mode']]+=1
                self.assertGreaterEqual(len(p['layers']),2)
                self.assertEqual(len(samples),round(p['duration']*48000))
                self.assertLessEqual(max(map(abs,samples))/32768,10**(-1/20))
                if p['loop']:
                    self.assertTrue(audio.loop_seam(samples))
                    bad=samples.copy()
                    bad[-1]=-20000
                    self.assertFalse(audio.loop_seam(bad))
                else:
                    self.assertEqual((samples[0],samples[-1]),(0,0))
        self.assertEqual(counts,{'cue':10,'ambient':10,'room-tone':10,'rhythm':8})

    def test_background_layers_and_matching_room_tone(self):
        rooms={a['params']['bg_id'] for a in self.assets if a['params'].get('mode')=='room-tone'}
        bgs={a['id'] for a in self.assets if a['kind']=='background'}
        self.assertEqual(rooms,bgs)
        for id in rooms:
            a=self.index[id]
            self.assertTrue(layer_check(a,render(a),layers(a)))

    def check_id(self,id,kind):
        self.assertEqual(self.index[id]['kind'],kind,id)

    def test_beats_reference_existing_ids_and_fill_exact_scene_frames(self):
        lot_a={r[1]:r for r in records(self.production['Phim_200']) if r[3]=='A - Thử 20'}
        self.assertEqual(len(self.episodes),20)
        self.assertEqual(self.episodes.keys(),lot_a.keys())
        shot_ends={id:{r[5]*30 for r in records(self.production['Phan_canh_600']) if r[2]==id}
                   for id in lot_a}
        sheet=list(self.production['Beat_LotA'].values)[1:]
        self.assertEqual(len(sheet),sum(len(ep['beats']) for ep in self.episodes.values()))
        pilot=read_json(ROOT/'scripts/odd_gym/01-bell.json')
        excel={(row[0],row[1]):row for row in sheet}
        for id,ep in self.episodes.items():
            with self.subTest(id=id):
                self.assertEqual(set(ep),set(pilot))
                self.assertEqual(ep['duration'],lot_a[id][5])
                self.assertEqual(ep['cover_at'],lot_a[id][15])
                self.assertIn(len(ep['beats']),range(15,25))
                prev=0
                ends=set()
                phases=set()
                for nth,b in enumerate(ep['beats'],1):
                    p=b['production']
                    start,end=p['start_frame'],p['end_frame']
                    self.assertEqual(prev,start)
                    self.assertEqual(round(b['t']*30),start)
                    self.assertGreater(end,start)
                    self.assertEqual(excel[id,nth][4],end-start)
                    self.assertEqual(excel[id,nth][5:7],tuple(a[2] for a in b['actors']))
                    self.assertEqual(start<60,p['purpose']=='hook')
                    self.assertIsNone(p['screen_text'])
                    self.assertEqual(len(b['actors']),2)
                    for a in b['actors']:
                        self.assertEqual(len(a),4)
                        self.assertIn(a[1],{-1,1})
                        self.check_id(a[2],'motion')
                    for v in b['props'].values():
                        self.assertEqual(len(v),6)
                        self.check_id(v[0],'prop')
                    for face in p['faces']:
                        self.check_id(face['character_id'],'character')
                    self.check_id(p['bg_id'],'background')
                    self.check_id(p['room_tone_id'],'sfx')
                    self.assertEqual(self.index[p['room_tone_id']]['params']['bg_id'],p['bg_id'])
                    if 'fx' in b:
                        self.assertEqual(len(b['fx']),3)
                        self.check_id(b['fx'][0],'vfx')
                    if 'sfx' in b:
                        self.check_id(b['sfx'],'sfx')
                        self.assertIn(p['sound_frame'],range(start,end))
                    ends.add(end)
                    phases.add(p['purpose'])
                    prev=end
                self.assertTrue(shot_ends[id].issubset(ends))
                self.assertEqual(prev,ep['duration']*30)
                self.assertEqual(phases,{'hook','thử','leo thang','lật','kết'})

    def test_wb_preserves_original_formulas_and_source_values(self):
        for file in (PRODUCTION,SEO):
            old,new=(load_workbook(p) for p in (file,versioned(file)))
            for sheet in old:
                with self.subTest(sheet=sheet.title):
                    original={c.coordinate:c.value for row in sheet for c in row if c.value is not None}
                    # CP-LOT-A: QA_200 technical columns of the 20 rendered Lot A films may hold their
                    # render results; every other cell, including the human-review columns, must not change.
                    lot_a=lot_a_technical_cells(new[sheet.title]) if file==PRODUCTION and sheet.title=='QA_200' else {}
                    for coord,value in lot_a.items():
                        self.assertIn(original.get(coord),('Chưa',None))
                        self.assertEqual(new[sheet.title][coord].value,value)
                    kept={coord:v for coord,v in original.items() if coord not in lot_a}
                    self.assertEqual({coord:new[sheet.title][coord].value for coord in kept},kept)
        self.assertEqual(self.production['Tong_quan']['C11'].value,0)
        shots=records(self.production['Phan_canh_600'])
        self.assertEqual(len(shots),600)
        summary=read_json(MATRIX/'production_v2_summary.json')
        counts=Counter(s[24] for s in shots)
        self.assertEqual({key:counts[key] for key in ('EXACT','APPROX','MISSING')},summary['scene_status'])
        with (MATRIX/'MISSING_v2.csv').open(encoding='utf-8-sig',newline='') as out:
            self.assertEqual(len(list(csv.DictReader(out))),counts['MISSING'])
        for shot in shots:
            for j,kind in enumerate(('background','character','character','prop','motion','vfx','sfx'),15):
                for id in (shot[j] or '').split('; '):
                    if id:
                        self.check_id(id,kind)
        updates=records(self.production['QA_200'])
        rendered=[r for r in updates if r[14]]
        self.assertTrue(all(r[4:10]==('Chưa',)*6 and r[14:19]==(None,)*5
                            and r[19]=='UNSCORED' for r in updates if not r[14]))
        # CP-LOT-A / CP-LOT-BC rows: only Render, Kỹ thuật MP4 and the evidence/SHA/path/time cells are filled.
        self.assertTrue(rendered and {r[1] for r in rendered}<=set(TIMELINES))
        self.assertTrue(all(r[4:10]==('Chưa','Đạt','Chưa','Chưa','Đạt','Chưa') and r[10]
                            and r[15] and r[16] and r[17:19]==(None,)*2 and r[19]=='UNSCORED'
                            and r[12]=='CHƯA NGHIỆM THU' for r in rendered))

    def test_seo_provenance_tags_and_blank_kpis(self):
        sources={r[1]:r for r in records(self.seo['Tu_khoa'])}
        rows=records(self.seo['Matrix_200'])
        self.assertEqual(len(rows),200)
        self.assertEqual(len({r[19].casefold() for r in rows}),200)
        self.assertEqual(len({tag.casefold() for r in rows for tag in r[29].split()}),600)
        for r in rows:
            self.assertEqual(r[21],sources[r[22]][4])
            self.assertEqual(r[25:27],(sources[r[22]][8],sources[r[22]][6]))
            self.assertEqual(r[23:25],r[25:27] if r[19]==r[21] else ('CHƯA ĐO',)*2)
            self.assertIn(len(r[28].split(', ')),range(8,13))
            self.assertEqual(len(r[29].split()),3)
            self.assertEqual(r[35],'CHỜ CHỦ KÊNH QUYẾT')
            self.assertEqual(r[36:],(None,)*5)
