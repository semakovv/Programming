import lr_eigthteen as lre
import unittest

class TestLab(unittest.TestCase):
    def setUp(self):
        self.sensor = lre.Sensor(1)

    def test_default_constructor(self):
        s = lre.Sensor()                 # нужен default в __init__
        self.assertEqual(s.set_hertz, 0)

    def test_str_sensor(self):
        self.sensor.SetValue(55)
        self.assertEqual(str(self.sensor), "detected 55 hertz")

    def test_ids_unique(self):
        a = lre.Sensor(1)
        b = lre.Sensor(2)
        self.assertNotEqual(a.id, b.id)