import QtQuick
import QtQuick.Window

Window {
    width: 800
    height: 480
    visible: true
    color: "#121212"
    title: "Smart Tuktuk Carplay"

    Column{
        anchors.centerIn: parent
        spacing: 25

        Text{
            anchors.horizontalCenter: parent.horizontalCenter
            text: tukTuk.speedKmh.toFixed(1) + " km/h"
            font.pixelSize: 64
            font.bold: true
            color: "#00E5FF"
        }
        Text{
            anchors.horizontalCenter: parent.horizontalCenter
            text: "Battery: " + tukTuk.batteryPercent + "%"
            font.pixelSize: 30
            color: tukTuk.batteryPercent < 20 ? "#FF5252" : "#69F0AE"
        }
        Text{
            anchors.horizontalCenter: parent.horizontalCenter
            text: tukTuk.torqueNm.toFixed(1) + "Nm"
            font.pixelSize: 48
            color: "#00E5FF"
        }
    }

}
