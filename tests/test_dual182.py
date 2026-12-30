from unittest import TestCase
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from antennas.dual import Dual
from results.dual import pair
from tests.qt_support import application,create_test_window,dispose_window

root=Path(__file__).resolve().parents[1]/'assets/demo/dual182'
files=[str(root/(k+'.ffs')) for k in ['P45','M45']]


class DualTests(TestCase):
    def test_export(self):
        for mode in (True,False):
            with TemporaryDirectory() as tmp:
                dest=Dual(mode).export(Path(tmp)/'model')
                text=(dest/'dual.bas').read_text()
                self.assertEqual(text.count('.PortNumber'),2)
                self.assertIn('With Monitor',text)
                self.assertIn('Solver.FrequencyRange "3.6", "4.0"',text)
                self.assertEqual('With Material' in text,mode)

    def test_geometry(self):
        for d in (Dual(lift=.01),Dual(f=5),Dual(side=2),Dual(True,feed=.5)):
            with self.assertRaises(ValueError):
                d.plan()

    def test_ffs(self):
        for _,m in pair(*files)[3.8]:
            for k,v in zip(m,[0,64,24,20,20,20]):
                self.assertAlmostEqual(m[k],v,places=4)

    def test_gui(self):
        from gui.dual import Designer
        app=application()
        with TemporaryDirectory() as tmp:
            w=create_test_window(dict(default_project_dir=tmp,cst_install_dir=tmp,python_api_paths=[]))
            try:
                d=Designer(w)
                for i in (0,1):
                    d.kind.setCurrentIndex(i)
                    self.assertIn('PEC',d.info.text(),d.info.text())
                    d.view.draw()
                with patch.object(d,'pick',side_effect=files):
                    d.open_pair()
                d.plot.draw()
                self.assertEqual(len(d.plot.figure.axes),2)
                self.assertTrue(d.save.isEnabled())
                d.close()
            finally:
                dispose_window(w)
