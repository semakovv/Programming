import datetime as dt

class Sensor():
    "detect noise"
    def __init__(self, number_flat):
        self.flat = number_flat
        self.set_decibels = 0
    def SetValue(self, decibels):
        self.set_decibels = decibels
    def GetValue(self):
        return self.set_decibels

class Hub():
    "monitoring noise"
    def __init__(self, number_flat):
        self.flat = number_flat
        self.set_decibels = 0
        self.max_decibels_day = 40
        self.max_decibels_night = 30
        self.quietly = "Тихо..."
        self.loudly = "Шумно!!!"
    def SetValue(self, decibels):
        self.set_decibels = decibels
    def GetValue(self):
        return self.set_decibels
    def Monitoring(self):
        if 7 <= dt.datetime.now().hour < 23:
            if self.set_decibels > self.max_decibels_day:
                return self.loudly
            else:
                return self.quietly
        else:
            if self.set_decibels > self.max_decibels_night:
                return self.loudly
            else:
                return self.quietly

class Actuator():
    "show noise"
    def __init__(self, number_flat):
        self.flat = number_flat
        self.warning = ""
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



