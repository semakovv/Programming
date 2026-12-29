from datetime import datetime as dt
import pickle
import types

_next = 0

def _next_number_for_node():
    global _next
    _next += 1
    return _next

class Time():
    def __init__(self, func):
        self.func = func
        self.__name__ = func.__name__

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return types.MethodType(self, instance)

    def __call__(self, *args, **kwargs):
        start = dt.now()
        result = self.func(*args, **kwargs)
        print((dt.now() - start).total_seconds(), "sec", self.__name__)
        return result
    
class Times():
    def __init__(self, func):
        self.func = func
        self.count = 0
        self.__name__ = func.__name__

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return types.MethodType(self, instance)

    def __call__(self, *args, **kwargs):
        self.count += 1
        result = self.func(*args, **kwargs)
        print(self.count, "called", self.__name__)
        return result

class Sensor():
    '''Class Sensor detect noise'''

    def __init__(self, number_flat = 0, owner_flat = None):
        '''Initialization function Class Sensor'''

        self.__id = _next_number_for_node()
        self.__flat = Flat(number_flat, owner_flat)
        self.__save = 0
        self.__set_decibels = 0
        self.__operation = "detected"
        self.__when = dt.today()
        self.__queue = []

    def __del__(self):
        '''Saving function condition entity Class Sensor'''

        with open('detect_log.txt', 'a') as f:
            f.write(f'when {self.when}: {self.operation} {self.set_decibels} decibels\n')

    def __str__(self):
        '''Describes function Class Sensor'''

        return f'sensor detected {self.set_decibels} decibels'

    def __add__(self, value):
        '''Decibels adding function in Class Sensor'''
        
        self.set_decibels += value
        return self.set_decibels
    
    def __sub__(self, value):
        '''Decibels subtracting function in Class Sensor'''

        self.set_decibels -= value
        return self.set_decibels

    def __mul__(self, value):
        '''Decibels multiply function in Class Sensor'''

        self.set_decibels *= value
        return self.set_decibels

    def __truediv__(self, value):
        '''Decibels separating function in Class Sensor'''

        self.set_decibels /= value
        return self.set_decibels

    @property
    def id(self):
        return self.__id
    
    @property
    def flat(self):
        return self.__flat

    @property
    def save(self):
        return self.__save

    @save.setter
    def save(self, value):
        if not (isinstance(value, int) or isinstance(value, float)):
            raise InvalidDecibelsError(value)
        else:
            self.__save = value

    @property
    def set_decibels(self):
        return self.__set_decibels
    
    @set_decibels.setter
    def set_decibels(self, value):
        if not (isinstance(value, int) or isinstance(value, float)):
            raise InvalidDecibelsError(value)
        else:
            self.__set_decibels = value
    
    @property
    def operation(self):
        return self.__operation

    @property
    def when(self):
        return self.__when

    @property
    def queue(self):
        return self.__queue

    @Time
    @Times
    def SetValue(self, decibels):
        '''Setting function for Class Sensor'''

        self.save = self.set_decibels
        self.set_decibels = decibels
        self.queue.append(NoiseMonitoring(self.save, decibels, self.operation))
        

    def GetValue(self):
        '''Getting function for Class Sensor'''

        return self.set_decibels
    
    def GetTransaction(self):
        '''Transaction getting function for Class Sensor'''

        for item in self.queue:
            print(f'when {item.when}: {item.operation} {item.new_value}, was {item.old_value} decibels')

    @staticmethod
    def Serialize(sensor):
        '''Serializing function entity Class Sensor'''

        with open('sensors.pkl', 'wb') as f:
            pickle.dump(sensor, f)

    @staticmethod
    def Deserialize():
        '''Deserializing function entity Class Sensor'''

        with open('sensors.pkl', 'rb') as f:
            sensor = pickle.load(f)
        return sensor

