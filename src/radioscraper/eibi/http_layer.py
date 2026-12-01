import os
from pathlib import Path

import requests
from abc import ABC, abstractmethod

from requests import HTTPError

from radioscraper.settings import settings


class StationAPI(ABC):
    
    @abstractmethod
    def get_station_data(self) -> bytes | str: ...

    @abstractmethod
    def fetch_sked_file_and_write_to_csv_(self, path: Path) -> None: ...
    
    
class EibiAPI(StationAPI):
    
    def __init__(self) -> None:
        self.station_url = settings.EIBI_CSV_URL
        self.readme_url = settings.EIBI_README_URL

    def attempt_download_new_season_file(self, next_postfix: str, parent: Path) -> bool:
        postfix_backup = settings.SKED_POSTFIX
        try:
            settings.SKED_POSTFIX = next_postfix
            EibiAPI().fetch_sked_file_and_write_to_csv_(parent / next_postfix)
        except HTTPError:
            settings.SKED_POSTFIX = postfix_backup
            return False
        else:
            # TODO: overit ze soubor je parsovatelny a cely
            return True

    def setup_station_file(self, path: Path) -> None:
        if not os.path.exists(path):
            self.fetch_sked_file_and_write_to_csv_(path)

    def fetch_sked_file_and_write_to_csv_(self, path: Path) -> None:
        raw_station_data = self.get_station_data()
        station_data = self.bytes_to_str(raw_station_data)
        with open(path, "w", encoding='latin-1') as f:
            f.write(station_data)

    def get_station_data(self) -> bytes:
        response = requests.get(self.station_url)
        response.raise_for_status()
        return response.content

    def setup_readme_file(self, path: Path) -> None:
        if not os.path.exists(path):
            self.write_readme(path)

    def write_readme(self, path: Path) -> None:
        data = self.get_readme_data()
        with open(path, "w", encoding="utf-8") as f:
            f.write(data)
        return None

    def get_readme_data(self) -> str:
        response = requests.get(self.readme_url)
        response.raise_for_status()
        return response.text

    @staticmethod
    def bytes_to_str(data: bytes) -> str:
        return data.decode("latin-1")

def station_stream_url(frequency: float) -> str:
    return f"{settings.STREAM_SITE_URL}?tune={frequency}am"

