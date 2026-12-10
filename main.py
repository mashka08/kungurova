import sys
from serial_comm import ArduinoConnector
from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication, QMainWindow
from ui_main import Ui_MainWindow
from database import Database
from fillbd import generate
LED_GREEN = "background-color: #50fa7b; border: 2px solid #50fa7b; border-radius: 15px;"
LED_GREY = "background-color: #44475a; border: 2px solid #ff79c6; border-radius: 15px;"

class MyWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.statusbar.setStyleSheet("color: #8be9fd;")

        self.db = Database()
        if not self.db.load_settings():
            generate(self.db)
        seconds, self.limit = self.db.load_settings()
        self.ui.spinTime.setValue(seconds)

        self.arduino = ArduinoConnector(port='COM5')
        self.tank_here = False
        self.tank_here = False
        self.pumping = False
        self.blocked = False
        self.work_time = 0
        self.last_m_id = None
        self.pump_m_id = None

        self.ui.rbAuto.toggled.connect(self.on_mode_changed)
        self.ui.btnStart.clicked.connect(self.start_clicked)
        self.ui.btnStop.clicked.connect(self.stop_clicked)
        self.ui.spinTime.valueChanged.connect(lambda v: self.db.set_settings(v, self.limit))

        self.sensor_timer = QTimer()
        self.sensor_timer.timeout.connect(self.sensor_tick)
        self.sensor_timer.start(1000)

        self.on_mode_changed()
        self.refresh()

    def is_auto(self):
        return self.ui.rbAuto.isChecked()

    def on_mode_changed(self):
        self.ui.btnStart.setEnabled(not self.is_auto())
        self.ui.btnStop.setEnabled(not self.is_auto())
        if self.pumping:
            self.pump_off()
        self.ui.statusbar.showMessage("Режим: " + ("автоматический" if self.is_auto() else "ручной"))

    def read_sensor(self):
        dist = self.arduino.read_distance()
        print("d" + str(dist))

        if dist is not None:
            self.tank_here = dist < self.limit
            return dist
        return self.limit + 5

    def sensor_tick(self):
        dist = self.read_sensor()
        self.last_m_id = self.db.save_measurement(dist, int(self.tank_here))

        if self.pumping:
            self.work_time += 1

        if not self.is_auto():
            pass
        elif not self.tank_here:
            if self.pumping:
                self.pump_off()
                self.ui.statusbar.showMessage("Ожидает налив")
                self.db.log("емкость убрали во время налива")
            self.blocked = False
        elif self.pumping:
            if self.work_time >= self.ui.spinTime.value():
                self.pump_off()
                self.blocked = True
                self.ui.statusbar.showMessage("Готово, уберите емкость")
        elif self.is_auto() and not self.blocked and self.ui.spinTime.value() > 0:
            self.pump_on()

        self.refresh()

    def pump_on(self):
        self.pumping = True
        self.work_time = 0
        self.pump_m_id = self.last_m_id
        self.db.log("насос включен")
        self.ui.statusbar.showMessage("Наливаем...")
        self.arduino.send_command("PUMP_ON")
        self.refresh()

    def pump_off(self):
        self.pumping = False
        self.ui.statusbar.showMessage("Налито")
        mode = "авто" if self.is_auto() else "ручной"
        self.db.save_dispense(self.pump_m_id, mode, self.work_time)
        self.db.log(f"насос выключен через {self.work_time} сек")
        self.arduino.send_command("PUMP_OFF")
        self.refresh()

    def start_clicked(self):
        if not self.pumping:
            self.pump_on()

    def stop_clicked(self):
        if self.pumping:
            self.pump_off()
            self.ui.statusbar.showMessage("Налив остановлен вручную")

    def refresh(self):
        self.ui.lblTank.setText("Емкость: " + ("есть" if self.tank_here else "нет"))
        self.ui.lblPumpLed.setStyleSheet(LED_GREEN if self.pumping else LED_GREY)
        self.ui.lblPump.setText(f"  Насос  [наливов: {self.db.dispense_count()}]")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyWindow()
    window.show()
    sys.exit(app.exec())