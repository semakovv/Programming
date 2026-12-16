import lr_eigthteen as lre
import unittest
class TestLab(unittest.TestCase):

    def set_to_sensor(self):
        lre.Sensor.SetValue(100)

    def get_to_hub(self):
        lre.Hub.GetValue(100)

    def print_on_actuator(self):
        lre.Actuator.PrintValue()