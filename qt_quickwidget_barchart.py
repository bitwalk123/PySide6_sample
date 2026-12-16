import sys

from PySide6.QtCore import Qt
from PySide6.QtGraphs import (
    QBarCategoryAxis,
    QBarSeries,
    QBarSet,
    QGraphsTheme,
    QValueAxis,
)
from PySide6.QtQuickWidgets import QQuickWidget
from PySide6.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QStyle,
    QVBoxLayout,
    QWidget,
)


class MyBar(QQuickWidget):
    def __init__(self):
        super().__init__()

        self.setResizeMode(
            QQuickWidget.ResizeMode.SizeRootObjectToView
        )
        self.setFixedSize(600, 400)

        # Theme
        self.theme = theme = QGraphsTheme()

        grid = theme.grid()
        grid.setMainWidth(1.0)
        grid.setSubWidth(0.5)
        theme.setGrid(grid)

        # X axis
        self.axis_x = axis_x = QBarCategoryAxis()
        axis_x.setCategories([
            "Jan",
            "Feb",
            "Mar",
            "Apr",
            "May",
            "Jun",
        ])

        # Y axis
        self.axis_y = axis_y = QValueAxis()
        axis_y.setRange(0, 100)
        axis_y.setTitleText("Value")

        # Bar series
        self.series = series = QBarSeries()

        bar_set = QBarSet("Sales")
        bar_set.append([45, 72, 58, 83, 66, 91])

        series.append(bar_set)
        series.setLabelsVisible(True)
        series.setBarWidth(0.6)

        # Click signal
        series.clicked.connect(self.bar_clicked)

        series.setAxisX(axis_x)
        series.setAxisY(axis_y)

        # Initial properties
        self.setInitialProperties({
            "theme": theme,
            "axisX": axis_x,
            "axisY": axis_y,
            "seriesList": [series],
        })

        # GraphsView must be loaded last
        self.loadFromModule("QtGraphs", "GraphsView")

    def bar_clicked(self, index, barset):
        category = self.axis_x.at(index)
        value = barset.at(index)

        print(f"{category}: {value}")


class Example(QMainWindow):
    def __init__(self):
        super().__init__()

        icon = self.style().standardIcon(
            QStyle.StandardPixmap.SP_TitleBarMenuButton
        )
        self.setWindowIcon(icon)
        self.setWindowTitle("Bar Chart")

        self.label = QLabel("棒をクリックしてください")
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.bar = MyBar()

        layout = QVBoxLayout()
        layout.addWidget(self.bar)
        layout.addWidget(self.label)

        widget = QWidget()
        widget.setLayout(layout)

        self.setCentralWidget(widget)

        self.bar.series.clicked.connect(self.bar_clicked)

    def bar_clicked(self, index, barset):
        category = self.bar.axis_x.at(index)
        value = barset.at(index)

        self.label.setText(
            f"{category}: {value}"
        )


def main():
    app = QApplication(sys.argv)

    win = Example()
    win.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()