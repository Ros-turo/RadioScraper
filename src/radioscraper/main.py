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
    setup_eibi()
    readme_parser(settings.path.EIBI_README_FILE)
    setup_gui(get_broadcast(settings.path.STARTED_CSV))


def setup_csv_file() -> Path:
    try:
        local_csv_files = get_local_csv_files(settings.path.LOCAL_DIR)
    except FileNotFoundError:
        try:
            EibiAPI().fetch_sked_file_and_write_to_csv_(settings.path.LOCAL_DIR / settings.SKED_POSTFIX)
        except Exception:
            return settings.path.STARTED_CSV
        else:
            actual_csv_file = settings.SKED_POSTFIX
    else:
        newest_csv_file = remove_old_csv_files_and_return_newest_one(local_csv_files, settings.path.LOCAL_DIR)
        actual_csv_file = newest_csv_file
    actualize_csv_files(actual_csv_file, settings.path.LOCAL_DIR)
    return settings.path.LOCAL_DIR / settings.SKED_POSTFIX

def actualize_csv_files(csv_file: str, parent: Path) -> None:
    old_postfix = csv_file
    while True:
        next_postfix = get_new_postfix(old_postfix)
        if not EibiAPI().attempt_download_new_season_file(next_postfix, parent):
            break
        else:
            old_postfix = next_postfix


def setup_eibi() -> None:
    eibiAPI = EibiAPI()
    eibiAPI.setup_station_file(settings.path.STARTED_CSV)
    eibiAPI.setup_readme_file(settings.path.EIBI_README_FILE)

def readme_parser(path: Path) -> None:
    readme_parser = LanguageCodesParser()
    with open(path, encoding="utf-8") as readme_file:
        readme_parser.parse(readme_file)

def get_broadcast(path: Path) -> Broadcast:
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