'''
Docstring for behavioural-designPatterns.command
The Command Pattern is a behavioral design pattern that encapsulates a request as an object,
 thereby allowing for parameterization of clients with queues, requests, and operations.It lets you decouple the 
 sender of a request from the receiver by encapsulating the request as an object.

This means you can create a set of command objects that represent different actions, and 
pass them around, queue them, or log them without needing to know the details of how the actions are executed.
'''

# Bad/Non-Pattern Implementation
# Receiver classes - Light and AC with basic on/off methods
class Light:
    def on(self):
        print("Light turned ON")

    def off(self):
        print("Light turned OFF")

class AC:
    def on(self):
        print("AC turned ON")

    def off(self):
        print("AC turned OFF")

# Invoker - NaiveRemoteControl class to control devices
class NaiveRemoteControl:
    def __init__(self, light, ac):
        self.light = light
        self.ac = ac
        self.lastAction = ""

    # Command methods
    def pressLightOn(self):
        self.light.on()
        self.lastAction = "LIGHT_ON"

    def pressLightOff(self):
        self.light.off()
        self.lastAction = "LIGHT_OFF"

    def pressACOn(self):
        self.ac.on()
        self.lastAction = "AC_ON"

    def pressACOff(self):
        self.ac.off()
        self.lastAction = "AC_OFF"

    # Undo last action
    def pressUndo(self):
        if self.lastAction == "LIGHT_ON":
            self.light.off()
            self.lastAction = "LIGHT_OFF"
        elif self.lastAction == "LIGHT_OFF":
            self.light.on()
            self.lastAction = "LIGHT_ON"
        elif self.lastAction == "AC_ON":
            self.ac.off()
            self.lastAction = "AC_OFF"
        elif self.lastAction == "AC_OFF":
            self.ac.on()
            self.lastAction = "AC_ON"
        else:
            print("No action to undo.")

# Client Code
if __name__ == "__main__":
    light = Light()
    ac = AC()
    remote = NaiveRemoteControl(light, ac)

    remote.pressLightOn()
    remote.pressACOn()
    remote.pressLightOff()
    remote.pressUndo()  # Should undo LIGHT_OFF -> Light ON
    remote.pressUndo()  # Should undo AC_ON -> AC OFF

# Good/Pattern Implementation

# ========= Receiver classes ===========
# Light and AC with basic on/off methods
class Light:
    def on(self):
        print("Light turned ON")

    def off(self):
        print("Light turned OFF")

class AC:
    def on(self):
        print("AC turned ON")

    def off(self):
        print("AC turned OFF")

# ========= Command interface ===========
# defines the command structure
class Command:
    def execute(self):
        pass

    def undo(self):
        pass

# Concrete commands for Light ON and OFF
class LightOnCommand(Command):
    def __init__(self, light):
        self.light = light

    def execute(self):
        self.light.on()

    def undo(self):
        self.light.off()

class LightOffCommand(Command):
    def __init__(self, light):
        self.light = light

    def execute(self):
        self.light.off()

    def undo(self):
        self.light.on()

# Concrete commands for AC ON and OFF
class AConCommand(Command):
    def __init__(self, ac):
        self.ac = ac

    def execute(self):
        self.ac.on()

    def undo(self):
        self.ac.off()

class ACOffCommand(Command):
    def __init__(self, ac):
        self.ac = ac

    def execute(self):
        self.ac.off()

    def undo(self):
        self.ac.on()

# ========== Remote control class (Invoker) ==========
class RemoteControl:
    def __init__(self):
        self.buttons = [None] * 4  # Assigning 4 slots for commands
        self.commandHistory = []

    # Assign command to slot
    def setCommand(self, slot, command):
        self.buttons[slot] = command

    # Press the button to execute the command
    def pressButton(self, slot):
        if self.buttons[slot] is not None:
            self.buttons[slot].execute()
            self.commandHistory.append(self.buttons[slot])
        else:
            print(f"No command assigned to slot {slot}")

    # Undo the last action
    def pressUndo(self):
        if self.commandHistory:
            self.commandHistory.pop().undo()
        else:
            print("No commands to undo.")

# ========= Client code ===========
if __name__ == "__main__":
    light = Light()
    ac = AC()

    lightOn = LightOnCommand(light)
    lightOff = LightOffCommand(light)
    acOn = AConCommand(ac)
    acOff = ACOffCommand(ac)

    remote = RemoteControl()
    remote.setCommand(0, lightOn)
    remote.setCommand(1, lightOff)
    remote.setCommand(2, acOn)
    remote.setCommand(3, acOff)

    remote.pressButton(0)  # Light ON
    remote.pressButton(2)  # AC ON
    remote.pressButton(1)  # Light OFF
    remote.pressUndo()     # Undo Light OFF -> Light ON
    remote.pressUndo()     # Undo AC ON -> AC OFF
