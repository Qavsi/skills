# Field guide

## Icon-only buttons

The sample uses a Delete action signal. Before exposes a glyph as its label. After gives the native button a localized action name. Inspect the computed accessible name, then activate it with Space. Verify the request fires exactly once. Use the product's existing confirmation policy for destructive actions.

## Focus restoration

Open a dialog from the second row. Dismiss it normally, then repeat after removing that row. Restore focus to the opener when still valid or a meaningful surviving neighbor. Inspect activeFocusItem and FocusScope boundaries. Do not capture Escape if it must first dismiss a nested popup or input method.

## Platform checks

Check VoiceOver on macOS or Orca with AT-SPI on Linux where available. Test the configured platform tab behavior. A QML property check does not establish the spoken result. Verify APIs against the project's minimum Qt version.

## Qt references

- [Accessible](https://doc.qt.io/qt-6/qml-qtquick-accessible.html)
- [Keyboard focus](https://doc.qt.io/qt-6/qtquick-input-focus.html)
- [Controls](https://doc.qt.io/qt-6/qml-qtquick-controls-abstractbutton.html)
