import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"examples"))
from geometry import homography,map_point,note_at

class GeometryTest(unittest.TestCase):
    def test_corners(self):
        corners=((100,100),(500,80),(520,300),(80,320))
        H=homography(corners)
        for point,expected in zip(corners,((0,0),(1,0),(1,1),(0,1))):
            for a,b in zip(map_point(H,*point),expected): self.assertAlmostEqual(a,b,places=7)
    def test_keys(self):
        self.assertEqual(note_at(0,.8),60)
        self.assertEqual(note_at(.125,.2),61)
        self.assertEqual(note_at(.125,.8),62)
        self.assertEqual(note_at(.999,.8),72)
        self.assertIsNone(note_at(1,.2))
    def test_degenerate(self):
        with self.assertRaises(ValueError): homography(((0,0),)*4)

if __name__=="__main__": unittest.main()
