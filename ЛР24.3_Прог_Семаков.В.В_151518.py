import lr_twenty_four as lrtf
import unittest

class TestLab(unittest.TestCase):

    def setUp(self):
        self.sensor = lrtf.Sensor()
        self.hub = lrtf.Hub()
        self.actuator = lrtf.Actuator()
        self.remote_hub = lrtf.RemoteHub()
        self.theme_hub = lrtf.ThemeHub()

    def test_default_constructor(self):

        self.assertEqual(self.sensor.flat.number_flat, 0)
        self.assertEqual(self.sensor.set, 0)

        self.assertEqual(self.hub.flat.number_flat, 0)
        self.assertEqual(self.hub.set, 0)

        self.assertEqual(self.actuator.flat.number_flat, 0)
        self.assertEqual(self.actuator.set, "")

    def test_str(self):
        self.sensor.SetValue(55)
        self.assertEqual(str(self.sensor), "sensor detected 55 decibels")

        self.hub.SetValue(55)
        self.assertEqual(str(self.hub), "hub got 55 decibels")

        self.actuator.SetValue("Тихо...")
        self.assertEqual(str(self.actuator), "actuator print Тихо... set")

    def test_ids(self):
        self.assertNotEqual(self.sensor.id, self.hub.id)
        self.assertNotEqual(self.hub.id, self.actuator.id)
        self.assertNotEqual(self.sensor.id, self.actuator.id)

    def test_ids_same_class(self):
        sensor_1 = lrtf.Sensor()
        sensor_2 = lrtf.Sensor()
        self.assertNotEqual(sensor_1.id, sensor_2.id)

    def test_destructor(self):
        sensor_1 = lrtf.Sensor(1)
        sensor_1.SetValue(55)
        del sensor_1
        with open('detect_log.txt', 'r') as f:
            content = f.read()
        self.assertIn('detected 55 decibels', content)

        hub_1 = lrtf.Hub(1)
        hub_1.SetValue(55)
        del hub_1
        with open('monitoring_log.txt', 'r') as f:
            content = f.read()
        self.assertIn('got 55 decibels', content)

        actuator_1 = lrtf.Actuator(1)
        actuator_1.SetValue("Тихо...")
        del actuator_1
        with open('out_log.txt', 'r', encoding="utf-8") as f:
            content = f.read()
        self.assertIn('print Тихо... set', content)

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
        lrtf.Sensor.Serialize(self.sensor)
        restored_sensor = lrtf.Sensor.Deserialize()
        self.assertEqual(restored_sensor.id, self.sensor.id)
        self.assertEqual(restored_sensor.flat.number_flat, self.sensor.flat.number_flat)
        self.assertEqual(restored_sensor.set, self.sensor.set)
        
        lrtf.Hub.Serialize(self.hub)
        restored_hub = lrtf.Hub.Deserialize()
        self.assertEqual(restored_hub.id, self.hub.id)
        self.assertEqual(restored_hub.flat.number_flat, self.hub.flat.number_flat)
        self.assertEqual(restored_hub.set, self.hub.set)

        lrtf.Actuator.Serialize(self.actuator)
        restored_actuator = lrtf.Actuator.Deserialize()
        self.assertEqual(restored_actuator.id, self.actuator.id)
        self.assertEqual(restored_actuator.flat.number_flat, self.actuator.flat.number_flat)
        self.assertEqual(restored_actuator.set, self.actuator.set)

    def test_descendants(self):
        self.remote_hub = lrtf.RemoteHub()
        self.remote_hub.SetValue(700)
        result = self.remote_hub.Monitoring()
        self.assertIn("700 decibels", result)
        self.remote_hub.CheckStatus()
        self.remote_hub.SetVolumeDay(1000)
        self.remote_hub.SetVolumeNight(500)
        self.remote_hub.Monitoring()
        self.assertEqual(self.remote_hub.max_decibels_day, 1000)
        self.assertEqual(self.remote_hub.max_decibels_night, 500)
        self.assertIsInstance(self.remote_hub, lrtf.Hub)

        self.theme_hub = lrtf.ThemeHub()
        self.theme_hub.SetValue(30)
        result = self.theme_hub.Monitoring()
        self.assertIn("30/", result)    
        self.theme_hub.CheckTheme()
        self.theme_hub.SetLoudlyTheme("ШУУУУМНО")
        self.theme_hub.SetQuietlyTheme("тихоооо")
        self.theme_hub.Monitoring()
        self.assertEqual(self.theme_hub.loudly, "ШУУУУМНО")
        self.assertEqual(self.theme_hub.quietly, "тихоооо")
        self.assertIsInstance(self.theme_hub, lrtf.Hub)

    def test_invalid_decidels(self):
        with self.assertRaises(lrtf.InvalidDecibelsError) as ctx:
            self.sensor.set = "55"
        self.assertEqual(ctx.exception.value, "55")

    def test_invalid_set(self):
        with self.assertRaises(lrtf.InvalidsetError) as ctx:
            self.actuator.set = 55
        self.assertEqual(ctx.exception.value, 55)

    def test_doc(self):
        self.assertIsNotNone(lrtf.Sensor.__doc__)
        self.assertIsNotNone(lrtf.Hub.__doc__)
        self.assertIsNotNone(lrtf.Actuator.__doc__)
        self.assertIsNotNone(lrtf.NoiseMonitoring.__doc__)
        self.assertIsNotNone(lrtf.RemoteHub.__doc__)
        self.assertIsNotNone(lrtf.ThemeHub.__doc__)
        self.assertIsNotNone(lrtf.InvalidDecibelsError.__doc__)
        self.assertIsNotNone(lrtf.InvalidsetError.__doc__)
        self.assertIsNotNone(lrtf.Sensor.SetValue.__doc__)
        self.assertIsNotNone(lrtf.Hub.Monitoring.__doc__)
        self.assertIsNotNone(lrtf.Actuator.PrintSet.__doc__)
        self.assertIsNotNone(lrtf.NoiseMonitoring.__del__.__doc__)
        self.assertIsNotNone(lrtf.RemoteHub.SetVolumeDay.__doc__)
        self.assertIsNotNone(lrtf.ThemeHub.SetQuietlyTheme.__doc__)
        self.assertIsNotNone(lrtf.InvalidDecibelsError.__str__.__doc__)
        self.assertIsNotNone(lrtf.InvalidsetError.__str__.__doc__)

    def test_adding(self):
        self.assertEqual(self.sensor + 100, self.sensor.set)
        self.assertEqual(self.sensor - 100, self.sensor.set)
        self.assertEqual(self.sensor * 100, self.sensor.set)
        self.assertEqual(self.sensor / 100, self.sensor.set)
        self.assertEqual(self.hub + 100, self.hub.set)
        self.assertEqual(self.hub - 100, self.hub.set)
        self.assertEqual(self.hub * 100, self.hub.set)
        self.assertEqual(self.hub / 100, self.hub.set)
        self.assertEqual(self.actuator + " 0_0", self.actuator.set)
        self.assertEqual(self.actuator * 5, self.actuator.set)

    def test_datebase(self):
        self.database = lrtf.NoiseDatebase()
        self.database.add_system(1, "Alex", 100)
        save = self.database
        self.assertIsNotNone(self.database.database)
        sensor_id = next(iter(self.database.database))
        self.database.change_decibels(sensor_id, 1000)
        self.assertEqual(self.database.database[sensor_id].set, 1000)
        hub_id = sensor_id + 1
        self.assertIsNotNone(self.database.get_statistic(hub_id))
        self.database.delete_system(sensor_id)
        self.assertNotEqual(self.database.database, save)

if __name__ == '__main__':
    unittest.main()