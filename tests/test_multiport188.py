from unittest import TestCase
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
import numpy as np
from results.mimo import Network,touchstone
from results import multiport as mp


class Test188(TestCase):
    def test_asymmetric(self):
        rng=np.random.default_rng(1)
        with TemporaryDirectory() as tmp:
            for n in [2,3,4,5,8,16,32]:
                net=Network([1,2],(rng.normal(size=(2,n,n))+1j*rng.normal(size=(2,n,n)))*.02,'test',75)
                path=Path(tmp)/f'demo.s{n}p'
                mp.write_snp(net,path)
                read=touchstone(path)
                self.assertEqual(read.z,75)
                np.testing.assert_allclose(read.s,net.s,atol=1e-13)
                np.testing.assert_allclose(mp.pair(net,0,n-1).s[:,1,0],net.s[:,n-1,0])

    def test_z(self):
        m=Network([1],[np.eye(3)*.2],'x',50)
        np.testing.assert_allclose(mp.matrix(m,0,'Z'),np.eye(3)*75)
        np.testing.assert_allclose(mp.matrix(m,0,'Y'),np.eye(3)/75)
        np.testing.assert_allclose(mp.renorm(m,75).s,0)
        d=mp.demo()
        np.testing.assert_allclose(mp.renorm(mp.renorm(d,75),50).s,d.s,atol=1e-13)

    def test_singular(self):
        m=Network([1],[np.eye(3)],'x',50)
        with self.assertRaises(ValueError):
            mp.matrix(m,0,'Z')
        with self.assertRaises(ValueError):
            mp.renorm(m,0)
        with TemporaryDirectory() as tmp:
            root=mp.export(Path(tmp)/'x',m,0,0,0)
            self.assertTrue((root/'Z_warning.txt').exists())
            self.assertFalse((root/'pair.s2p').exists())

    def test_load(self):
        m=Network([1],[[[0,0,.4],[.2,0,.3],[.5,0,.1]]],'x',50)
        for r in [0,25,50,100]:
            g=(r-50)/(r+50)
            self.assertAlmostEqual(mp.pair(m,0,1,r).s[0,1,0],.2+.3*.5*g/(1-.1*g))
        with self.assertRaises(ValueError):
            mp.pair(m,0,0)

    def test_trace(self):
        d=mp.demo()
        np.testing.assert_allclose(mp.trace(d,1,0)[2],.48,atol=1e-10)
        d.s[50,1,0]=0
        self.assertTrue(np.isnan(mp.trace(d,1,0)[2][50]))
        self.assertTrue(np.isnan(mp.trace(mp.band(d,3.6,3.6),1,0)[2][0]))
        with self.assertRaises(ValueError):
            mp.band(d,4.1,4.2)

    def test_health(self):
        net=Network([1,2],[[[0,.2],[.8,.5]],[[.5,0],[0,1.1]]],'x',50)
        rows,sigma,err=mp.summary(net)
        self.assertAlmostEqual(rows[0][3],3)
        self.assertEqual(rows[0][4],2)
        self.assertEqual(rows[0][5],1)
        self.assertTrue(np.isnan(rows[1][3]))
        self.assertAlmostEqual(sigma.max(),1.1)
        self.assertAlmostEqual(err.max(),.6)

    def test_ui(self):
        from tests.qt_support import application
        app=application()
        from gui.multiport import Analyzer
        d=Analyzer()
        try:
            self.assertTrue(d.ready,d.info.text())
            self.assertEqual(d.table.rowCount(),16)
            d.strongest(0,1)
            self.assertEqual(d.i,2)
            d.z.setValue(75)
            d.apply()
            d.kind.setCurrentIndex(1)
            d.custom.setChecked(True)
            d.load_r.setValue(100)
            self.assertTrue(d.ready,d.info.text())
            with TemporaryDirectory() as tmp:
                with patch('gui.multiport.QFileDialog.getExistingDirectory',return_value=tmp):
                    d.save()
                root=next(Path(tmp).iterdir())
                net=touchstone(root/'pair.s2p')
                self.assertEqual(net.z,75)
                np.testing.assert_allclose(net.s,mp.pair(d.net,0,2,100).s)
                self.assertTrue((root/'Z.csv').is_file())
            d.load(mp.demo(2))
            self.assertEqual(d.matrix_table.rowCount(),2)
        finally:
            d.close()