class Hub():
    '''Class Hub monitoring noise'''

    def __init__(self, number_flat = 0, owner_flat = None):
        '''Initialization function Class Hub'''

        self.__id = _next_number_for_node()
        self.__flat = Flat(number_flat, owner_flat)
        self.__save = 0
        self.__set_decibels = 0
        self.__operation = "got"
        self.__max_decibels_day = 40
        self.__max_decibels_night = 30
        self.__quietly = "Тихо..."
        self.__loudly = "Шумно!!!"
        self.__quiet_hours = 0
        self.__loud_hours = 0
        self.__when = dt.today()
        self.__queue = []

    def __del__(self):
        '''Saving function condition entity Class Hub'''

        with open('monitoring_log.txt', 'a') as f:
            f.write(f'when {self.when}: {self.operation} {self.set_decibels} decibels\n')

    def __str__(self):
        '''Describes function Class Hub'''

        return f'hub got {self.set_decibels} decibels'

    def __add__(self, value):
        '''Decibels adding function in Class Hub'''

        self.set_decibels += value
        return self.set_decibels
    
    def __sub__(self, value):
        '''Decibels subtracting function in Class Hub'''
        self.set_decibels -= value
        return self.set_decibels

    def __mul__(self, value):
        '''Decibels multiply function in Class Hub'''
        self.set_decibels *= value
        return self.set_decibels

    def __truediv__(self, value):
        '''Decibels separating function in Class Hub'''
        self.set_decibels /= value
        return self.set_decibels

    @property
    def id(self):
        return self.__id
    
    @property
    def flat(self):
        return self.__flat

    @property
    def save(self):
        return self.__save

    @save.setter
    def save(self, value):
        if not (isinstance(value, int) or isinstance(value, float)):
            raise InvalidDecibelsError(value)
        else:
            self.__save = value

    @property
    def set_decibels(self):
        return self.__set_decibels
    
    @set_decibels.setter
    def set_decibels(self, value):
        if not (isinstance(value, int) or isinstance(value, float)):
            raise InvalidDecibelsError(value)
        else:
            self.__set_decibels = value
    
    @property
    def operation(self):
        return self.__operation

    @property
    def max_decibels_day(self):
        return self.__max_decibels_day

    @max_decibels_day.setter
    def max_decibels_day(self, value):
        if not (isinstance(value, int) or isinstance(value, float)):
            raise TypeError('maximum decibels on day is integer value')
        else:
            self.__max_decibels_day = value

    @property
    def max_decibels_night(self):
        return self.__max_decibels_night

    @max_decibels_night.setter
    def max_decibels_night(self, value):
        if not (isinstance(value, int) or isinstance(value, float)):
            raise TypeError('maximum decibels on night is integer value')
        else:
            self.__max_decibels_night = value
        
    @property
    def quietly(self):
        return self.__quietly

    @quietly.setter
    def quietly(self, value):
        if not isinstance(value, str):
            raise TypeError('quietly warning is string value')
        else:
            self.__quietly = value

    @property
    def loudly(self):
        return self.__loudly

    @loudly.setter
    def loudly(self, value):
        if not isinstance(value, str):
            raise TypeError('loudly warning is string value')
        else:
            self.__loudly = value

    @property
    def quiet_hours(self):
        return self.__quiet_hours

    @quiet_hours.setter
    def quiet_hours(self, value):
        if not (isinstance(value, int) or isinstance(value, float)):
            raise TypeError('quiet hours is integer value')
        else:
            self.__quiet_hours = value

    @property
    def loud_hours(self):
        return self.__loud_hours

    @loud_hours.setter
    def loud_hours(self, value):
        if not (isinstance(value, int) or isinstance(value, float)):
            raise TypeError('loud hours is integer value')
        else:
            self.__loud_hours = value

    @property
    def when(self):
        return self.__when

    @property
    def queue(self):
        return self.__queue
    
    def SetValue(self, decibels):
        '''Setting function for Class Hub'''

        self.save = self.set_decibels
        self.set_decibels = decibels
        self.queue.append(NoiseMonitoring(self.save, decibels, self.operation))

    def GetValue(self):
        '''Getting function for Class Hub'''

        return self.set_decibels

    @Time
    @Times
    def Monitoring(self):
        '''Monitoring noise function for Class Hub'''

        if 7 <= dt.now().hour < 23:
            if self.set_decibels > self.max_decibels_day:
                self.loud_hours += 1
                return self.loudly
            else:
                self.quiet_hours += 1
                return self.quietly
        else:
            if self.set_decibels > self.max_decibels_night:
                self.loud_hours += 1
                return self.loudly
            else:
                self.quiet_hours += 1
                return self.quietly
            
    def Stats(self):
        '''Saving noise stats function for Class Hub'''

        return {"quiet": self.quiet_hours, "loud": self.loud_hours}
            
    def GetTransaction(self):
        '''Transaction getting function for Class Hub'''

        for item in self.queue:
            print(f'when {item.when}: {item.operation} {item.new_value} decibels, was {item.old_value} decibels')
    
    @staticmethod
    def Serialize(hub):
        '''Serializing function entity Class Hub'''
        with open('hubs.pkl', 'wb') as f:
            pickle.dump(hub, f)

    @staticmethod
    def Deserialize():
        '''Deserializing function entity Class Hub'''
        with open('hubs.pkl', 'rb') as f:
            hub = pickle.load(f)
        return hub

