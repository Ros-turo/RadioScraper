from pathlib import Path

class DataPath():

    HERE = Path(__file__).resolve().parent
    LANGUAGE_CODES = HERE / "eibi" / "data" / "language_codes.json"
    EIBI_README_FILE = HERE / "eibi_readme.txt"
    GUI_THEME = HERE / "ui" / "theme.qss"

class Settings():

    STREAM_SITE_URL:str = 'http://websdr.ewi.utwente.nl:8901/' #'http://websdr.ewi.utwente.nl:8901/?tune=1234am'
    SHORT_WAVE_URL:str = 'https://www.short-wave.info/index.php'
    EIBI_URL: str = 'http://www.eibispace.de/dx/sked-a26.csv'
    EIBI_README: str = 'http://www.eibispace.de/dx/README.TXT'
    CSV_FILE:str = "stations.csv"

    path = DataPath()

    README_CODE_INDENT: int = 3



settings = Settings()