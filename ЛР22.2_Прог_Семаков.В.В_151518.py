import lr_twenty_two as lrtt
import unittest

class TestLab(unittest.TestCase):

    def setUp(self):
        self.sensor = lrtt.Sensor()
        self.hub = lrtt.Hub()
        self.actuator = lrtt.Actuator()
        self.remote_hub = lrtt.RemoteHub()
        self.theme_hub = lrtt.ThemeHub()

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
        sensor_1 = lrtt.Sensor()
        sensor_2 = lrtt.Sensor()
        self.assertNotEqual(sensor_1.id, sensor_2.id)

    def test_destructor(self):
        sensor_1 = lrtt.Sensor(1)
        sensor_1.SetValue(55)
        del sensor_1
        with open('detect_log.txt', 'r') as f:
            content = f.read()
        self.assertIn('detected 55 decibels', content)

        hub_1 = lrtt.Hub(1)
        hub_1.SetValue(55)
        del hub_1
        with open('monitoring_log.txt', 'r') as f:
            content = f.read()
        self.assertIn('got 55 decibels', content)

        actuator_1 = lrtt.Actuator(1)
        actuator_1.SetValue("Тихо...")
        del actuator_1
        with open('out_log.txt', 'r', encoding="utf-8") as f:
            content = f.read()
        self.assertIn('print Тихо... warning', content)

    def test_monitoring(self):
        self.sensor.SetValue(55)
        self.assertEqual(len(self.sensor.queue), 1)
        monitor = self.sensor.queue[-1]
        self.assertEqual(monitor.old_value, 0)
        self.assertEqual(monitor.new_value, 55)
        self.sensor.GetTransaction()

        self.hub.SetValue(55)
        self.assertEqual(len(self.hub.queue), 1)
        monitor = self.hub.queue[-1]
        self.assertEqual(monitor.old_value, 0)
        self.assertEqual(monitor.new_value, 55)
        self.hub.GetTransaction()

        self.actuator.SetValue("Тихо...")
        self.assertEqual(len(self.actuator.queue), 1)
        monitor = self.actuator.queue[-1]
        self.assertEqual(monitor.old_value, "")
        self.assertEqual(monitor.new_value, "Тихо...")
        self.actuator.GetTransaction()

    def test_serialize(self):
        lrtt.Sensor.Serialize(self.sensor)
        restored_sensor = lrtt.Sensor.Deserialize()
        self.assertEqual(restored_sensor.id, self.sensor.id)
        self.assertEqual(restored_sensor.flat, self.sensor.flat)
        self.assertEqual(restored_sensor.set_decibels, self.sensor.set_decibels)
        
        lrtt.Hub.Serialize(self.hub)
        restored_hub = lrtt.Hub.Deserialize()
        self.assertEqual(restored_hub.id, self.hub.id)
        self.assertEqual(restored_hub.flat, self.hub.flat)
        self.assertEqual(restored_hub.set_decibels, self.hub.set_decibels)

        lrtt.Actuator.Serialize(self.actuator)
        restored_actuator = lrtt.Actuator.Deserialize()
        self.assertEqual(restored_actuator.id, self.actuator.id)
        self.assertEqual(restored_actuator.flat, self.actuator.flat)
        self.assertEqual(restored_actuator.warning, self.actuator.warning)

    def test_descendants(self):
        self.remote_hub = lrtt.RemoteHub()
        self.remote_hub.SetValue(700)
        result = self.remote_hub.Monitoring()
        self.assertIn("700 decibels", result)
        self.remote_hub.CheckStatus()
        self.remote_hub.SetVolumeDay(1000)
        self.remote_hub.SetVolumeNight(500)
        self.remote_hub.Monitoring()
        self.assertEqual(self.remote_hub.max_decibels_day, 1000)
        self.assertEqual(self.remote_hub.max_decibels_night, 500)
        self.assertIsInstance(self.remote_hub, lrtt.Hub)

        self.theme_hub = lrtt.ThemeHub()
        self.theme_hub.SetValue(30)
        result = self.theme_hub.Monitoring()
        self.assertIn("30/", result)    
        self.theme_hub.CheckTheme()
        self.theme_hub.SetLoudlyTheme("ШУУУУМНО")
        self.theme_hub.SetQuietlyTheme("тихоооо")
        self.theme_hub.Monitoring()
        self.assertEqual(self.theme_hub.loudly, "ШУУУУМНО")
        self.assertEqual(self.theme_hub.quietly, "тихоооо")
        self.assertIsInstance(self.theme_hub, lrtt.Hub)

    def test_invalid_decidels(self):
        with self.assertRaises(lrtt.InvalidDecibelsError) as ctx:
            self.sensor.set_decibels = "55"
        self.assertEqual(ctx.exception.value, "55")

    def test_invalid_warning(self):
        with self.assertRaises(lrtt.InvalidWarningError) as ctx:
            self.actuator.warning = 55
        self.assertEqual(ctx.exception.value, 55)

    def test_doc(self):
        self.assertIsNotNone(lrtt.Sensor.__doc__)
        self.assertIsNotNone(lrtt.Hub.__doc__)
        self.assertIsNotNone(lrtt.Actuator.__doc__)
        self.assertIsNotNone(lrtt.NoiseMonitoring.__doc__)
        self.assertIsNotNone(lrtt.RemoteHub.__doc__)
        self.assertIsNotNone(lrtt.ThemeHub.__doc__)
        self.assertIsNotNone(lrtt.InvalidDecibelsError.__doc__)
        self.assertIsNotNone(lrtt.InvalidWarningError.__doc__)
        self.assertIsNotNone(lrtt.Sensor.SetValue.__doc__)
        self.assertIsNotNone(lrtt.Hub.Monitoring.__doc__)
        self.assertIsNotNone(lrtt.Actuator.PrintWarning.__doc__)
        self.assertIsNotNone(lrtt.NoiseMonitoring.__del__.__doc__)
        self.assertIsNotNone(lrtt.RemoteHub.SetVolumeDay.__doc__)
        self.assertIsNotNone(lrtt.ThemeHub.SetQuietlyTheme.__doc__)
        self.assertIsNotNone(lrtt.InvalidDecibelsError.__str__.__doc__)
        self.assertIsNotNone(lrtt.InvalidWarningError.__str__.__doc__)

    def test_adding(self):
        self.assertEqual(self.sensor + 100, self.sensor.set_decibels)
        self.assertEqual(self.sensor - 100, self.sensor.set_decibels)
        self.assertEqual(self.sensor * 100, self.sensor.set_decibels)
        self.assertEqual(self.sensor / 100, self.sensor.set_decibels)
        self.assertEqual(self.hub + 100, self.hub.set_decibels)
        self.assertEqual(self.hub - 100, self.hub.set_decibels)
        self.assertEqual(self.hub * 100, self.hub.set_decibels)
        self.assertEqual(self.hub / 100, self.hub.set_decibels)
        self.assertEqual(self.actuator + " 0_0", self.actuator.warning)
        self.assertEqual(self.actuator * 5, self.actuator.warning)

if __name__ == '__main__':
    unittest.main()