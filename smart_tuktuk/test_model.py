from smart_tuktuk.tuktuk_data import TukTukData

data = TukTukData()
data.speedKmhChanged.connect(lambda: print("speed changed"))

data.speedKmh = 10.0
data.speedKmh = 10.0
data.speedKmh = 10.04
data.speedKmh = 10.1