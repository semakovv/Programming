from datetime import datetime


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
        self.when = datetime.today()

    def __str__(self):
        return f'detected {self.hertz} hertz'
    
    def __del__(self):
        with open('detect_history.txt', 'w') as f:
            f.write(f'when {self.when} : detected {self.hertz} hertz\n')
        f.closed
    
    def SetValue(self, set_hertz):
        self.hertz = set_hertz

class Hub():
    "monitoring noise"

    max_hertz_day = 45
    max_hertz_night = 55

    def __init__(self, get_hertz = 45):
        self.get_hertz = get_hertz
        self.when = datetime.today()
        self.queue = []

    def __str__(self):
        return f'got {self.get_hertz} hertz'

    def __del__(self):
        with open('got_history.txt', 'w') as f:
            f.write(f'when {self.when} : got {self.get_hertz} hertz\n')
        f.closed

    def GetValue(self):
        self.queue.append(Actuator(self.get_hertz))
        return self.get_hertz

    def GetValues(self):
        for i in range(len(self.queue)):
            item = self.queue.pop(0)
            print(f'when {item.when} : amount {item.warning}')

class Actuator():
    "show noise"

    def __init__(self, out_hertz = 45):
        self.out_hertz = out_hertz
        self.quietly = "Тихо..."
        self.loudly = "Шумно!!!"
        self.number = _next_number_for_node()
        self.warning = ""
        self.when = datetime.today()

    def __str__(self):
        if self.out_hertz > Hub.max_hertz_day:
            self.warning = self.loudly
            return self.warning
        else:
            self.warning = self.quietly
            return self.warning
        
    def __del__(self):
        with open('warning_history.txt', 'w') as f:
            f.write(f'when {self.when} : warning {self.warning} \n')
        f.closed

    def PrintValue(self):
        print(self.out_hertz)

# if __name__ == "__main__":
#     Sensor1 = Sensor(55)
#     Sensor1.SetValue(66)
#     print(Sensor1.hertz)
#     Hub1 = Hub(55)
#     print(Hub1.GetValue())
#     Actuator1 = Actuator(55)
#     Actuator1.PrintValue()



Sensor_1 = Sensor(55)
Sensor_1.SetValue(66)
print(Sensor_1.hertz)
Hub_1 = Hub(55)
print(Hub_1.GetValue())
Actuator_1 = Actuator(55)
Actuator_1.PrintValue()
