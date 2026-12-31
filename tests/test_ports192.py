import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace as NS
from unittest.mock import Mock,patch
import numpy as np
from simulation import ports as m,control
from results.multiport import demo
from tests.qt_support import application,create_test_window,dispose_window
from gui.port_designer import Designer,Editor

ROOT=Path(__file__).resolve().parents[1]


class Ports(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.array=control.build(ROOT/'assets/demo/fit1871/1x8/array.json')
        cls.patch=control.build(ROOT/'assets/demo/demo.json')

    def setUp(self):
        tmp=TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name)
        self.s=m.imported(self.array)

    def test_array(self):
        self.assertEqual(len(self.s.ports),16)
        self.assertFalse(m.audit(self.s,m.solids(self.array)))
        for g,start in [('P45',1),('M45',2)]:
            s=m.Setup.load(ROOT/f'docs/ports192/{g}.json')
            self.assertEqual([int(k) for k,_ in m.excitation(s)],list(range(start,17,2)))
            self.assertEqual(np.count_nonzero(s.weights()),8)

    def test_single_and_selected(self):
        self.s.drive='Single'
        self.s.single=13
        self.assertEqual(m.excitation(self.s)[0][0],'13')
        self.s.drive='Selected'
        self.s.ports[0].enabled=False
        self.assertEqual(len(m.excitation(self.s)),15)

    def test_rebuild(self):
        for j in [self.array,self.patch,control.build(ROOT/'assets/demo/microstrip152/Hairpin/microstrip.json')]:
            s=m.imported(j)
            job=m.rebuild(j,s)
            self.assertEqual(control.describe(job)['ports'],len(s.ports))
            text='\n'.join(v for _,v in job.steps)
            self.assertEqual(text.count('With Boundary'),1)
            self.assertEqual(text.count('With DiscretePort'),len(s.ports))
            self.assertEqual(text.count('.StimulationPort '),1)

    def test_save(self):
        p=self.root/'a.json'
        self.s.save(p)
        self.assertEqual(m.history(self.s),m.history(m.Setup.load(p)))

    def test_duplicate(self):
        a,b=self.s.ports[:2]
        b.a,b.b=a.b,a.a
        with self.assertRaises(ValueError): self.s.check()

    def test_bad_input(self):
        for val in [dict(name='p"'),dict(amp=-2),dict(phase=np.nan),dict(z=0),dict(b=(0,0,0)),dict(kind='Multi-mode')]:
            with self.assertRaises(ValueError): m.Setup([m.Port(**val)]).check()

    def test_faces(self):
        items=m.solids(self.patch)
        metal=next(x for x in items if x.name.endswith(':Ground'))
        a=metal.face(False)
        b=metal.face(True)
        self.assertLess(a[2],b[2])
        s=m.Setup([m.Port(a=b,b=a)])
        notes=m.audit(s,items)
        self.assertTrue(any('ngắn mạch' in n for n in notes))
        self.assertTrue(any('ngược' in n for n in notes))
        s.ports[0].b=(500,0,0)
        notes=m.audit(s,items)
        self.assertTrue(any('ngoài' in n for n in notes))
        self.assertTrue(any('tiếp xúc' in n for n in notes))

    def test_walls(self):
        self.s.walls[0]='periodic'
        with self.assertRaises(ValueError): self.s.check()
        self.s.walls[1]='periodic'
        self.s.symmetry[0]='electric'
        with self.assertRaises(ValueError): self.s.check()
        self.s.symmetry[0]='none'
        self.s.walls[2]='open'
        self.s.space[2]=12
        self.s.manual_space=True
        self.assertIn('.Yminspace "12"',m.boundary(self.s))

    def test_floquet(self):
        s=m.Setup([m.Port(kind='Floquet',modes=2)])
        with self.assertRaises(ValueError): s.check()
        s.walls=['unit cell']*4+['open']*2
        self.assertIn('FloquetPort',m.history(s)[1][1])
        self.assertFalse(m.excitation(s))

    def test_coax(self):
        p=m.Port(kind='Coaxial Feed',w=.5,h=2)
        code,x=m.coax(1,p)
        self.assertEqual(code.count('With Cylinder'),2)
        self.assertEqual(x.a[0]-x.b[0],1.5)
        self.assertEqual(len(m.history(m.Setup([p]))),3)

    def test_wave(self):
        p=m.Port(kind='Multi-mode',modes=3,side='Xmin',w=4,h=2,ref=-2)
        self.assertEqual(p.area(),[(0,0),(-2,2),(-1,1)])
        self.assertIn('.NumberOfModes "3"',m.history(m.Setup([p]))[1][1])
        with self.assertRaises(ValueError): m.Setup([p,m.replace(p,name='B')]).check()

    def test_network(self):
        s=self.s
        net=demo()
        s.drive='Differential'
        for p in s.ports[2:]: p.enabled=False
        out,a,b=m.process(net,s)
        np.testing.assert_allclose(b[:,:,0],net.s[:,:,0]-net.s[:,:,1])
        s.drive='Simultaneous'
        s.ports[1].phase=90
        _,a,b=m.process(net,s)
        np.testing.assert_allclose(b[:,:,0],net.s[:,:,0]+1j*net.s[:,:,1])
        s.drive='Selected'
        s.znew=75
        s.ports[0].remove=5
        out,a,b=m.process(net,s)
        self.assertEqual(out.z,75)
        self.assertEqual(b.shape[2],2)

    def test_deembed(self):
        net=demo()
        self.s.ports[0].remove=10
        out,_,_=m.process(net,self.s)
        np.testing.assert_allclose(out.s[:,0,0],net.s[:,0,0]*np.exp(4j*np.pi*net.f*10/299.792458))

    def test_group(self):
        self.s.drive='Port Group'
        path=self.root/'a.cst'
        path.touch()
        c=NS(project=NS(model3d=NS(run_solver=Mock(return_value=True))),project_path=path,
             save_project=Mock(),execute_vba=Mock(),resource_root=str(self.root))
        reader=Mock()
        self.assertEqual(m.independent(c,self.s,self.root/'run',reader),8)
        self.assertEqual([a.args[1] for a in reader.call_args_list],list(map(str,range(1,17,2))))
        self.assertEqual(c.project.model3d.run_solver.call_count,8)

    def test_column(self):
        api=Mock()
        model=api.ProjectFile.return_value.get_3d.return_value
        model.get_tree_items.return_value=['1D Results/S-Parameters/S1,1']
        model.get_result_item.return_value=NS(get_xdata=lambda:[3,4],get_ydata=lambda:[.1,.2])
        m.export_column('a.cst','1',self.root,2,api)
        self.assertTrue((self.root/'S_1.csv').exists())
        with self.assertRaises(ValueError): m.export_column('a.cst','2',self.root,2,api)

    def test_dialog(self):
        app=application()
        w=create_test_window(dict(default_project_dir=str(self.root),cst_install_dir=str(self.root),python_api_paths=[]))
        self.addCleanup(dispose_window,w)
        d=Designer(w)
        self.addCleanup(d.reject)
        d.use(self.array)
        d.choose('M45')
        self.assertEqual(d.grid.rowCount(),16)
        self.assertEqual(len(m.excitation(d.plan())),8)
        e=Editor(d,d.ports[0])
        e.swap()
        self.assertEqual(e.result_port().side,'Zmin')
        d.use(m.rebuild(self.array,d.plan()))
        self.assertEqual(d.plan().group,'M45')

    def test_one_port(self):
        net=NS(n=1,f=np.array([1.,2.]),s=np.zeros((2,1,1),complex),z=50)
        out,a,b=m.process(net,m.Setup([m.Port()],znew=75))
        np.testing.assert_allclose(b,-.2)

    def test_regenerate(self):
        self.s.drive='Single'
        self.s.single=5
        job=m.rebuild(self.array,self.s)
        path=self.root/'model.json'
        control.write(path,job.record)
        new=control.build(path)
        self.assertIn('.StimulationPort "5"',new.steps[-1][1])
        self.assertEqual(control.describe(new)['ports'],16)
