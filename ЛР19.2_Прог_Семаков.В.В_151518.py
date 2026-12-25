import lr_nineteen as lrn
import unittest

class TestLab(unittest.TestCase):

    def setUp(self):
        self.sensor = lrn.Sensor()
        self.hub = lrn.Hub()
        self.actuator = lrn.Actuator()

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
        sensor_1 = lrn.Sensor()
        sensor_2 = lrn.Sensor()
        self.assertNotEqual(sensor_1.id, sensor_2.id)

    def test_destructor(self):
        sensor_1 = lrn.Sensor(1)
        sensor_1.SetValue(55)
        del sensor_1
        with open('detect_log.txt', 'r') as f:
            content = f.read()
        self.assertIn('detected 55 decibels', content)

        hub_1 = lrn.Hub(1)
        hub_1.SetValue(55)
        del hub_1
        with open('monitoring_log.txt', 'r') as f:
            content = f.read()
        self.assertIn('got 55 decibels', content)

        actuator_1 = lrn.Actuator(1)
        actuator_1.SetValue("Тихо...")
        del actuator_1
        with open('out_log.txt', 'r', encoding="utf-8") as f:
            content = f.read()
        self.assertIn('print Тихо... warning', content)

    def test_monitoring(self):
        self.sensor.SetValue(55)
        self.assertEqual(len(self.sensor.queue), 1)
        monitor = self.sensor.queue[0]
        self.assertEqual(monitor.old_value, 0)
        self.assertEqual(monitor.new_value, 55)
        self.sensor.GetTransaction()
        self.assertEqual(self.sensor.queue, [])

        self.hub.SetValue(55)
        self.assertEqual(len(self.hub.queue), 1)
        monitor = self.hub.queue[0]
        self.assertEqual(monitor.old_value, 0)
        self.assertEqual(monitor.new_value, 55)
        self.hub.GetTransaction()
        self.assertEqual(self.hub.queue, [])

        self.actuator.SetValue("Тихо...")
        self.assertEqual(len(self.actuator.queue), 1)
        monitor = self.actuator.queue[0]
        self.assertEqual(monitor.old_value, "")
        self.assertEqual(monitor.new_value, "Тихо...")
        self.actuator.GetTransaction()
        self.assertEqual(self.actuator.queue, [])

    def test_serialize(self):
        lrn.Sensor.Serialize(self.sensor)
        restored_sensor = lrn.Sensor.Deserialize()
        self.assertEqual(restored_sensor.id, self.sensor.id)
        self.assertEqual(restored_sensor.flat, self.sensor.flat)
        self.assertEqual(restored_sensor.set_decibels, self.sensor.set_decibels)
        
        lrn.Hub.Serialize(self.hub)
        restored_hub = lrn.Hub.Deserialize()
        self.assertEqual(restored_hub.id, self.hub.id)
        self.assertEqual(restored_hub.flat, self.hub.flat)
        self.assertEqual(restored_hub.set_decibels, self.hub.set_decibels)

        lrn.Actuator.Serialize(self.actuator)
        restored_actuator = lrn.Actuator.Deserialize()
        self.assertEqual(restored_actuator.id, self.actuator.id)
        self.assertEqual(restored_actuator.flat, self.actuator.flat)
        self.assertEqual(restored_actuator.warning, self.actuator.warning)

if __name__ == '__main__':
    unittest.main()