import csv


def read_csv_test_data(file_path):
    test_data = []

    with open(file_path, newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            test_data.append(row)

    return test_data
