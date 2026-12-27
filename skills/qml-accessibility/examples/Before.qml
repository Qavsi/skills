import QtQuick
import QtQuick.Controls
ToolButton {
    signal deleteRequested()
    text: "×"
    onClicked: deleteRequested()
}
