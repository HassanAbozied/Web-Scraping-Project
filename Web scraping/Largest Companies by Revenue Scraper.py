import requests
from bs4 import BeautifulSoup
import csv

# Get the page content
page = requests.get("https://en.wikipedia.org/wiki/List_of_largest_companies_by_revenue")

def main(page):
    src = page.content
    soup = BeautifulSoup(src, "lxml")

    # Find the first revenue table
    revenue_table = soup.find("table", {"class": "wikitable"})

    # If table not found, print error and exit
    if revenue_table is None:
        print("Could not find the table. Check the class name or inspect the page manually.")
        return

    # Extract table headers
    header_row = revenue_table.find("tr")  # Find the first row (header)
    headers = [header.text.strip() for header in header_row.find_all("th")]  # Extract headers
    print("Headers:", headers)  # Print headers for debugging

    # Extract table rows
    rows = revenue_table.find_all("tr")[1:]  # Skip the header row

    data = []
    for row in rows:
        cols = row.find_all("td")  # Find all columns
        cols = [col.text.strip() for col in cols]  # Extract text
        if cols:  # Avoid empty rows
            data.append(cols)

    # Save to CSV
    with open("largest_companies_by_revenue.csv", "w", newline='', encoding="utf-8-sig") as file:
        writer = csv.writer(file)
        writer.writerow(headers)  # Write headers
        writer.writerows(data)  # Write table data

    print("File 'largest_companies_by_revenue.csv' created successfully!")

# Run the function
main(page)

