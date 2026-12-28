from PyQt5.QtCore import QDate
from input_tab import InputTab


def test_calc_shows_result_in_label():
    tab = InputTab()
    tab.asset.setCurrentText('комбайн')
    tab.year.setText('2024')
    tab.cost.setText('500')
    tab.start.setDate(QDate(2020, 1, 1))
    tab.calc()
    assert '20.00' in tab.result.text()
