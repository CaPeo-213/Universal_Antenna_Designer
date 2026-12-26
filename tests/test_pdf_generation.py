"""Integration tests with a recording CST API double. No CST installation needed."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import Mock, patch

from cst_engine.cst_controller import CSTController
from cst_engine.vba_engine import VBAEngine
from cst_engine.pdf_generation import groups, plan, submit, SubmissionError
from designs.design_manager import DesignManager

DEMO = Path(__file__).resolve().parents[1] / "assets/demo/reconstructed_068/design.json"


def save_stub(path, allow_overwrite):
    if allow_overwrite:
        raise AssertionError("Refusing overwrite")
    with Path(path).open("xb") as f:
        f.write(b"API double, not a real CST model")


class Connection:
    def __init__(self):
        self.connected = False
        self.design_environment = Mock()
        self.project = self.design_environment.new_mws.return_value
        self.project.save.side_effect = save_stub
        self.project.model3d.add_to_history.return_value = None

    def connect(self):
        self.connected = True


class GenerationTests(TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.file = self.root / "Mẫu.cst"
        self.p = DesignManager.load_design(DEMO)["parameters"]
        self.conn = Connection()
        self.project = self.conn.project
        self.controller = CSTController(self.conn)
        self.old = self.controller.project = Mock()
        self.controller.project_path = self.root / "old.cst"
        self.engine = VBAEngine(self.controller)

    def send(self, merge=True):
        return submit(self.engine,plan(self.p,merge),self.file,self.root/"records")

    def test_example(self):
        job = plan(self.p)
        self.assertEqual((job.islands,job.joins,len(job.steps)),(1,57,3))
        code = "\n".join(c for title,c in job.steps)
        self.assertEqual(code.count("Solid.Add"),57)
        self.assertEqual(code.count("With Brick"),60)
        self.assertNotIn("Sub Main",code)
        self.assertNotIn("End Sub",code)
        self.assertNotIn("Solver.Start",code)
        self.assertIn('.Epsilon "4.3"',code)

    def test_corner_only(self):
        self.assertEqual(groups([[0,0,2,2],[2,2,5,5]]),[[0],[1]])

    def test_shared_partial_edges(self):
        self.assertEqual(groups([[0,0,6,2],[0,2,2,4],[4,2,6,6],[6,5,9,7],[10,0,11,1]]),
                         [[0,1,2,3],[4]])

    def test_separate_islands(self):
        job = plan(dict(self.p,tiles_px=[[0,0,2,2],[2,0,4,2],[9,0,12,2]]))
        self.assertEqual((job.islands,job.joins),(2,1))

    def test_no_merge(self):
        job = plan(self.p,False)
        self.assertEqual(job.joins,0)
        self.assertFalse(any("Solid.Add" in c for _,c in job.steps))

    def test_reject_invalid(self):
        with self.assertRaises(ValueError):
            plan(dict(self.p,tiles_px=[[0,0,4,9],[1,2,3,5]]))
        self.assertFalse(self.conn.connected)

    def test_numeric_source(self):
        job = plan(dict(self.p,substrate='unsafe "text"\nEnd With'))
        self.assertNotIn("unsafe","".join(c for title,c in job.steps))

    def test_bottom_layer(self):
        job = plan(dict(self.p,layer="bottom",full_ground=False))
        self.assertNotIn('.Name "Ground"',job.steps[0][1])
        self.assertIn('.Zrange "-0.035000000", "0.000000000"',job.steps[1][1])

    def test_fresh_project(self):
        result = self.send()
        self.assertIs(self.controller.project,self.project)
        self.assertEqual(self.controller.project_path,self.file)
        self.assertTrue(self.conn.connected)
        self.old.save.assert_not_called()
        self.old.model3d.add_to_history.assert_not_called()
        self.project.save.assert_called_once_with(str(self.file),allow_overwrite=False)
        self.assertEqual(self.engine.history_count,3)
        saved = json.loads(result["record"].read_text(encoding="utf8"))
        self.assertEqual(saved["status"],"vba_submitted")
        self.assertEqual(saved["project_path"],str(self.file))
        self.assertEqual(saved["parameters"],self.p)

    def test_existing_connection(self):
        self.conn.connected = True
        self.conn.connect = Mock()
        self.send()
        self.conn.connect.assert_not_called()

    def test_existing_file(self):
        self.file.write_bytes(b"keep")
        with self.assertRaises(FileExistsError):
            self.send()
        self.assertFalse(self.conn.connected)
        self.assertEqual(self.file.read_bytes(),b"keep")

    def test_existing_data_folder(self):
        self.file.with_suffix("").mkdir()
        with self.assertRaises(FileExistsError):
            self.send()

    def test_api_missing(self):
        self.project.model3d = None
        with self.assertRaisesRegex(SubmissionError,"unavailable"):
            self.send()
        self.assertIs(self.controller.project,self.old)

    def test_avoid_active(self):
        self.conn.design_environment.new_mws.return_value = self.old
        with self.assertRaises(SubmissionError):
            self.send()
        self.old.model3d.add_to_history.assert_not_called()

    def test_false_result(self):
        self.project.model3d.add_to_history.side_effect = [None, False]
        with self.assertRaisesRegex(SubmissionError,"1/3"):
            self.send()
        self.project.save.assert_not_called()
        self.assertIs(self.controller.project,self.old)

    def test_history_error(self):
        self.project.model3d.add_to_history.side_effect = [True,RuntimeError("Boolean failed")]
        with self.assertRaisesRegex(SubmissionError,"Boolean failed"):
            self.send()
        self.assertEqual(self.engine.history_count,1)
        self.assertFalse(self.file.exists())

    def test_save_refused(self):
        self.project.save.side_effect = None
        self.project.save.return_value = False
        with self.assertRaisesRegex(SubmissionError,"rejected the save"):
            self.send()
        self.assertIs(self.controller.project,self.old)

    def test_no_file(self):
        self.project.save.side_effect = None
        with self.assertRaisesRegex(SubmissionError,"verified"):
            self.send()
        self.assertIs(self.controller.project,self.old)

    def test_record_failure(self):
        with patch.object(DesignManager,"save_unique",side_effect=OSError("Read only")):
            result = self.send()
        self.assertTrue(self.file.exists())
        self.assertIn("Read only",result["warning"])
        self.assertEqual(self.project.save.call_count,1)
        self.assertIs(self.controller.project,self.project)

    def test_connect_failed(self):
        self.conn.connect = Mock(side_effect=ImportError("API missing"))
        with self.assertRaisesRegex(SubmissionError,"API missing"):
            self.send()
        self.conn.design_environment.new_mws.assert_not_called()
