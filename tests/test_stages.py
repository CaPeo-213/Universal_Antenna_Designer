import unittest
import numpy as np
from research.stages import panels, interpret, ids, stage_columns, parse_text, details


class VariantTests(unittest.TestCase):
    def setUp(self):
        self.items = [
            ((160, 5, 200, 17), "40mm"),
            ((382, 172, 397, 210), "40mm"),
            ((22, 372, 93, 390), "12mm"),
            ((210, 370, 270, 390), "27mm"),
        ]

    def test_split(self):
        m = np.zeros((550, 620), bool)
        for x, y in [(10, 10), (350, 10), (180, 330)]:
            m[y : y + 200, x : x + 190] = True
        self.assertEqual(len(list(panels(m))), 3)

    def test_wf(self):
        self.assertEqual(interpret(self.items, 400, 400, 1)["feed"], 1)
        self.assertIsNone(interpret(self.items, 400, 400, 2))

    def test_labels(self):
        self.assertEqual(ids("Antenna-1-a and Antenna-1-b"), ["1-a", "1-b"])

    def test_table(self):
        pages = [
            dict(
                page=1,
                tables=[
                    dict(
                        rows=[
                            ["Parameter (mm)", "Antenna-1-a", "Antenna-1-b"],
                            ["Wf", "1", "2"],
                            ["Lp", "15", "23"],
                        ]
                    )
                ],
            )
        ]
        self.assertEqual([a[1] for a in stage_columns(pages, "Antenna-1-b")], [2, 23])

    def test_s11(self):
        p = dict(
            page=1, tables=[dict(rows=[["Stage", "S11"], ["Antenna-1-a", "-10 dB"]])]
        )
        self.assertFalse(list(stage_columns([p], "Antenna-1-a")))

    def test_context(self):
        self.assertEqual(
            parse_text([dict(text="feeding inset shifted by [0.82 mm] to the left")])[
                "offset"
            ],
            0.82,
        )

    def test_perimeter(self):
        s = interpret(self.items, 400, 400, 1)
        s.update(name="Antenna-1-b", caption="Fractal", factor=0.5)
        s["values"].extend([dict(role="Chi tiết", mm=n) for n in (3, 6)])
        d = dict(
            pages=[
                dict(
                    text="Fractal. Perimeter of the modified square patch = 4 × 2x = 8x."
                )
            ],
            geometry=dict(figures=[dict(stage=s)]),
            dimensions=dict(tables=[]),
        )
        self.assertEqual(details(d, 0)[-1]["mm"], 12)
