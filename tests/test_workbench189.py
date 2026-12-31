from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch
import numpy as np
from tests.qt_support import application,create_test_window,dispose_window
from gui.workbench import Workbench,TOOLS
from results.multiport import demo


class WorkbenchTests(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app=application()
        cls.tmp=TemporaryDirectory()
        cls.host=create_test_window(dict(default_project_dir=cls.tmp.name,cst_install_dir=cls.tmp.name,python_api_paths=[]))
        cls.b=Workbench(cls.host)
        cls.b.resize(1440,900)
        cls.b.show()

    @classmethod
    def tearDownClass(cls):
        cls.b.hide()
        dispose_window(cls.host)
        cls.tmp.cleanup()

    def test_all_tools(self):
        for key in TOOLS:
            p=self.b.show_tool(key)
            self.app.processEvents()
            self.assertFalse(p.isWindow())
            self.assertTrue(p.isVisible())
            self.assertIs(p,self.b.page(key))
        for size in [(1100,700),(1440,900)]:
            self.b.resize(*size)
            self.app.processEvents()
            self.assertEqual(self.b.stack.count(),len(TOOLS))

    def test_array(self):
        b=self.b
        page=b.show_tool('array')
        page.station(8)
        with patch.object(b,'replace_ok',return_value=True):
            b.to_feed()
            self.assertEqual(len(b.pages['feed'].active[0].xyz),8)
            b.to_array()
            self.assertEqual(page.table.rowCount(),16)

    def test_divider(self):
        b=self.b
        b.show_tool('divider')
        b.capture('multi')
        self.assertEqual(b.chosen().n,3)
        b.extract()
        self.assertEqual(b.chosen().n,2)
        b.show_tool('ladder')
        b.compare()
        self.assertEqual(len(b.pages['ladder'].graph.figure.axes[0].lines),6)

    def test_filter(self):
        b=self.b
        p=b.show_tool('filter')
        b.capture()
        n=b.chosen()
        with patch.object(b,'replace_ok',return_value=True):
            b.to_circuit()
        circuit=b.pages['ladder']
        self.assertTrue(circuit.actions[0].isEnabled())
        np.testing.assert_allclose(n.s[[0,-1]],circuit.net.s[[0,-1]],atol=1e-5)
        p.table.item(0,1).setText('0')
        b.show_tool('filter')
        with self.assertRaises(ValueError):
            b.capture()
        p.calculate()

    def test_matching(self):
        b=self.b
        net=b.add_net(demo())
        b.route('multi')
        with patch.object(b,'replace_ok',return_value=True):
            b.to_matching()
        p=b.pages['match']
        z=p.source[:,1]+1j*p.source[:,2]
        np.testing.assert_allclose((z-net.z)/(z+net.z),net.s[:,0,0])

    def test_metrics(self):
        b=self.b
        net=b.add_net(demo())
        b.route('metrics')
        p=b.pages['metrics']
        self.assertIs(p.net,net)
        self.assertTrue(p.save.isEnabled(),p.status.text())
        b.capture('multi')
        np.testing.assert_allclose(b.pages['multi'].net.s,net.s)

    def test_session(self):
        b=self.b
        while b.networks:
            b.remove()
        with self.assertRaises(ValueError):
            b.chosen()
        original=b.add_net(demo(4))
        with TemporaryDirectory() as tmp:
            with patch('gui.workbench.QFileDialog.getExistingDirectory',return_value=tmp):
                b.save_set()
            manifest=next(Path(tmp).glob('*/results.json'))
            b.remove()
            with patch('gui.workbench.QFileDialog.getOpenFileNames',return_value=([str(manifest)],'')):
                b.open_file()
            np.testing.assert_allclose(b.chosen().s,original.s,atol=1e-13)

    def test_state(self):
        b=self.b
        page=b.show_tool('ladder')
        page.fields['lead'].setValue(4.125)
        b.show_tool('multi')
        b.reject()
        b.show()
        self.assertAlmostEqual(b.show_tool('ladder').active.lead,4.125)
