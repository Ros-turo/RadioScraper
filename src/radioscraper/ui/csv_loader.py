import time

from PySide6.QtCore import QObject, QThread

from radioscraper.eibi.http_layer import EibiAPI


class Loader(QObject):

    def __init__(self, api: EibiAPI):
        super().__init__()
        self.api = api

    def load_csv(self) -> None:
        self.api.actualize_csv_files()


class Worker(QThread):

    def __init__(self, loader: Loader):
        super().__init__()
        self.loader = loader

    def run(self) -> None:
        self.loader.load_csv()
