import sys

import numpy as np
import pandas as pd
import seaborn as sns
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QMainWindow
from matplotlib.backend_bases import MouseButton
from matplotlib.backends.backend_qtagg import (
    FigureCanvasQTAgg as FigureCanvas,
    NavigationToolbar2QT as NavigationToolbar,
)
from matplotlib.figure import Figure
from matplotlib.widgets import RectangleSelector


class Scatter(FigureCanvas):
    def __init__(self, df: pd.DataFrame):
        self.fig = Figure()
        super().__init__(self.fig)

        self.df = df

        # Scatter plot
        self.ax = self.fig.add_subplot(111)
        sns.scatterplot(
            data=self.df,
            x=self.df.columns[0],
            y=self.df.columns[1],
            ax=self.ax,
        )

        # Rectangle selector
        self.selector = RectangleSelector(
            self.ax,
            self.selection,
            useblit=True,
            button=[MouseButton.LEFT],
            minspanx=5,
            minspany=5,
            spancoords="pixels",
            interactive=True,
            props=dict(
                facecolor="pink",
                edgecolor="red",
                alpha=0.2,
                fill=True,
            ),
        )

    def selection(self, eclick, erelease):
        if None in (
                eclick.xdata,
                eclick.ydata,
                erelease.xdata,
                erelease.ydata,
        ):
            return

        # xy座標の取得
        x1, y1 = eclick.xdata, eclick.ydata
        x2, y2 = erelease.xdata, erelease.ydata

        print("\nRectangle:")
        print(
            f"({x1:3.2f}, {y1:3.2f}) --> "
            f"({x2:3.2f}, {y2:3.2f})"
        )

        xmin, xmax = sorted([x1, x2])
        ymin, ymax = sorted([y1, y2])

        mask = (
                self.df.iloc[:, 0].between(xmin, xmax)
                & self.df.iloc[:, 1].between(ymin, ymax)
        )

        selected = self.df.loc[mask]
        if len(selected) > 0:
            print("Selected data:")
            print(selected)


class Example(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Scatter example")

        # Sample data
        rng = np.random.default_rng(42)
        df = pd.DataFrame(
            rng.random(size=(100, 2)),
            columns=["X", "Y"],
        )

        # Chart
        canvas = Scatter(df)
        self.setCentralWidget(canvas)

        # Navigation toolbar
        toolbar = NavigationToolbar(canvas, self)
        self.addToolBar(Qt.ToolBarArea.BottomToolBarArea, toolbar)


def main():
    app = QApplication(sys.argv)
    ex = Example()
    ex.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
