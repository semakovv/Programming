_next = 0

def _next_number_for_node():
    global _next
    _next += 1
    return _next

class Sensor():
    "detect noise"
    def __init__(self, hertz = 45):
        self.hertz = hertz
        self.number = _next_number_for_node()
    def __str__(self):
        return f'detected {self.hertz} hertz'
    def SetValue(self, set_hertz):
        self.hertz = set_hertz

class Hub():
    "monitoring noise"
    max_hertz_day = 45
    max_hertz_night = 55
    def __init__(self, get_hertz = 45):
        self.get_hertz = get_hertz
    def __str__(self):
        return f'got {self.get_hertz} hertz'
    def GetValue(self):
        return self.get_hertz

class Actuator():
    "show noise"
    def __init__(self, out_hertz = 45):
        self.out_hertz = out_hertz
        self.quietly = "Тихо..."
        self.loudly = "Шумно!!!"
        self.number = _next_number_for_node()
    def __str__(self):
        if self.out_hertz > Hub.max_hertz_day:
            return loudly
        else:
            return quietly
    def PrintValue(self):
        print(self.out_hertz)

if __name__ == "__main__":
    Sensor1 = Sensor(55)
    Sensor1.SetValue(66)
    print(Sensor1.hertz)
    Hub1 = Hub(55)
    print(Hub1.GetValue())
    Actuator1 = Actuator(55)
    Actuator1.PrintValue()


