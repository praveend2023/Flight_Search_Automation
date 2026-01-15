import os
from collections import defaultdict
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font


def export_flights_to_excel(flights, output_path):
    """
    Writes flight data into a SINGLE Excel file.
    - Appends data across multiple test cases
    - Headers written only once
    - No flights → nothing appended
    """
    if not flights:
        print("No flights for this test case – skipping Excel write")
        return

    #Open existing file OR create new
    if os.path.exists(output_path):
        wb = load_workbook(output_path)
        ws = wb.active
    else:
        wb = Workbook()
        ws = wb.active
        ws.title = "Flights"

        headers = ["Airline", "Flight No", "From", "To", "Stops", "Price"]
        ws.append(headers)
        for cell in ws[1]:
            cell.font = Font(bold=True)

    #Group by airline
    grouped_flights = defaultdict(list)
    for flight in flights:
        grouped_flights[flight["airline"]].append(flight)

    #Sort prices within airline
    for airline in grouped_flights:
        grouped_flights[airline].sort(key=lambda x: x["price"])

    #Append rows sorted by airline name
    for airline in sorted(grouped_flights.keys()):
        for flight in grouped_flights[airline]:
            ws.append([
                flight["airline"],
                flight["flight_no"],
                flight["from"],
                flight["to"],
                flight["stops"],
                flight["price"]
            ])

    wb.save(output_path)
    print(f"Data appended to Excel: {output_path}")

def reset_excel(output_path):
    if os.path.exists(output_path):
        os.remove(output_path)
        print("Existing Excel cleared for fresh run")
