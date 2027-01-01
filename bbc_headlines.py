# Import required libraries
import requests
from bs4 import BeautifulSoup

# BBC News website URL
url = "https://www.bbc.com/news"

# Send a request to the website
response = requests.get(url, headers={
    "User-Agent": "Mozilla/5.0"
}, timeout=15)

# Check whether the request was successful
if response.status_code == 200:

    # Convert HTML into a BeautifulSoup object
    soup = BeautifulSoup(response.text, "html.parser")

    # Find headline elements
    headlines = soup.find_all("h2")

    print("\n===== BBC NEWS: TOP 5 HEADLINES =====\n")

    count = 0

    # Print the first five headlines
    for headline in headlines:

        title = headline.get_text(strip=True)

        if title:
            count += 1
            print(f"{count}. {title}")

        if count == 5:
            break

    if count == 0:
        print("No headlines found.")

else:
    print("Failed to load BBC News.")
    print("Status Code:", response.status_code)