from pathlib import Path

from PySide6.QtCore import QObject, QThread, Signal

from radioscraper.eibi.http_layer import EibiAPI
from radioscraper.eibi.model import Broadcast
from radioscraper.eibi.parser import EibiParser
from radioscraper.settings import settings


class Loader(QObject):

    broadcast_loaded = Signal(Broadcast)

    def __init__(self, api: EibiAPI) -> None:
        super().__init__()
        self.api = api

    def load_csv(self) -> bool:
        return self.api.actualize_csv_files()


    def parse_actualize_csv_and_send_broadcast(self, parser: EibiParser) -> None:
        broadcast = parser.parse_file()
        self.broadcast_loaded.emit(broadcast)


class Worker(QThread):

    def __init__(self, loader: Loader):
        super().__init__()
        self.loader = loader

    def run(self) -> None:
        if self.loader.load_csv() and (path := settings.path.ACTUAL_CSV):
            parser = EibiParser(path)
            self.loader.parse_actualize_csv_and_send_broadcast(parser)