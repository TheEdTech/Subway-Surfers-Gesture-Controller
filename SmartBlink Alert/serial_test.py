import serial
import time

# Change this to your ESP32 COM port
ESP32_PORT = "COM20"

esp32 = serial.Serial(
    ESP32_PORT,
    115200,
    timeout=1
)

time.sleep(2)

print("ESP32 connected!")

while True:

    command = input("Enter OPEN or CLOSED: ")

    if command.upper() == "OPEN":

        esp32.write(b"OPEN\n")
        print("Sent: OPEN")

    elif command.upper() == "CLOSED":

        esp32.write(b"CLOSED\n")
        print("Sent: CLOSED")

    elif command.upper() == "EXIT":

        break

    else:

        print("Please enter OPEN, CLOSED, or EXIT.")

esp32.close()