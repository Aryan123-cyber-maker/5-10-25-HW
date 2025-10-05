class Light:
    def turn_on(self):
        print("Light is ON ")

class Fan:
    def start(self):
        print("Fan is spinning")

class SmartAppliance(Light, Fan):
    def activate_all(self):
        self.turn_on()
        self.start()


if __name__ == "__main__":
    appliance = SmartAppliance()
    appliance.activate_all()