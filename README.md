# Flight Search Automation – Data Driven Testing 
## Overview

This project automates the flight search functionality of a real-world travel website (Goibibo) using Python, Playwright, and Pytest.
It validates flight results based on 1-stop flights and a custom price range, extracts flight details, and exports the data into an Excel file.
The framework supports data-driven testing using CSV input and generates HTML test reports.

### Tools & Technologies

**Language:** Python 3.10+

**Automation:** Playwright

**Test Framework:** Pytest

**IDE:** PyCharm

**Data Driven:** CSV

**Reporting:** pytest-html

**Excel Handling:** openpyxl

**Logging:** Python logging module
```bash
Flight_Search_Automation/
│
├── pages/
│   └── flight_search_page.py
│
├── tests/
│   └── test_flight_search.py
│
├── utils/
│   ├── data_reader.py
│   ├── excel_utils.py
│   └── logger.py
│
├── data/
│   └── flight_test_data.csv
│
├── output/
│   └── flights.xlsx
│
├── reports/
│   └── flight_test_report.html
│
├── logs/
│   └── test_run_YYYYMMDD_HHMMSS.log
│
├── requirements.txt
├── pytest.ini
└── README.md

```

## Setup Instructions
1. Clone Repository
```bash
git clone <your-github-repo-url>
cd Flight_Search_Automation 
```

2. Install Dependencies

```pip install -r requirements.txt ```
3. Install Playwright Browsers

```playwright install```


## How to Run the Tests
**Run all tests with HTML report:**
```
pytest -v --html=reports/flight_test_report.html --self-contained-html
```
**Output generated:**

📊 **HTML Report:** ``` reports/flight_test_report.html ```

📄 **Excel File:** ``` output/flights.xlsx ```

📝 **Logs:** ``` logs/test_run_*.log ```

## Test Flow (What the Automation Does)
1. Launch Goibibo website
2. Search flights using From, To, Departure Date
3. Handle No Flights Found scenarios gracefully
4. Apply 1 Stop filter
5. Apply Price Range Filter (₹4000 – ₹8000)
6. Validate:
   * Only 1-stop flights
   * Prices within range

7. Extract flight details:
   - Airline Name
   - Flight Number
   - From & To city
   - Stops
   - Price
   
8. Export results to Excel:
   - Grouped by Airline
   - Sorted by Price
   
## Sample Input Data (CSV)

```from,to,date
Chennai,Mumbai,22 January 2026
Delhi,Bangalore,20 January 2026
Hyderabad,Delhi,17 January 2026
Bangalore,Chennai,18 January 2026
Mumbai,Hyderabad,25 January 2026
Pune,Delhi,28 January 2026
Kolkata,Mumbai,30 January 2026
Ahmedabad,Bangalore,16 January 2026
Trichy,Goa,19 January 2026
```

## Reporting & Logging

- pytest-html provides a detailed execution report
- Logs include:
  - Test start
  - Flights found
  - Filtered results
  - Pass / Skip / Fail status
- Logs captured in both:
  - HTML report
  - Log files