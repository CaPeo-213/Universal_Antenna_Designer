import unittest
from unittest.mock import Mock
from tempfile import TemporaryDirectory
from pathlib import Path
import numpy as np
from antennas.mimo import Design,CATALOG,library,load
from antennas.arrays.output import macro
from results.mimo import Network,touchstone,cst,evaluate,export
from core.config import DEMO_DIR


class Metrics(unittest.TestCase):
    def setUp(self):
        temp=TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root=Path(temp.name)

    def test_ideal(self):
        r=evaluate(Network([1],np.zeros((1,2,2)),'ideal',50))
        self.assertEqual(r['ecc'][0,0,1],0)
        self.assertEqual(r['dg'][0,0,1],10)
        np.testing.assert_allclose(r['meg'],-3.01029996)
        self.assertEqual(r['tarc'][0],-300)

    def test_derived(self):
        net=Network([1],[[[.1,.2],[.2,.1]]],'x',50)
        r=evaluate(net)
        self.assertAlmostEqual(r['ecc'][0,0,1],(.04/.95)**2)
        self.assertAlmostEqual(r['tarc'][0],20*np.log10(.3))
        self.assertAlmostEqual(evaluate(net,[0,180])['tarc'][0],-20)
        with self.assertRaises(ValueError):
            evaluate(net,[0])

    def test_invalid(self):
        for v in [1,1.1]:
            r=evaluate(Network([1],[np.eye(2)*v],'x',50))
            self.assertTrue(np.isnan(r['ecc'][0,0,1]))
            self.assertEqual(r['bad'][0],v>1)

    def test_roundtrip(self):
        for n in (2,3,4,8,16,32):
            a=np.random.default_rng(n).normal(size=(3,n,n,2))*.01
            net=Network([1,2,3],a[...,0]+1j*a[...,1],'x',75)
            path=export(net,evaluate(net),self.root/str(n))
            restored=touchstone(path/f'network.s{n}p')
            np.testing.assert_allclose(net.s,restored.s)
            self.assertEqual(restored.z,75)
            np.testing.assert_allclose(net.f,restored.f)

    def test_db_ma(self):
        for fmt,val in [('MA','0.1'),('DB','-20')]:
            p=self.root/'test.s2p'
            p.write_text(f'# MHz S {fmt} R 50\n3800 {val} 0 {val} 90 {val} 180 {val} 0\n')
            net=touchstone(p)
            self.assertAlmostEqual(net.f[0],3.8)
            self.assertAlmostEqual(net.s[0,1,0],.1j)
            self.assertAlmostEqual(net.s[0,0,1],-.1)

    def test_cst(self):
        api=Mock()
        m=api.ProjectFile.return_value.get_3d.return_value
        keys={f'1D Results/S-Parameters/S{i}(1),{j}(1)':i*.1+j*.01j for i in (1,2) for j in (1,2)}
        m.get_tree_items.side_effect=lambda:list(keys)
        def item(key,run):
            self.assertEqual(run,3)
            v=Mock()
            v.get_xdata.return_value=[3800]
            v.get_ydata.return_value=[keys[key]]
            return v
        m.get_result_item.side_effect=item
        net=cst('test.cst','MHz',3,api=api)
        self.assertAlmostEqual(net.f[0],3.8)
        self.assertEqual(net.s[0,1,0],.2+.01j)
        keys.popitem()
        with self.assertRaisesRegex(ValueError,"Thiếu"):
            cst('test.cst',api=api)

    def test_cross(self):
        d=Design(kind=library.CROSS,count=2,pitch=100)
        dst=d.export(self.root/'cross')
        self.assertEqual(macro(load(dst/'mimo.json').plan()).count('.PortNumber "'),4)
        self.assertEqual(len((dst/'pairs.csv').read_text().splitlines()),7)

    def test_library(self):
        self.assertEqual(set(CATALOG),set(library.ENTRIES))
        for k in CATALOG:
            with self.subTest(k=k):
                text=macro(Design(kind=k,count=2,pitch=500).plan())
                self.assertEqual(text.count('.PortNumber "'),4 if k==library.CROSS else 2)

    def test_gui(self):
        from tests.qt_support import application,create_test_window,dispose_window
        from gui.mimo_analysis import Analyzer
        from gui.mimo import MimoDialog
        app=application()
        w=create_test_window(dict(default_project_dir=str(self.root),cst_install_dir=str(self.root),python_api_paths=[]))
        try:
            a=Analyzer(w)
            a.read(DEMO_DIR/'mimo181/synthetic/network.s4p',False)
            self.assertTrue(a.save.isEnabled(),a.status.text())
            a.phase.setText('0,90,180,270')
            self.assertFalse(a.save.isEnabled())
            a.calculate()
            self.assertTrue(a.save.isEnabled())
            d=MimoDialog(w)
            self.assertEqual(d.kind.count(),len(CATALOG))
            d.restore(Design(kind=library.CROSS,count=2,pitch=100))
            self.assertIn('4 cổng',d.status.text())
            d.close()
            a.close()
        finally:
            dispose_window(w)
