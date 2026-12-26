"""Calibrated mask to design, OBJ, 2D/3D and geometry macro."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import numpy as np
from PIL import Image

from designs.design_manager import DesignManager
from research.extract import run
from research.dimension_mapping import manual_scale
from research.reconstruction import KIND, design, selected, tiles, solids, macro, normalize
from research.reconstruction_export import settings, write_bundle

DEMO = Path(__file__).resolve().parents[1] / "assets" / "demo"


class RebuildTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = TemporaryDirectory()
        cls.addClassCleanup(temp.cleanup)
        cls.root = Path(temp.name)
        cls.out = cls.root / "extract"
        cls.data = run(DEMO / "demo_dimensions.pdf", cls.out)
        cls.p = selected(cls.data, 0, cls.out)

    def test_calibration(self):
        d = design(self.p)
        self.assertEqual(d["antenna_type"], KIND)
        self.assertEqual(d["status"], "draft")
        calc = d["calculated_dimensions"]
        self.assertAlmostEqual(calc["board_x_mm"], 40, delta=.3)
        self.assertAlmostEqual(calc["board_y_mm"], 30, delta=.3)
        self.assertEqual(self.p["source_sha256"], self.data["sha256"])

    def test_scale_required(self):
        with self.assertRaises(ValueError):
            selected(self.data, 2, self.out)

    def test_ground(self):
        import copy
        data = copy.deepcopy(self.data)
        manual_scale(data["dimensions"]["figures"][2], 1, "X", 36)
        ground = selected(data, 2, self.out)
        self.assertEqual(ground["slot_count"], 1)
        self.assertTrue(all(box[-1] == 0 for box in list(solids(ground))[1:]))
        with self.assertRaises(ValueError):
            design(dict(ground, full_ground=True))

    def test_circular_pattern(self):
        p = selected(self.data, 1, self.out)
        self.assertGreater(len(p["tiles_px"]), 20)
        self.assertAlmostEqual(design(p)["calculated_dimensions"]["metal_area_mm2"], 462, delta=15)
        self.assertIn("Sub BuildLayer1()", macro(p))

    def test_area(self):
        boxes = list(solids(self.p))[1:]
        self.assertAlmostEqual(sum((b-a)*(d-c) for _,a,b,c,d,_,_ in boxes),
            design(self.p)["calculated_dimensions"]["metal_area_mm2"])

    def test_fractal_identity(self):
        folder = self.root / "fractal"
        data = run(DEMO / "demo_research.pdf", folder)
        for idx, g in enumerate(data["geometry"]["figures"]):
            p = selected(data, idx, folder)
            with Image.open(folder/g["mask"]) as img:
                src = np.asarray(img)
            x,y,r,b = p["crop_px"]
            match = np.isin(src[y:b,x:r], [part["id"] for part in g["parts"]
                                           if part["role"] in ("Feed","Patch")])
            mask = np.zeros_like(match)
            for l,t,u,v in p["tiles_px"]:
                mask[t:v,l:u] = True
            self.assertTrue(np.array_equal(mask,match))
            self.assertEqual(p["slot_count"],[9,25,5][idx])

    def test_coordinate_conversion(self):
        p = dict(self.p, crop_px=[0,0,100,50], px_per_mm=10,
                 tiles_px=[[0,0,25,10]], padding_mm=1)
        board,pattern = list(solids(p))
        self.assertEqual(board[1:5], (-6,6,-3.5,3.5))
        self.assertEqual(pattern[1:5], (-5,-2.5,1.5,2.5))

    def test_tile_merge(self):
        self.assertEqual(tiles(np.ones((10,20),bool)), [[0,0,20,10]])

    def test_overlap(self):
        with self.assertRaises(ValueError):
            design(dict(self.p, tiles_px=[[1,2,20,12],[3,4,25,14]]))

    def test_invalid(self):
        for key, value in (("tiles_px",[]),("tiles_px",[[0,0,9999,20]]),("source_page",0),
                           ("px_per_mm",0),("tan_delta",2),("epsilon_r",float("nan")),
                           ("copper_thickness_mm",-1),("substrate_height_mm",False)):
            with self.subTest(key=key), self.assertRaises(ValueError):
                normalize(KIND,dict(self.p,**{key:value}))

    def test_pec_ground(self):
        p = dict(self.p,full_ground=True)
        self.assertEqual(list(solids(p))[1][-2:],(-.035,0.))
        self.assertEqual(list(solids(p))[2][-2],1.6)

    def test_numeric_macro(self):
        p = dict(self.p, substrate='Sample "text"\nEnd Sub',epsilon_r=3.48)
        code = macro(p)
        self.assertNotIn("Sample",code)
        self.assertIn('.Epsilon "3.48"',code)
        self.assertEqual(code.count("With Brick"),len(list(solids(p))))

    def test_suggestions(self):
        data = dict(self.data, dielectrics={"records":[
            dict(page=1,materials=["PTFE"],status="Partial",values={"epsilon_r":[2.2]})]})
        hints,_ = settings(data,self.p)
        self.assertEqual(hints,{"substrate":"PTFE","epsilon_r":2.2})
        data["dielectrics"]["records"] *= 2
        self.assertEqual(settings(data,self.p)[0],{})

    def test_bundle(self):
        dest = write_bundle(self.p,self.root/"bundle")
        obj = DesignManager.load_design(dest/"design.json")
        self.assertEqual(obj["parameters"],self.p)
        self.assertEqual(len(list(dest.iterdir())),6)
        self.assertEqual((dest/"model.obj").read_text().count("\nv "),8*len(list(solids(self.p))))
        for file in ("top_view.png","stack_3d.png"):
            with Image.open(dest/file) as im:
                self.assertGreater(im.width,600)
                im.verify()
        with self.assertRaises(FileExistsError):
            write_bundle(self.p,dest)

    def test_reload_recalculates(self):
        obj = design(self.p)
        obj["calculated_dimensions"]["metal_area_mm2"] = -1
        name = self.root/"restore.json"
        name.write_text(json.dumps(obj))
        self.assertGreater(DesignManager.load_design(name)["calculated_dimensions"]["metal_area_mm2"], 0)
