import os
from pathlib import Path


def get_local_csv_files(path: Path) -> list[str]:
    local_dir_files = os.listdir(path)
    return [file for file in local_dir_files if file.startswith("sked-") and file.endswith(".csv")]


def get_sorted_season(csv_files: list[str]) -> list[str]:
    postfix_season = [file.lstrip("sked-").rstrip(".csv") for file in csv_files]
    sorted_season = sorted(postfix_season, key=lambda x: (x[1:], x[0]), reverse=True)
    return sorted_season