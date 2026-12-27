# Field guide

## Reproduce a Kanban drag

Use the same board and viewport. Drag one card across two columns while the list auto-scrolls. Compare a quiet drag with a drop that mutates the model. Inspect delegate churn and model resets at the spike before changing animations.

## Hidden work

Set the example's visible property to false. Before leaves the animation running. After pauses it while hidden, resuming at the old phase. Items outside a scrolling viewport may still be visible in QML terms. For reused delegates also check ListView.onPooled and ListView.onReused. Decide whether to pause, restart or follow an external clock.

## Frame budget

Compute 1000 / refresh rate in milliseconds. Compare distributions over the same gesture and report slow outliers. Profile CPU and GPU bottlenecks separately. Use a release-like build for confirmation. Avoid enabling layers globally or moving animation to the render thread without checking whether other bindings depend on intermediate values.

## Qt references

- [Performance](https://doc.qt.io/qt-6/qtquick-performance.html)
- [Scene graph](https://doc.qt.io/qt-6/qtquick-visualcanvas-scenegraph.html)
- [Animation](https://doc.qt.io/qt-6/qml-qtquick-animation.html)
