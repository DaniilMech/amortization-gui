from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QComboBox,
                             QPushButton, QLabel)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from database import session, Record, ASSET_LIFE


class ChartTab(QWidget):
    def __init__(self):
        super().__init__()
        self._bars, self._texts = [], []
        lay = QVBoxLayout(self)

        flt = QHBoxLayout()
        self.f_asset = QComboBox()
        self.f_asset.addItem('Все')
        self.f_asset.addItems(list(ASSET_LIFE))
        self.f_year = QComboBox()
        self._reload_years()
        btn = QPushButton('Амортизация')
        btn.clicked.connect(self.draw)
        for w in (QLabel('Тип ОС:'), self.f_asset,
                  QLabel('Год:'), self.f_year, btn): flt.addWidget(w)
        lay.addLayout(flt)

        self.figure = Figure(figsize=(6, 4))
        self.canvas = FigureCanvas(self.figure)
        lay.addWidget(self.canvas)

        self.canvas.mpl_connect('button_press_event', self.on_click)
        self.canvas.mpl_connect('motion_notify_event', self.on_move)

    def _reload_years(self):
        cur = self.f_year.currentText()
        years = sorted({r.year for r in session.query(Record).all()})
        self.f_year.clear()
        self.f_year.addItem('Все')
        for y in years: self.f_year.addItem(str(y))
        i = self.f_year.findText(cur)
        if i >= 0:
            self.f_year.setCurrentIndex(i)

    def draw(self):
        self._reload_years()
        q = session.query(Record)
        if self.f_asset.currentText() != 'Все':
            q = q.filter(Record.asset_type == self.f_asset.currentText())
        if self.f_year.currentText() != 'Все':
            q = q.filter(Record.year == int(self.f_year.currentText()))
        rows = q.order_by(Record.year, Record.asset_type).all()

        self.figure.clear()
        ax = self.figure.add_subplot(111)
        self._bars, self._texts = [], []
        if not rows:
            ax.text(0.5, 0.5, 'Нет данных', ha='center', va='center')
        else:
            w = 0.38
            x = list(range(len(rows)))
            fact = [r.amort for r in rows]
            plan = [r.cost / r.life for r in rows]
            fb = ax.bar([i - w / 2 for i in x], fact, w, color='#4a90d9', label='Факт')
            pb = ax.bar([i + w / 2 for i in x], plan, w, color='#e8913a', label='План')
            for r, b, v in zip(rows, fb, fact):
                self._bars.append(b)
                self._texts.append(f'{r.asset_type} {r.year}: факт {v:.2f} тыс. руб')
            for r, b, v in zip(rows, pb, plan):
                self._bars.append(b)
                self._texts.append(f'{r.asset_type} {r.year}: план {v:.2f} тыс. руб')
            ax.set_xticks(x)
            ax.set_xticklabels([f'{r.asset_type}\n{r.year}' for r in rows], fontsize=8)
            ax.set_ylabel('Амортизация, тыс. руб')
            ax.set_title('Годовая амортизация: факт vs план')
            ax.grid(axis='y', alpha=0.3)
            ax.legend()
            self.figure.tight_layout()
        self.canvas.draw()

    def on_click(self, event):
        if event.inaxes and self._bars:
            for bar, text in zip(self._bars, self._texts):
                if bar.contains(event)[0]:
                    self.window().setWindowTitle(text)
                    break

    def on_move(self, event):
        if event.inaxes and self._bars:
            over = any(bar.contains(event)[0] for bar in self._bars)
            self.canvas.setCursor(Qt.PointingHandCursor if over else Qt.ArrowCursor)
