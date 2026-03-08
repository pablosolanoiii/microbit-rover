#Pablo Solano III 
from microbit import *
import radio
import music

# turning on radio and configuring it
radio.on()
radio.config(channel=57)

roverAddress = 0x10

#function that writes byte array packets for each of the objects on cart
def configureCart(command):
    #command = [Forward, Reverse, Left, Right, Speed]

    #[LW or RW, Direction, Speed]
    leftWheel = bytearray([0x00, 0x00, 0x00])
    rightWheel = bytearray([0x02, 0x00, 0x00])

    #[LL or RL, Color]
    leftLight = bytearray([0x0B, 0x00])
    rightLight = bytearray([0x0C, 0x00])

    #if empty or invalid command then return the default configurations
    if command == "" or len(command) != 5:
        return leftWheel, rightWheel, leftLight, rightLight

    #reads index 4 in command
    throttle = command[4]
    if throttle == '0':
        speed = 0x34  #Slow speed
    elif throttle == '1':
        speed = 0x74  #Medium speed
    elif throttle == '2':
        speed = 0xB4  #Fast speed

    #alters last index in byte array that controls speed
    leftWheel[2] = speed
    rightWheel[2] = speed

    #mutates the bytearrays for desired performance
    if command[0] == '1':       #FORWARD
        leftWheel[1] = 0x01     #Forward
        rightWheel[1] = 0x01    #Forward
        leftLight[1] = 0x02     #Green
        rightLight[1] = 0x02    #Green

    elif command[1] == '1':     #REVERSE
        leftWheel[1] = 0x02     #Reverse
        rightWheel[1] = 0x02    #Reverse
        leftLight[1] = 0x01     #Red
        rightLight[1] = 0x01    #Red

    elif command[2] == '1':     #LEFT
        leftWheel[1] = 0x02     #Reverse
        rightWheel[1] = 0x01    #Forward
        leftLight[1] = 0x03     #Yellow
        rightLight[1] = 0x03    #Yellow

    elif command[3] == '1':     #RIGHT
        leftWheel[1] = 0x01     #Forward
        rightWheel[1] = 0x02    #Reverse
        leftLight[1] = 0x03     #Yellow
        rightLight[1] = 0x03    #Yellow

    #return mutated bytearrays
    return leftWheel, rightWheel, leftLight, rightLight

def dances(command):
    if command == "SQUARE":
        #repeat 4 times for square
        for _ in range(5):

            #configures the cart to go forward at slow speed
            LeftW, RightW, LeftL, RightL = configureCart("10000")
            #fully writes cart
            writeCart(LeftW, RightW, LeftL, RightL)

            sleep(430) #this time controls how big the square will be

            #configures cart to turn left at slow speed
            LeftW, RightW, LeftL, RightL = configureCart("00100")
            #fully writes cart
            writeCart(LeftW, RightW, LeftL, RightL)

            sleep(430) #this is about the time it takes for cart to turn 90 degrees on slow speed
        #stops after done
        LeftW, RightW, LeftL, RightL = configureCart("00000")
        #fully writes cart
        writeCart(LeftW, RightW, LeftL, RightL)
    elif command == "TRIANGLE":
        #repeat 3 times for triangle
        for _ in range(4):

            #configures cart to go forward at slow speed
            LeftW, RightW, LeftL, RightL = configureCart("10000")
            #fully writes cart
            writeCart(LeftW, RightW, LeftL, RightL)

            sleep(645)  #contols how big the triangle will be

            #configures cart to turn left at slow speed
            LeftW, RightW, LeftL, RightL = configureCart("00100")
            #fully writes cart function
            writeCart(LeftW, RightW, LeftL, RightL)

            sleep(645)  #time it takes for cart to turn 135 degrees on slow speed

        #stops cart after done
        LeftW, RightW, LeftL, RightL = configureCart("0000")
        #fully writes cart
        writeCart(LeftW, RightW, LeftL, RightL)
    elif command == "SPIRAL":

        #start with lights off
        lightColor = 0
        #variable to help accelerate Right wheel
        acceleration = 0

        for _ in range(200):
            LWspeed = 0x20
            RWspeed = 0x34 + acceleration
            lightColor = lightColor % 8

            #Bytearrays for components of the cart
            LeftW = bytearray([0x00, 0x01, LWspeed])
            RightW = bytearray([0x02, 0x01, RWspeed])
            LeftL = bytearray([0x0B, lightColor])
            RightL = bytearray([0x0C, lightColor])

            #fully writes cart
            writeCart(LeftW, RightW, LeftL, RightL)

            #after every cycle change color of light and increase acceleration
            acceleration += 1
            lightColor += 1

            sleep(50)
        #stop after done
        LeftW, RightW, LeftL, RightL = configureCart("00000")
        #fully writes cart
        writeCart(LeftW, RightW, LeftL, RightL)

#automatically writes all of the components of the cart
def writeCart(leftWheel, rightWheel, leftLight, rightLight):
    i2c.write(roverAddress, leftWheel)
    i2c.write(roverAddress, rightWheel)
    i2c.write(roverAddress, leftLight)
    i2c.write(roverAddress, rightLight)

while 1:
    # Command assembly "Forward, Reverse, Left, Right"
    command = radio.receive()
    if command != None:
        #if normal 5 bit string then configure as normal
        if len(command) == 5:
            #check for speed
            if command == "00000":
                display.scroll('')
            elif command[4] == '0':
                display.scroll('S')
            elif command[4] == '1':
                display.scroll('M')
            elif command[4] == '2':
                display.scroll('F')

            #conditions for regular directions
            if command == "00000":
                display.show(Image.DIAMOND)
            elif command[0] == '1':
                display.show(Image.ARROW_N)
            elif command[1] == '1':
                display.show(Image.ARROW_S)
            elif command[2] == '1':
                display.show(Image.ARROW_E)
            elif command[3] == '1':
                display.show(Image.ARROW_W)

            #configures Cart by calling my configureCart function
            LeftW, RightW, LeftL, RightL = configureCart(command)
            #fully writes cart
            writeCart(LeftW, RightW, LeftL, RightL)
        #if not standard 5 bit string then see if dance or invalid
        else:
            #checks for what dance to form
            if command == "TRIANGLE":
                display.show(Image.TRIANGLE)
                dances(command)
            elif command == "SQUARE":
                display.show(Image.SQUARE)
                dances(command)
            elif command == "SPIRAL":
                display.show(Image.DIAMOND_SMALL)
                music.play(music.NYAN)
                dances(command)
            #if none of the above confused and stop
            else:
                display.show(Image.CONFUSED)
                LeftW, RightW, LeftL, RightL = configureCart("00000")
                #fully writes cart
                writeCart(LeftW, RightW, LeftL, RightL)
