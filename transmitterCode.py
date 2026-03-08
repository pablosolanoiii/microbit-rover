#Pablo Solano III 
from microbit import *
import radio

# turning on radio and configuring it
radio.on()
radio.config(channel=57)

# turning off display so all pins are functional
display.off()

#Command String "Forward, Reverse, Left, Right"
command = ""

speed = 0

#acts as a buffer while button is held down
def buffer(pin):
    while pin.read_digital() == 1:
        sleep(10)

while 1:
    # Command assembly "Forward, Reverse, Left, Right, speed"
    forwardButton = pin8.read_digital()
    reverseButton = pin2.read_digital()
    leftButton = pin4.read_digital()
    rightButton = pin6.read_digital()
    sendButton = pin5.read_digital()
    speedButton = pin0.read_digital()
    squareButton = pin1.read_digital()
    triangleButton = pin3.read_digital()
    spiralButton = pin7.read_digital()

    #the speed value will always be 0, 1, or 2 due to modulous
    if speedButton == 1:
        buffer(pin0)
        speed = (1 + speed) % 3

    #when button is string with value is
    if forwardButton == 1:
        buffer(pin8)
        command += "1000"
    elif reverseButton == 1:
        buffer(pin2)
        command += "0100"
    elif leftButton == 1:
        buffer(pin4)
        command += "0010"
    elif rightButton == 1:
        buffer(pin6)
        command += "0001"
    elif squareButton == 1:
        buffer(pin1)
        command += "SQUARE"
    elif triangleButton == 1:
        buffer(pin3)
        command += "TRIANGLE"
    elif spiralButton == 1:
        buffer(pin7)
        command += "SPIRAL"


    if sendButton == 1:
        buffer(pin5)
        if command == "":
            command = "00000"

        #if standard command add speed
        if len(command) == 4:
            radio.send(command + str(speed))
        #if not send as is
        else:
            radio.send(command)
        #after send empty command string
        command = ""
