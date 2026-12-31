from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import MagicMock
import numpy as np

from antennas.arrays import feed,output
from antennas.arrays.station import Station,SHAPES
from cst_engine.pdf_generation import submit


class Corporate(unittest.TestCase):
    def setUp(self):
        self.a,self.e=feed.default()
        self.p=feed.Feed()

    def test_networks(self):
        for shape in SHAPES:
            e=Station(shape=shape,reflector_x=436).element()
            board,nets,holes=feed.make(self.a,e,self.p)
            self.assertEqual(len(holes),16)
            self.assertTrue(nets[0]['trace'].disjoint(nets[1]['trace']))
            for j,net in enumerate(nets):
                self.assertTrue(board.contains(net['trace']))
                np.testing.assert_allclose(net['paths'],208)
                self.assertEqual(len(net['posts']),8)
                for i,v in enumerate(net['posts']):
                    self.assertTrue(holes[8*j+i].contains(v))
                    self.assertTrue(net['trace'].covers(v))
                    end=e.ports[j,1,:2]+self.a.xyz[i,:2]
                    from shapely import Point
                    self.assertTrue(v.contains(Point(end)))

    def test_synthesis(self):
        w,q,l,z,zq,ee,eq=self.p.dimensions()
        self.assertAlmostEqual(z,50)
        self.assertAlmostEqual(zq,50*np.sqrt(2))
        self.assertAlmostEqual(l*np.sqrt(eq)*4*4.2,299.792458)
        f,y=feed.response(self.a,self.p)
        self.assertLess(y[200],-150)
        custom=feed.replace(self.p,narrow=.9,transformer=10)
        self.assertGreater(feed.response(self.a,custom)[1][200],-100)

    def test_invalid(self):
        for changes in [dict(board_y=55),dict(board_x=440),dict(pin=1.4),dict(gap=1),
                        dict(transformer=30),dict(width=12),dict(h=-1),dict(er=.99)]:
            with self.subTest(changes=changes),self.assertRaises(ValueError):
                feed.make(self.a,self.e,feed.Feed(**changes))

    def test_history(self):
        text=output.macro(feed.plan(self.a,self.e,self.p))
        for token,count in [('With DiscretePort',2),('With Monitor',3),('.Name "Pin_',16),
                ('Solid.Subtract "UAD_Array:Reflector_0"',16),('Solid.Subtract "UAD_Array:FeedPCB"',16),
                ('.Name "Tree_',2)]:
            self.assertEqual(text.count(token),count)
        self.assertEqual(output.macro(output.project(self.a,self.e)).count('With DiscretePort'),16)

    def test_export(self):
        with TemporaryDirectory() as tmp:
            dest=feed.export(Path(tmp)/'result',self.a,self.e,self.p)
            args=feed.load(dest/'feed.json')
            self.assertEqual(output.macro(feed.plan(*args)),(dest/'feed.bas').read_text())
            self.assertEqual(len((dest/'routes.csv').read_text().splitlines()),17)
            with self.assertRaises(FileExistsError):
                feed.export(dest,*args)

    def test_submit(self):
        engine=MagicMock()
        env=engine.controller.require_connection.return_value
        project=env.new_mws.return_value
        project.save.side_effect=lambda path,**kwargs:Path(path).write_text('mock')
        with TemporaryDirectory() as tmp:
            job=feed.plan(self.a,self.e,self.p)
            out=submit(engine,job,Path(tmp)/'new.cst',tmp,save_record=feed.save)
            self.assertTrue(Path(out['record']).exists())
            self.assertEqual(project.model3d.add_to_history.call_count,len(job.steps))
            env.new_mws.assert_called_once()

    def test_ui(self):
        from tests.qt_support import application,create_test_window,dispose_window
        from gui.feed import Designer
        app=application()
        with TemporaryDirectory() as tmp:
            w=create_test_window(dict(default_project_dir=tmp,cst_install_dir=tmp,python_api_paths=[]))
            try:
                d=Designer(w)
                d.fields['board_y'].setValue(55)
                self.assertFalse(d.send.isEnabled())
                d.restore(*feed.load(Path(__file__).resolve().parents[1]/'assets/demo/station183/1x8/array.json'))
                self.assertTrue(d.send.isEnabled(),d.status.text())
                for c in d.canvases:
                    c.draw()
                d.close()
            finally:
                dispose_window(w)
