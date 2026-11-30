from radioscraper.eibi.http_layer import StationAPI, EibiAPI, station_stream_url
from radioscraper.settings import settings


def test_init_eibi_api_instance() -> None:
    api = EibiAPI()
    assert isinstance(api, StationAPI)
    assert api.station_url == settings.EIBI_CSV_URL

def test_station_stream_url() -> None:
    frequency = 1000
    url = station_stream_url(frequency)
    assert url == f'{settings.STREAM_SITE_URL}?tune={frequency}am'