class Actuator():
    '''Class Actuator show noise'''

    def __init__(self, number_flat = 0, owner_flat = None):
        '''Initialization function Class Actuator'''

        self.__id = _next_number_for_node()
        self.__flat = Flat(number_flat, owner_flat)
        self.__operation = "print"
        self.__save = ""
        self.__warning = ""
        self.__when = dt.today()
        self.__queue = []

    def __del__(self):
        '''Saving function condition entity Class Actuator'''

        with open('out_log.txt', 'a', encoding="utf-8") as f:
            f.write(f'when {self.when}: {self.operation} {self.warning} warning\n')

    def __str__(self):
        '''Describes function Class Actuator'''

        return f'actuator print {self.warning} warning'

    def __add__(self, value):
        '''Event adding function Class Actuator'''

        self.warning += value
        return self.warning

    def __mul__(self, value):
        '''Event multiply function Class Actuator'''
    
        self.warning *= value
        return self.warning

    @property
    def id(self):
        return self.__id
    
    @property
    def flat(self):
        return self.__flat

    @property
    def save(self):
        return self.__save


    @save.setter
    def save(self, value):
        if not isinstance(value, str):
            raise InvalidWarningError(value)
        else:
            self.__save = value

    @property
    def warning(self):
        return self.__warning
    
    @warning.setter
    def warning(self, value):
        if not isinstance(value, str):
            raise InvalidWarningError(value)
        else:
            self.__warning = value
    
    @property
    def operation(self):
        return self.__operation

    @property
    def when(self):
        return self.__when

    @property
    def queue(self):
        return self.__queue

    def SetValue(self, warning):
        '''Setting function for Class Actuator'''

        self.save = self.warning
        self.warning = warning
        self.queue.append(NoiseMonitoring(self.save, warning, self.operation))

    def GetValue(self):
        '''Getting function for Class Actuator'''

        return self.warning

    @Times
    @Time
    def PrintWarning(self):
        '''Event printing function'''
        print(self.warning)

    def GetTransaction(self):
        '''Transaction getting function for Class Actuator'''

        for item in self.queue:
            print(f'when {item.when}: {item.operation} {item.new_value}, was {item.old_value} warning')

    @staticmethod
    def Serialize(actuator):
        '''Serializing function condition entity Class Actuator'''

        with open('actuators.pkl', 'wb') as f:
            pickle.dump(actuator, f)

    @staticmethod
    def Deserialize():
        '''Deserializing function condition entity Class Actuator'''

        with open('actuators.pkl', 'rb') as f:
            actuator = pickle.load(f)
        return actuator

class NoiseMonitoring():
    '''Class NoiseMonitoring logging noise'''

    def __init__(self, old_value, new_value, operation):
        '''Initialization function Class NoiseMonitoring'''

        self.when = dt.today()
        self.old_value = old_value
        self.new_value = new_value
        self.operation = operation

    def __del__(self):
        '''Saving function condition entity Class NoiseMonitoring'''

        with open('log.txt', 'a', encoding="utf-8") as f:
            f.write(f'when {self.when} : {self.operation} {self.old_value} old value and {self.new_value} new value\n')

    def __str__(self):
        '''Describes function Class NoiseMonitoring'''

        return f'monitor log {self.new_value} value'

    @staticmethod
    def Serialize(monitor):
        with open('NoiseMonitoring.pkl', 'wb') as f:
            pickle.dump(monitor, f)

    @staticmethod
    def Deserialize():
        with open('NoiseMonitoring.pkl', 'rb') as f:
            monitor = pickle.load(f)
        return monitor

