import QtQuick
import QtQuick.Controls
Button {
    id: root
    property int count: 1
    text: qsTr("Show count")
    onClicked: text = String(root.count)
}
