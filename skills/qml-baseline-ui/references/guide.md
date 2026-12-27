# Field guide

## A title pushes out the action

Resize the row below the sum of both implicit widths, keeping enough room for the action. In Before, a Row positions children at natural widths. The button can cross the boundary. In After, the label yields first. Inspect the full label through the existing detail view or tooltip if truncation matters. If the action itself cannot fit, use the product's compact or stacked layout.

## Trace an unexpected color

Check control state and palette group before comparing colors. A disabled text role may differ deliberately. Trace any local override to the shared style before changing a global token. Verify a live theme switch without reopening the view.

## Qt references

- [Layout ownership](https://doc.qt.io/qt-6/qtquicklayouts-overview.html)
- [Label sizing](https://doc.qt.io/qt-6/qml-qtquick-text.html)
