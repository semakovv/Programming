import datetime as dt

_next = 0

def _next_number_for_node():
    global _next
    _next += 1
    return _next

class Sensor():
    "detect noise"
    def __init__(self, number_flat = 0):
        self.id = _next_number_for_node()
        self.flat = number_flat
        self.set_hertz = 0
    def __str__(self):
        return f'sensor detected {self.set_hertz} hertz'
    def SetValue(self, hertz):
        self.set_hertz = hertz
    def GetValue(self):
        return self.set_hertz

class Hub():
    "monitoring noise"
    def __init__(self, number_flat = 0):
        self.id = _next_number_for_node()
        self.flat = number_flat
        self.set_hertz = 0
        self.max_hertz_day = 45
        self.max_hertz_night = 55
        self.quietly = "Тихо..."
        self.loudly = "Шумно!!!"
    def __str__(self):
        return f'hub got {self.set_hertz} hertz'
    def SetValue(self, hertz):
        self.set_hertz = hertz
    def GetValue(self):
        return self.set_hertz
    def Monitoring(self):
        if 7 <= dt.datetime.now().hour < 23:
            if self.set_hertz > self.max_hertz_day:
                return self.loudly
            else:
                return self.quietly
        else:
            if self.set_hertz > self.max_hertz_night:
                return self.loudly
            else:
                return self.quietly

class Actuator():
    "show noise"
    def __init__(self, number_flat = 0):
        self.id = _next_number_for_node()
        self.flat = number_flat
        self.warning = ""
    def __str__(self):
        return f'actuator print {self.warning} warning'
    def SetValue(self, warning):
        self.warning = warning
    def GetValue(self):
        return self.warning
    def PrintWarning(self):
        print(self.warning)


if __name__ == "__main__":
    Sensor_1 = Sensor(1)
    Sensor_1.SetValue(55)

    Hub_1 = Hub(1)
    Hub_1.SetValue(Sensor_1.GetValue())

    Actuator_1 = Actuator(1)
    Actuator_1.SetValue(Hub_1.Monitoring())
    Actuator_1.PrintWarning()






