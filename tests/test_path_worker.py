import pytest
from itertools import product
from pathlib import Path

from radioscraper.path_worker import get_local_csv_files, get_sorted_season


@pytest.fixture
def csv_files_list() -> list[str]:
    csv_product = list(product(("a", "b"), ("20", "21", "22","23","24","25","26")))
    csv_files = [f"sked-{"".join(season)}.csv" for season in csv_product]
    return csv_files


def test_get_local_csv_files(tmp_path: Path, csv_files_list: list[str]) -> None:
    for file in csv_files_list:
        path = tmp_path / file
        path.write_text("...", encoding="utf-8")

    asserting_value = get_local_csv_files(tmp_path)

    for file in asserting_value.copy():
        assert file in csv_files_list
        asserting_value.remove(file)
    assert len(asserting_value) == 0

def test_sorting_csv_files(csv_files_list: list[str]) -> None:
    csv_files_list = get_sorted_season(csv_files_list)
    previous_file = csv_files_list[0]
    for file in csv_files_list[1:]:
        prev_s, prev_y = previous_file[:1], previous_file[1:]
        curr_s, curr_y = file[:1], file[1:]
        match prev_s:
            case "a":
                assert curr_s == "b"
            case "b":
                assert curr_s == "a"
        assert prev_y >= curr_y
        previous_file = file