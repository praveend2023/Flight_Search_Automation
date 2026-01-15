from playwright.sync_api import Page

class FlightSearchPage:
    def __init__(self, page: Page):
        self.page = page

    def open_goibibo(self):
        self.page.goto(
            "https://www.goibibo.com",
            wait_until="domcontentloaded",
            timeout=60000  # 60 seconds
        )
        self.page.wait_for_timeout(5000)


    def select_from_city(self, city_name: str):
        self.page.click("//span[text()='From']")
        from_input = self.page.locator("input[placeholder='From']")
        from_input.fill(city_name)

        self.page.wait_for_timeout(2000)
        self.page.keyboard.press("ArrowDown")
        self.page.keyboard.press("Enter")

        self.page.wait_for_timeout(2000)

    def select_to_city(self, city_name: str):
        self.page.click("//span[text()='To']")
        to_input = self.page.locator("input[placeholder='To']")
        to_input.fill(city_name)

        self.page.wait_for_timeout(2000)
        self.page.keyboard.press("ArrowDown")
        self.page.keyboard.press("Enter")

        self.page.wait_for_timeout(2000)
    def open_departure_calendar(self):
        self.page.click("input[data-cy='departure']")
        self.page.wait_for_timeout(2000)
    def select_departure_date(self, day: str, month_year: str):

        while True:
            visible_month = self.page.locator(
                "//div[contains(@class,'DayPicker-Caption')]"
            ).first.inner_text()

            if month_year in visible_month:
                break

            self.page.click("//span[@aria-label='Next Month']")
            self.page.wait_for_timeout(1000)

        # Select day
        self.page.click(
            f"//p[text()='{day}' and not(contains(@class,'outside'))]"
        )

        # Click outside to close calendar
        self.page.mouse.click(10, 10)
        self.page.wait_for_timeout(1500)

    def click_search_flights(self):
        self.page.mouse.click(5, 5)
        self.page.wait_for_timeout(1000)

        self.page.wait_for_selector("p[data-cy='submit']", timeout=10000)
        self.page.click("p[data-cy='submit']")

        # Only confirm navigation
        self.page.wait_for_url("**/flight/search**", timeout=30000)
        self.page.wait_for_timeout(5000)

    def extract_flight_details(self, total_scrolls=15):
        if self.no_flights_found():
            print("❌ No flights available for given route/date")
            return []
        flights = []
        seen = set()

        for _ in range(total_scrolls):
            cards = self.page.locator("div[data-test='component-clusterItem']")
            count = cards.count()

            for i in range(count):
                card = cards.nth(i)

                airline = card.locator(
                    "p[data-test='component-airlineHeading']"
                ).inner_text()

                flight_no = card.locator("p.fliCode").inner_text()

                # FINAL payable price (handles slashed prices)
                price_text = card.locator(
                    "div[data-test='component-fare'] span"
                ).last.inner_text()

                stops = card.locator(
                    "p.flightsLayoverInfo"
                ).inner_text()

                city_blocks = card.locator(
                    "div.timeInfoLeft p.blackText, div.timeInfoRight p.blackText"
                ).all_inner_texts()

                if len(city_blocks) < 2:
                    continue

                from_city = city_blocks[0]
                to_city = city_blocks[-1]

                price = int(price_text.replace("₹", "").replace(",", "").strip())

                # Unique flight identity
                key = (airline, flight_no, price, from_city, to_city, stops)

                if key not in seen:
                    seen.add(key)
                    flights.append({
                        "airline": airline,
                        "flight_no": flight_no,
                        "price": price,
                        "from": from_city,
                        "to": to_city,
                        "stops": stops
                    })

            self.page.mouse.wheel(0, 700)
            self.page.wait_for_timeout(1200)

        return flights

    def no_flights_found(self) -> bool:
        return self.page.locator(
            "text=No Flights Found"
        ).is_visible()

    def apply_one_stop_filter(self):
        # Scroll to filters
        self.page.locator("text=Stops From").first.scroll_into_view_if_needed()

        stops_from_section = self.page.locator(
            "xpath=//div[.//p[contains(text(),'Stops From')]]"
        )

        one_stop_checkbox = stops_from_section.locator(
            "xpath=.//p[normalize-space()='1 Stop']"
        ).first

        # Wait & click
        one_stop_checkbox.wait_for(state="visible", timeout=15000)
        one_stop_checkbox.click()

    def apply_price_filter(self, flights, min_price, max_price):
        return [
            f for f in flights
            if min_price <= f["price"] <= max_price
        ]

    def validate_one_stop_only(self, flights):
        for f in flights:
            assert "1 stop" in f["stops"].lower(), (
                f"Found non-1-stop flight: {f}"
            )

    def validate_price_range(self, flights, min_price, max_price):
        for f in flights:
            assert min_price <= f["price"] <= max_price, (
                f"Price out of range found: {f}"
            )
