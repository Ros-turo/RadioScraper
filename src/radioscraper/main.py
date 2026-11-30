import sys
from pathlib import Path
from PySide6.QtWidgets import QApplication

from radioscraper.eibi.http_layer import EibiAPI
from radioscraper.eibi.model import Broadcast
from radioscraper.eibi.parser import EibiParser, LanguageCodesParser
from radioscraper.settings import settings

from radioscraper.ui.main_window import MainWindow

def main() -> None:
    setup()

def setup() -> None:
    setup_eibi()
    readme_parser(settings.path.EIBI_README_FILE)
    setup_gui(get_broadcast(settings.path.STARTED_CSV))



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