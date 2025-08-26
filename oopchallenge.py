class appliance:
    def __init__(self , name , status):
        self.name = name
        self.status = status

    def turn_on(self):
        self.status = "ON"
        print(self.name, "is now", self.status)

    def turn_off(self):
        self.status = "OFF"
        print(self.name, "is now", self.status)

    def __str__(self):
        return f"Appliance Name: {self.name}, Status: {self.status}"
    

class light(appliance):
    def __init__(self, name , status , brightness):
        super().__init__(name , status)
        self.brightness = brightness

    def turn_off(self):
        self.brightness = 0
        return super().turn_off()
    
    def turn_on(self):
        self.brightness = 100
        return super().turn_on()    
    

class thermostat(appliance):
    def __init__(self, name , status , temperature):
        super().__init__(name , status)
        self.temperature = temperature

    def turn_off(self):
        self.temperature = 0
        return super().turn_off()

    def turn_on(self):
        self.temperature = 22
        return super().turn_on()
    

def securitycamera(appliance): 
    def __init__(self, name , status , recording):
        super().__init__(name , status)
        self.recording = recording

    def turn_off(self):
        self.recording = False
        return super().turn_off()

    def turn_on(self):
        self.recording = True
        return super().turn_on()    
    






class ElectricEngine:
    def start(self): print("Electric engine started")

class GasEngine:
    def start(self): print("Gas engine started")

class Car:
    def __init__(self, engine):
        self.engine = engine

    def start(self):
        return self.engine.start()
    


# Write code to:
# 1. Instantiate a Car with ElectricEngine
# 2. Start the car
# 3. Replace the engine with GasEngine
# 4. Start the car again


def main():
    tesla = Car(ElectricEngine())
    tesla.start()
    tesla.engine = GasEngine()
    tesla.start()       

main()