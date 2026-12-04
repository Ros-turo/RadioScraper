import sys
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import QTimer

from radioscraper.eibi.http_layer import EibiAPI
from radioscraper.eibi.model import Broadcast
from radioscraper.eibi.parser import EibiParser
from radioscraper.path_worker import get_local_csv_files, remove_old_csv_files_and_return_newest_one
from radioscraper.settings import settings
from radioscraper.ui.csv_loader import Loader, Worker

from radioscraper.ui.main_window import MainWindow

def main() -> None:
    setup()

def setup() -> None:
    setup_csv_file()
    setup_gui(get_broadcast())


def setup_csv_file() -> None:
    try:
        local_csv_files = get_local_csv_files(settings.path.LOCAL_DIR)
    except FileNotFoundError:
        settings.path.ACTUAL_CSV = None
    else:
        settings.SKED_POSTFIX = remove_old_csv_files_and_return_newest_one(local_csv_files, settings.path.LOCAL_DIR)


def get_broadcast() -> Broadcast:
    if settings.path.ACTUAL_CSV is None:
        path = settings.path.STARTED_CSV
    else:
        path = settings.path.ACTUAL_CSV
    parser = EibiParser(path)
    broadcast = parser.parse_file()
    return broadcast

def setup_gui(broadcast: Broadcast) -> None:
    app = QApplication(sys.argv)
    app.setStyleSheet(settings.path.GUI_THEME.read_text(encoding="utf-8"))
    window = MainWindow(broadcast)
    window.show()
    csv_loader = Loader(EibiAPI())
    worker = Worker(csv_loader)
    QTimer.singleShot(0, worker.start)
    sys.exit(app.exec())


if __name__ == '__main__':
    main()