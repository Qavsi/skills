import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

RowLayout {
    width: 240
    spacing: 8
    Label {
        Layout.fillWidth: true
        Layout.minimumWidth: 0
        text: qsTr("Maintenance and configuration preferences")
        elide: Text.ElideRight
    }
    Button {
        Layout.minimumWidth: implicitWidth
        text: qsTr("Edit")
    }
}
