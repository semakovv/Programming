class Sensor():
    def __init__(self, value):
        self.value = value
    def SetValue(self, set_value):
        self.value = set_value

class Hub():
    def __init__(self, value):
        self.value = value
    def GetValue(self):
        return self.value

class Actuator():
    def __init__(self, value):
        self.value = value
    def PrintValue(self):
        print(self.value)

if __name__ == "__main__":
    Sensor1 = Sensor(55)
    Sensor1.SetValue(66)
    print(Sensor1.value)

if __name__ == "__main__":
    Hub1 = Hub(55)
    print(Hub1.GetValue())

if __name__ == "__main__":
    Actuator1 = Actuator(55)
    Actuator1.PrintValue()


