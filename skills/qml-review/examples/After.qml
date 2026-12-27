import QtQuick
import QtQuick.Controls
Button {
    id: root
    property int count: 1
    property bool revealed: false
    text: revealed ? String(root.count) : qsTr("Show count")
    onClicked: revealed = true
}