class RemoteHub(Hub):
    '''Class RemoteHub inherits Class Hub'''

    def __init__(self):
        '''Initialization function Class RemoteHub'''
        super().__init__()
        self.status = ("off", "on")

    def CheckStatus(self):
        '''Cheking status function for Class RemoteHub'''

        if self.set_decibels == 0:
            print(self.status[0])
        else:
            print(self.status[1])

    def SetVolumeDay(self, volume):
        '''Setting maximum decibels value on day function for Class RemoteHub'''

        self.max_decibels_day = volume

    def SetVolumeNight(self, volume):
        '''Setting maximum decibels value on night function for Class RemoteHub'''

        self.max_decibels_night = volume

    def SetValue(self, decibels):
        '''Setting decibels function for Class RemoteHub'''

        self.set_decibels = decibels

    def Monitoring(self):
        '''Monitoring noise function for Class RemoteHub'''

        if 7 <= dt.now().hour < 23:
            if self.set_decibels > self.max_decibels_day:
                return f"{self.loudly} - {self.set_decibels} decibels"
            else:
                return f"{self.quietly} - {self.set_decibels} decibels"
        else:
            if self.set_decibels > self.max_decibels_night:
                return f"{self.loudly} - {self.set_decibels} decibels"
            else:
                return f"{self.quietly} - {self.set_decibels} decibels"

class ThemeHub(Hub):
    '''Class ThemeHub inherits Class Hub'''

    def __init__(self):
        '''Initialization function Class ThemeHub'''

        super().__init__()
        self.theme = ("classic", "custom")

    def CheckTheme(self):
        '''Cheking theme function for Class ThemeHub'''

        if self.loudly == "Шумно!!!" and self.quietly == "Тихо...":
            print(self.theme[0])
        else:
            print(self.theme[1])

    def SetLoudlyTheme(self, theme):
        '''Setting loudly theme function for Class ThemeHub'''

        self.loudly = theme

    def SetQuietlyTheme(self, theme):
        '''Setting quietly theme function for Class ThemeHub'''
        self.quietly = theme

    def SetValue(self, decibels):
        '''Setting decibels function for Class ThemeHub'''

        self.set_decibels = decibels

    def Monitoring(self):
        '''Monitoring noise function for Class ThemeHub'''

        if 7 <= dt.now().hour < 23:
            if self.set_decibels > self.max_decibels_day:
                return f"{self.loudly} - {self.set_decibels}/{self.max_decibels_day} decibels"
            else:
                return f"{self.quietly} - {self.set_decibels}/{self.max_decibels_day} decibels"
        else:
            if self.set_decibels > self.max_decibels_night:
                return f"{self.loudly} - {self.set_decibels}/{self.max_decibels_night} decibels"
            else:
                return f"{self.quietly} - {self.set_decibels}/{self.max_decibels_night} decibels"

class InvalidDecibelsError(Exception):
    '''Class InvalidDecibelsError inherits Exception'''

    def __init__(self, value):
        '''Initialization function Class InvalidDecibelsError'''

        self.value = value

    def __str__(self):
        '''Describes function Class InvalidDecibelsError'''

        return f'invalid decibels {self.value}'

class InvalidWarningError(Exception):
    '''Class InvalidWarningError inherits Exception'''

    def __init__(self, value):
        '''Initialization function Class InvalidWarningError'''
        self.value = value
    def __str__(self):
        '''Describes function Class InvalidWarningError'''

        return f'invalid warning {self.value}'

class Flat():
    def __init__(self, number_flat = 0, owner_flat = None):
        self.number_flat = number_flat
        self.owner_flat = owner_flat


if __name__ == "__main__":
    Sensor_1 = Sensor(1)
    Sensor_1.SetValue(55)
    Sensor_1.GetTransaction()
    Sensor.Serialize(Sensor_1)
    print(Sensor.Deserialize())

    Hub_1 = Hub(1)
    Hub_1.SetValue(Sensor_1.GetValue())
    Hub_1.GetTransaction()
    Hub.Serialize(Hub_1)
    print(Hub.Deserialize())

    Actuator_1 = Actuator(1)
    Actuator_1.SetValue(Hub_1.Monitoring())
    Actuator_1.PrintWarning()
    Actuator_1.GetTransaction()
    Actuator.Serialize(Actuator_1)
    print(Actuator.Deserialize())

    RemoteHub_1 = RemoteHub()
    RemoteHub_1.SetVolumeDay(100)
    RemoteHub_1.SetVolumeNight(50)
    RemoteHub_1.SetValue(70)
    print(RemoteHub_1.Monitoring())

    ThemeHub_1 = ThemeHub()
    ThemeHub_1.SetLoudlyTheme("ШУМНО")
    ThemeHub_1.SetQuietlyTheme("тихо")
    ThemeHub_1.SetValue(70)
    print(ThemeHub_1.Monitoring())






