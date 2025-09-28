import time

from services.open_weather import fetch_weather
from services.excel_file import create
from services.my_sql_db import save_weather
import time

weather = fetch_weather()
create(weather, "file.xlsx")


#wlasczenia pobierania danych
#wybior miejsca zapisu
# a zapisz w excelu lub
# b zapisz w bazie danych

while True:
    weather = fetch_weather()
    create(weather, "file.xlsx")
    print("pobrane dane")
    time.sleep(1)

cron()

