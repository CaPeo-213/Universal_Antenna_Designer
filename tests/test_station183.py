import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
import numpy as np
from antennas.arrays.station import Station,KEY,SHAPES,sweep
from antennas.arrays import output,model


class StationTests(unittest.TestCase):
    def test_models(self):
        for n in (1,8):
            arr=model.build(dict(nx=n,frequency=4.2,unit="mm",dx=48),2)
            for name in SHAPES:
                e=Station(name,reflector_x=100+(n-1)*48).element()
                text=output.macro(output.project(arr,e))
                self.assertEqual(text.count("With DiscretePort"),2*n)
                self.assertEqual(text.count("With Monitor"),3)
                self.assertEqual(text.count('.Name "Reflector_0"'),1)
                self.assertIn('FrequencyRange "3.2", "5.2"',text)
                for num,i,c,ends in output.ports(arr,e):
                    self.assertEqual(num,2*i+c+1)
                    np.testing.assert_allclose(ends[:,2],[0,.7])
                for part in e.parts:
                    self.assertTrue(part.profile.is_valid)
                    self.assertTrue(len(list(part.faces()))>0)

    def test_roundtrip(self):
        with TemporaryDirectory() as tmp:
            arr=model.build(dict(nx=8,unit="mm",dx=48,frequency=4.2,theta=10),2)
            e=Station(width=37,wall=10,reflector_x=436).element()
            folder=Path(tmp)/'array'
            output.export(folder,arr,e)
            a,b=output.load(folder/'array.json')
            self.assertEqual(e.snapshot,b.snapshot)
            np.testing.assert_allclose(a.weights,arr.weights)
            self.assertEqual(len((folder/'sweep.csv').read_text().splitlines()),19)
            self.assertEqual(len((folder/'ports.csv').read_text().splitlines()),17)

    def test_reject(self):
        for d in [Station(slot=.8),Station(width=5),Station(loss=1),Station(trace1=4)]:
            with self.assertRaises(ValueError):
                d.element()
        with self.assertRaisesRegex(ValueError,"Reflector"):
            output.project(model.build(dict(dx=48,unit='mm'),2),Station().element())
        with self.assertRaisesRegex(ValueError,"chạm"):
            output.project(model.build(dict(dx=30,unit='mm'),2),Station(reflector_x=436).element())

    def test_phase_scan(self):
        a=model.build(dict(frequency=4.2,nx=8,theta=12,dx=45,unit="mm"),2)
        orig=a.weights.copy()
        _,rows=sweep(a,1)
        self.assertEqual(len(rows),9)
        self.assertGreater(rows[0][1],12)
        self.assertLess(rows[-1][1],12)
        np.testing.assert_equal(a.weights,orig)

    def test_editor(self):
        from tests.qt_support import application
        from gui.array_pro import ArrayPro
        from gui.station import Editor
        app=application()
        d=ArrayPro(None,KEY)
        self.assertEqual(d.table.rowCount(),16)
        d.station(1)
        self.assertEqual(d.table.rowCount(),2)
        editor=Editor(d)
        editor.fields['slot'].setValue(.5)
        self.assertFalse(editor.ok.isEnabled())
        editor.fields['slot'].setValue(1.1)
        for i in range(3):
            editor.shape.setCurrentIndex(i)
            self.assertTrue(editor.ok.isEnabled(),editor.note.text())
        editor.close()
        d.station(8)
        self.assertEqual(d.table.rowCount(),16)
        d.close()
