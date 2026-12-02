import os
from pathlib import Path

import requests

from requests import HTTPError, ConnectionError

from radioscraper.settings import settings


class EibiAPI:
    
    def __init__(self) -> None:
        self.station_url = settings.EIBI_CSV_URL
        self.readme_url = settings.EIBI_README_URL

    def attempt_download_new_season_file(self, next_postfix: str, parent: Path) -> bool:
        try:
            settings.SKED_POSTFIX = next_postfix
            self.fetch_sked_file_and_write_to_csv_(parent / next_postfix)
        except HTTPError:
            return self.check_archive_url()
        except ConnectionError:
            return False
        else:
            # TODO: overit ze soubor je parsovatelny a cely
            return True

    @staticmethod
    def check_archive_url() -> bool:
        try:
            fetch_url(settings.EIBI_CSV_ARCHIVE_URL)
        except HTTPError:
            return False
        else:
            return True

    def fetch_sked_file_and_write_to_csv_(self,  path: Path) -> None:
        station_data = fetch_url(settings.EIBI_CSV_URL)
        with open(path, "w", encoding='latin-1') as f:
            f.write(station_data)

    def setup_readme_file(self, path: Path) -> None:
        if not os.path.exists(path):
            self.write_readme(path)

    def write_readme(self, path: Path) -> None:
        data = fetch_url(self.readme_url)
        with open(path, "w", encoding="utf-8") as f:
            f.write(data)
        return None

    @staticmethod
    def bytes_to_str(data: bytes) -> str:
        return data.decode("latin-1")

def fetch_url(url: str) -> str:
    response = requests.get(url)
    response.raise_for_status()
    return response.text

def station_stream_url(frequency: float) -> str:
    return f"{settings.STREAM_SITE_URL}?tune={frequency}am"

