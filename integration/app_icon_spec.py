"""Run with QT_QPA_PLATFORM=offscreen uv run --extra gui pytest integration/app_icon_spec.py."""

from PySide6.QtWidgets import QApplication, QWidget

from gilt.gui.app import configure_application_identity


def it_should_give_windows_a_scalable_gilt_icon():
    app = QApplication([])
    configure_application_identity(app)

    icon = QWidget().windowIcon()
    for size in (16, 128):
        assert icon.pixmap(size, size).width() >= size
