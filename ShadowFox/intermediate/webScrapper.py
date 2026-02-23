import requests
from bs4 import BeautifulSoup

# Website URL
url = "https://www.geeksforgeeks.org/blogs/what-is-web-scraping-and-how-to-use-it/"

# Get website data
response = requests.get(url)

# Parse HTML
soup = BeautifulSoup(response.text, "html.parser")

# Get title
title = soup.title.text

print("Website Title is:", title)