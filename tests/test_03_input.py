from datetime import date
from PyQt5.QtCore import QDate
from PyQt5.QtWidgets import QMessageBox
from input_tab import InputTab
import database


def test_save_writes_record(monkeypatch):
    monkeypatch.setattr(QMessageBox, 'information', lambda *a, **kw: None)
    tab = InputTab()
    tab.asset.setCurrentText('комбайн')
    tab.year.setText('2024')
    tab.cost.setText('500')
    tab.start.setDate(QDate(2020, 1, 1))
    tab.save()
    records = database.session.query(database.Record).all()
    assert len(records) == 1
    assert records[0].asset_type == 'комбайн'
    assert records[0].year == 2024
    assert records[0].life == 25
    assert records[0].start_date == date(2020, 1, 1)
    assert records[0].amort == 20
