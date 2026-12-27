import QtQuick
import QtQuick.Controls
Item {
    id: root
    width: 48
    height: 48
    Rectangle {
        width: 24
        height: 4
        anchors.centerIn: parent
        color: "steelblue"
        RotationAnimation on rotation {
            id: spin
            objectName: "spin"
            from: 0
            to: 360
            duration: 900
            loops: Animation.Infinite
            running: true
            paused: !root.visible
        }
    }
}
