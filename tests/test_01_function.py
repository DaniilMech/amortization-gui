from PyQt5.QtCore import QDate
from input_tab import InputTab


def test_amort_formula():
    tab = InputTab()
    tab.asset.setCurrentText('комбайн')
    tab.cost.setText('500')
    assert tab._amort() == 20
