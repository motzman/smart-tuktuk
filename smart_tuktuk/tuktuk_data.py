from PySide6.QtCore import QObject, Property, Signal


class TukTukData(QObject):
    speedKmhChanged = Signal()
    batteryPercentChanged = Signal()
    torqueNmChanged = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self._speed_kmh = 0.0
        self._battery_percent = 100
        self._torque_nm = 0.0

    @Property(float, notify=speedKmhChanged)
    def speedKmh(self):
        return self._speed_kmh

    @speedKmh.setter
    def speedKmh(self, value):
        value = round(value, 1)
        if value == self._speed_kmh:
            return
        self._speed_kmh = value
        self.speedKmhChanged.emit()

    @Property(int, notify=batteryPercentChanged)
    def batteryPercent(self):
        return self._battery_percent

    @batteryPercent.setter
    def batteryPercent(self, value):
        if value == self._battery_percent:
            return
        self._battery_percent = value
        self.batteryPercentChanged.emit()

    @Property(float, notify=torqueNmChanged)
    def torqueNm(self):
        return self._torque_nm

    @torqueNm.setter
    def torqueNm(self, value):
        value = round(value, 1)
        if value == self._torque_nm:
            return
        self._torque_nm = value
        self.torqueNmChanged.emit()