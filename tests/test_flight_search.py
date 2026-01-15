import pytest
from playwright.sync_api import sync_playwright
from pages.flight_search_page import FlightSearchPage
from utils.excel_utils import export_flights_to_excel, reset_excel
from utils.data_reader import read_csv_test_data
from utils.logger import get_logger

MIN_PRICE = 4000
MAX_PRICE = 8000
OUTPUT_FILE = "output/flights.xlsx"

#loading csv data
test_data = read_csv_test_data("data/flight_test_data.csv")
#reset excel once per run
reset_excel(OUTPUT_FILE)

@pytest.mark.parametrize("data", test_data)
def test_flight_search_data_driven_csv(data):
    logger = get_logger()
    from_city = data["from"]
    to_city = data["to"]
    date = data["date"]
    day, month, year = date.split()

    logger.info(f"START TEST | {from_city} -> {to_city} | {date}")
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        flight_page = FlightSearchPage(page)
        try:
            # Step 1: Search Flights
            flight_page.open_goibibo()
            flight_page.select_from_city(from_city)
            flight_page.select_to_city(to_city)
            flight_page.select_departure_date(day, f"{month} {year}")
            flight_page.click_search_flights()

            # Step 2: No Flights Handling
            if flight_page.no_flights_found():
                logger.warning(
                    f"NO FLIGHTS | {from_city} -> {to_city} | {date}"
                )
                browser.close()
                pytest.skip("No flights available for this route/date")

            # Step 3: Apply 1 Stop Filter
            flight_page.apply_one_stop_filter()

            # Step 4: Extract Flights
            flights = flight_page.extract_flight_details()
            logger.info(f"Flights before price filter: {len(flights)}")

            # Step 5: Apply Price Filter
            filtered_flights = flight_page.apply_price_filter(
                flights, MIN_PRICE, MAX_PRICE
            )

            logger.info(
                f"Flights after price filter: {len(filtered_flights)}"
            )
            # Step 6: Validations
            flight_page.validate_one_stop_only(filtered_flights)
            flight_page.validate_price_range(
                filtered_flights, MIN_PRICE, MAX_PRICE
            )
            if filtered_flights:
                # Step 7: Append to Excel
                export_flights_to_excel(filtered_flights, OUTPUT_FILE)
                logger.info(
                    f"Test Passed | {from_city} -> {to_city} | Flights Saved: {len(filtered_flights)}"
                )
            else:
                logger.info(f"Test Passed | {from_city} -> {to_city} | Flights not found between {MIN_PRICE} and {MAX_PRICE}")

        except Exception as e:
            logger.error(
                f"FAIL | {from_city} -> {to_city} | Error: {str(e)}"
            )
            raise
        finally:
            browser.close()
