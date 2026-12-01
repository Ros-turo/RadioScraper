import sys
from pathlib import Path
from PySide6.QtWidgets import QApplication

from radioscraper.eibi.http_layer import EibiAPI
from radioscraper.eibi.model import Broadcast
from radioscraper.eibi.parser import EibiParser, LanguageCodesParser
from radioscraper.path_worker import get_local_csv_files, remove_old_csv_files_and_return_newest_one, rotate_season, \
    get_new_postfix
from radioscraper.settings import settings

from radioscraper.ui.main_window import MainWindow

def main() -> None:
    setup()

def setup() -> None:
    setup_csv_file()
    #TODO: readme_parser -> setup_language_code
    readme_parser(settings.path.EIBI_README_FILE)
    setup_gui(get_broadcast())


def setup_csv_file() -> None:
    try:
        local_csv_files = get_local_csv_files(settings.path.LOCAL_DIR)
    except FileNotFoundError:
        settings.path.ACTUAL_CSV = None
    else:
        settings.SKED_POSTFIX = remove_old_csv_files_and_return_newest_one(local_csv_files, settings.path.LOCAL_DIR)
    actualize_csv_files()


def actualize_csv_files() -> None:
    old_postfix = settings.SKED_POSTFIX
    parent = settings.path.LOCAL_DIR
    while True:
        next_postfix = get_new_postfix(old_postfix)
        if not EibiAPI().attempt_download_new_season_file(next_postfix, parent):
            settings.SKED_POSTFIX = old_postfix
            break
        else:
            old_postfix = next_postfix
            settings.path.ACTUAL_CSV = settings.path.LOCAL_DIR / old_postfix

def readme_parser(path: Path) -> None:
    readme_parser = LanguageCodesParser()
    with open(path, encoding="utf-8") as readme_file:
        readme_parser.parse(readme_file)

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
    sys.exit(app.exec())


if __name__ == '__main__':
    main()