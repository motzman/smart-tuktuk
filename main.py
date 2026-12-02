# This Python file uses the following encoding: utf-8
import sys
from pathlib import Path
import math
from PySide6.QtCore import QTimer
from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlApplicationEngine
from smart_tuktuk.tuktuk_data import TukTukData

class MockData:
    def __init__(self, data: TukTukData):
        self.data = data
        self.tick = 0

    def step(self):
        self.tick += 1
        speed = 22.5 + 22.5 * math.sin(self.tick * 0.05)
        battery = int(55 + 45 * math.cos(self.tick * 0.02))
        torque = int(110 + 90 * math.sin(self.tick * 0.08))
        self.data.speedKmh = speed
        self.data.batteryPercent = battery
        self.data.torqueNm = torque




if __name__ == "__main__":
    app = QGuiApplication(sys.argv)
    engine = QQmlApplicationEngine()

    tuk_tuk_data = TukTukData()
    engine.rootContext().setContextProperty("tukTuk", tuk_tuk_data)

    engine.addImportPath(Path(__file__).parent)
    engine.loadFromModule("smart_tuktuk", "Main")
    if not engine.rootObjects():
        sys.exit(-1)

    sim = MockData(tuk_tuk_data)
    timer = QTimer()
    timer.timeout.connect(sim.step)
    timer.start(100)


    sys.exit(app.exec())
