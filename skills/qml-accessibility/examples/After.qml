import QtQuick
import QtQuick.Controls
ToolButton {
    signal deleteRequested()
    text: "×"
    Accessible.name: qsTr("Delete card")
    onClicked: deleteRequested()
}
