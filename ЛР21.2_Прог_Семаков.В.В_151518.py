import lr_twenty_one as lrt0
import unittest

class TestLab(unittest.TestCase):

    def setUp(self):
        self.sensor = lrt0.Sensor()
        self.hub = lrt0.Hub()
        self.actuator = lrt0.Actuator()
        self.remote_hub = lrt0.RemoteHub()
        self.theme_hub = lrt0.ThemeHub()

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
        sensor_1 = lrt0.Sensor()
        sensor_2 = lrt0.Sensor()
        self.assertNotEqual(sensor_1.id, sensor_2.id)

    def test_destructor(self):
        sensor_1 = lrt0.Sensor(1)
        sensor_1.SetValue(55)
        del sensor_1
        with open('detect_log.txt', 'r') as f:
            content = f.read()
        self.assertIn('detected 55 decibels', content)

        hub_1 = lrt0.Hub(1)
        hub_1.SetValue(55)
        del hub_1
        with open('monitoring_log.txt', 'r') as f:
            content = f.read()
        self.assertIn('got 55 decibels', content)

        actuator_1 = lrt0.Actuator(1)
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
        lrt0.Sensor.Serialize(self.sensor)
        restored_sensor = lrt0.Sensor.Deserialize()
        self.assertEqual(restored_sensor.id, self.sensor.id)
        self.assertEqual(restored_sensor.flat, self.sensor.flat)
        self.assertEqual(restored_sensor.set_decibels, self.sensor.set_decibels)
        
        lrt0.Hub.Serialize(self.hub)
        restored_hub = lrt0.Hub.Deserialize()
        self.assertEqual(restored_hub.id, self.hub.id)
        self.assertEqual(restored_hub.flat, self.hub.flat)
        self.assertEqual(restored_hub.set_decibels, self.hub.set_decibels)

        lrt0.Actuator.Serialize(self.actuator)
        restored_actuator = lrt0.Actuator.Deserialize()
        self.assertEqual(restored_actuator.id, self.actuator.id)
        self.assertEqual(restored_actuator.flat, self.actuator.flat)
        self.assertEqual(restored_actuator.warning, self.actuator.warning)

    def test_descendants(self):
        self.remote_hub = lrt0.RemoteHub()
        self.remote_hub.SetValue(700)
        result = self.remote_hub.Monitoring()
        self.assertIn("700 decibels", result)
        self.remote_hub.CheckStatus()
        self.remote_hub.SetVolumeDay(1000)
        self.remote_hub.SetVolumeNight(500)
        self.remote_hub.Monitoring()
        self.assertEqual(self.remote_hub.max_decibels_day, 1000)
        self.assertEqual(self.remote_hub.max_decibels_night, 500)
        self.assertIsInstance(self.remote_hub, lrt0.Hub)

        self.theme_hub = lrt0.ThemeHub()
        self.theme_hub.SetValue(30)
        result = self.theme_hub.Monitoring()
        self.assertIn("30/", result)    
        self.theme_hub.CheckTheme()
        self.theme_hub.SetLoudlyTheme("ШУУУУМНО")
        self.theme_hub.SetQuietlyTheme("тихоооо")
        self.theme_hub.Monitoring()
        self.assertEqual(self.theme_hub.loudly, "ШУУУУМНО")
        self.assertEqual(self.theme_hub.quietly, "тихоооо")
        self.assertIsInstance(self.theme_hub, lrt0.Hub)

    def test_invalid_decibels(self):
        with self.assertRaises(self.sensor) as ctx:
            self.sensor.set_decibels = "ok"
        self.assertEqual(ctx.exception.value, "ok")

if __name__ == '__main__':
    unittest.main()