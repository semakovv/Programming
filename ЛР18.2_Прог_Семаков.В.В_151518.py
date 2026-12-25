import lr_eigthteen as lre
import unittest

class TestLab(unittest.TestCase):

    def setUp(self):
        self.sensor = lre.Sensor()
        self.hub = lre.Hub()
        self.actuator = lre.Actuator()

    def test_default_constructor(self):

        self.assertEqual(self.sensor.flat, 0)
        self.assertEqual(self.sensor.set_decibels, 0)

        self.assertEqual(self.hub.flat, 0)
        self.assertEqual(self.hub.set_decibels, 0)

        self.assertEqual(self.actuator.flat, 0)
        self.assertEqual(self.actuator.warning, "")

    def test_str(self):
        self.sensor.SetValue(55)
        self.assertEqual(str(self.sensor), "sensor detected 55 decibels")

        self.hub.SetValue(55)
        self.assertEqual(str(self.hub), "hub got 55 decibels")

        self.actuator.SetValue("Тихо...")
        self.assertEqual(str(self.actuator), "actuator print Тихо... warning")

    def test_ids(self):
            self.assertNotEqual(self.sensor.id, self.hub.id)
            self.assertNotEqual(self.hub.id, self.actuator.id)
            self.assertNotEqual(self.sensor.id, self.actuator.id)

    def test_ids_same_class(self):
        sensor_1 = lre.Sensor()
        sensor_2 = lre.Sensor()
        self.assertNotEqual(sensor_1.id, sensor_2.id)

if __name__ == '__main__':
    unittest.main()