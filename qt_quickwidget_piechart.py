import sys

from PySide6.QtGraphs import QGraphsTheme, QPieSeries
from PySide6.QtQuickWidgets import QQuickWidget
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QStyle,
)


class MyPie(QQuickWidget):
    def __init__(self):
        super().__init__()

        self.setResizeMode(
            QQuickWidget.ResizeMode.SizeRootObjectToView
        )
        self.setFixedSize(600, 400)

        # Theme
        self.theme = theme = QGraphsTheme()

        # Pie series
        self.series = series = QPieSeries()

        series.append("Linux", 40)
        series.append("Windows", 30)
        series.append("macOS", 20)
        series.append("Other", 10)

        # Initial properties
        self.setInitialProperties({
            "theme": theme,
            "seriesList": [series],
        })

        # GraphsView must be loaded last
        self.loadFromModule("QtGraphs", "GraphsView")


class Example(QMainWindow):
    def __init__(self):
        super().__init__()

        icon = self.style().standardIcon(
            QStyle.StandardPixmap.SP_TitleBarMenuButton
        )
        self.setWindowIcon(icon)
        self.setWindowTitle("Pie Chart")

        pie = MyPie()
        self.setCentralWidget(pie)


def main():
    app = QApplication(sys.argv)

    win = Example()
    win.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()