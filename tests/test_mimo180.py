from tempfile import TemporaryDirectory
from pathlib import Path
from unittest import TestCase
import numpy as np
from antennas.mimo import Design,LAYOUTS,KINDS,load,collisions
from antennas.arrays.output import ports,macro

class MimoTests(TestCase):
    def test_all_layouts(self):
        for kind in KINDS:
            for layout in LAYOUTS[:3]:
                for n in (2,3,4,8,16):
                    d=Design(kind=kind,count=n,pitch=100,layout=layout)
                    a,e=d.build()
                    self.assertFalse(collisions(a,e))
                    self.assertEqual([p[0] for p in ports(a,e)],list(range(1,n+1)))
                    self.assertEqual(macro(d.plan()).count('.PortNumber "'),n)

    def test_rotation(self):
        a,e=Design(count=2).build()
        ends=list(ports(a,e))[1][3]-a.xyz[1]
        np.testing.assert_allclose(ends[:,0],0,atol=1e-9)
        np.testing.assert_allclose(ends[:,1],e.ports[0,:,0])

    def test_collision(self):
        with self.assertRaises(ValueError):
            Design(pitch=1).plan()

    def test_manual(self):
        d=Design(count=2,layout=LAYOUTS[3],positions=[[0,0,45],[80,0,-45]])
        with TemporaryDirectory() as t:
            root=d.export(Path(t)/'test')
            self.assertEqual(macro(load(root/'mimo.json').plan()),macro(d.plan()))
            self.assertEqual(len((root/'pairs.csv').read_text().splitlines()),2)
            self.assertEqual(len((root/'ports.csv').read_text().splitlines()),3)
            with self.assertRaises(FileExistsError):
                d.export(root)

    def test_solver(self):
        text=macro(Design().plan())
        self.assertIn('Solver.FrequencyRange "3.6", "4"',text)
        self.assertIn('.StimulationPort "All"',text)
        self.assertNotIn('Solver.Start',text)

    def test_bounds(self):
        for kw in (dict(count=1),dict(count=17),dict(center=float('nan')),dict(low=4),dict(layout=LAYOUTS[3])):
            with self.assertRaises(ValueError):
                Design(**kw).build()

    def test_ui(self):
        from tests.qt_support import application,create_test_window,dispose_window
        from gui.mimo import MimoDialog
        app=application()
        with TemporaryDirectory() as t:
            w=create_test_window(dict(default_project_dir=t,cst_install_dir=t,python_api_paths=[]))
            try:
                d=MimoDialog(w)
                self.assertTrue(d.send.isEnabled(),d.status.text())
                d.layout_choice.setCurrentIndex(3)
                self.assertFalse(d.send.isEnabled())
                d.count.setValue(6)
                self.assertEqual(d.table.rowCount(),6)
                d.refresh()
                self.assertTrue(d.send.isEnabled(),d.status.text())
                d.table.cellWidget(1,0).setValue(d.table.cellWidget(0,0).value())
                d.refresh()
                self.assertFalse(d.send.isEnabled())
                d.close()
            finally:
                dispose_window(w)
