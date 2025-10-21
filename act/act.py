import serial
import time

arduino = serial.Serial(port = 'COM4' , baudrate=9600 , timeout=1)

print('Commands: p1, p2, p3, p4, p5, Off, Exit')

command = input('Enter a command: ')

if command == 'Exit':
    print('Program Stopped.')
else:
    arduino.write((command + '\n').encode())
    print('Command sent:', command)
    time.sleep(1)