from datetime import date
from PyQt5.QtCore import QDate
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QComboBox, QLineEdit,
                             QPushButton, QLabel, QMessageBox, QDateEdit)
from database import session, Record, ASSET_LIFE


class InputTab(QWidget):
    def __init__(self):
        super().__init__()
        lay = QVBoxLayout(self)

        self.asset = QComboBox()
        self.asset.addItems(list(ASSET_LIFE))
        self.year = QLineEdit()
        self.year.setPlaceholderText('Год')
        self.cost = QLineEdit()
        self.cost.setPlaceholderText('Балансовая стоимость, тыс. руб')
        self.life = QLineEdit()
        self.life.setReadOnly(True)
        self.start = QDateEdit()
        self.start.setCalendarPopup(True)
        self.start.setDisplayFormat('dd.MM.yyyy')
        self.start.setDate(QDate.currentDate())
        self.remaining = QLabel('Остаточный срок службы: —')
        self.result = QLabel('Годовая амортизация: —')

        self.asset.currentTextChanged.connect(self._on_asset)
        self._on_asset()

        for lbl, w in [('Тип ОС:', self.asset), ('Год:', self.year),
                       ('Балансовая стоимость:', self.cost),
                       ('Срок эксплуатации, лет:', self.life),
                       ('Дата ввода в эксплуатацию:', self.start)]:
            row = QHBoxLayout()
            row.addWidget(QLabel(lbl))
            row.addWidget(w)
            lay.addLayout(row)

        b1 = QPushButton('Рассчитать амортизацию')
        b1.clicked.connect(self.calc)
        b2 = QPushButton('Сохранить в БД')
        b2.clicked.connect(self.save)
        for w in (self.remaining, self.result, b1, b2): lay.addWidget(w)
        lay.addStretch()

    def _on_asset(self, *args):
        self.life.setText(str(ASSET_LIFE[self.asset.currentText()]))

    def _amort(self):
        try:
            cost = float(self.cost.text().replace(',', '.'))
            if cost <= 0:
                return None
            return cost / int(self.life.text())
        except ValueError:
            return None

    def _remaining(self):
        try:
            end = date(int(self.year.text()), 12, 31)
            elapsed = max((end - self.start.date().toPyDate()).days / 365.25, 0)
            return round(max(int(self.life.text()) - elapsed, 0), 1)
        except ValueError:
            return None

    def _fact(self):
        a, r = self._amort(), self._remaining()
        if a is None or r is None:
            return None
        return 0.0 if r <= 0 else a

    def calc(self):
        f = self._fact()
        if f is None:
            QMessageBox.warning(self, 'Ошибка', 'Заполните год и стоимость числами')
        else:
            self.remaining.setText(f'Остаточный срок службы: {self._remaining():.1f} лет')
            self.result.setText(f'Годовая амортизация: {f:.2f} тыс. руб')

    def save(self):
        f = self._fact()
        if f is None:
            QMessageBox.warning(self, 'Ошибка', 'Заполните все поля корректно')
            return
        session.add(Record(asset_type=self.asset.currentText(),
                           year=int(self.year.text()),
                           cost=float(self.cost.text().replace(',', '.')),
                           life=int(self.life.text()),
                           start_date=self.start.date().toPyDate(),
                           amort=f))
        session.commit()
        QMessageBox.information(self, 'Готово', 'Запись сохранена')
        self.remaining.setText('Остаточный срок службы: —')
        self.result.setText('Годовая амортизация: —')
        for e in (self.year, self.cost):
            e.clear()
