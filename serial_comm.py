import serial
import time

class ArduinoConnector:
    def __init__(self, port='COM5', baudrate=9600):
        try:
            self.ser = serial.Serial(port, baudrate, timeout=1)
            time.sleep(2)
            print(f"Подключено к {port}")
        except serial.SerialException as e:
            print(f"Ошибка подключения: {e}")
            self.ser = None

    def read_distance(self):
        if self.ser and self.ser.is_open:
            try:
                line = self.ser.readline().decode('utf-8').strip()
                if line.isdigit():
                    print(line)
                    return int(line)
            except Exception:
                pass
        return None

    def send_command(self, command):
        if self.ser and self.ser.is_open:
            self.ser.write(f"{command}\n".encode('utf-8'))

    def close(self):
        if self.ser and self.ser.is_open:
            self.ser.close()