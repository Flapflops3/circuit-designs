from pathlib import Path
import unittest,zipfile,json
class CircuitTests(unittest.TestCase):
    def test_archive_structure_and_references(self):
        files=list((Path(__file__).resolve().parents[1]/'circuits').glob('*.epro'))
        self.assertEqual(len(files),4)
        for path in files:
            with self.subTest(path=path.name),zipfile.ZipFile(path) as z:
                self.assertIsNone(z.testzip())
                meta=json.loads(z.read('project.json'))
                names=set(z.namelist())
                for key in meta['pcbs']:self.assertIn('PCB/'+key+'.epcb',names)
                for key,schematic in meta['schematics'].items():
                    for sheet in schematic['sheets']:self.assertIn(f'SHEET/{key}/{sheet["id"]}.esch',names)
                for name in names:
                    z.read(name).decode('utf-8')
                    self.assertNotIn('..',Path(name).parts)
                    self.assertEqual(z.getinfo(name).date_time,(1980,1,1,0,0,0))
