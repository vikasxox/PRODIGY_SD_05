import requests
from bs4 import BeautifulSoup
import csv

# Open a CSV file to write to
csv_file = open('books.csv', 'w', newline='', encoding='utf-8')
csv_writer = csv.writer(csv_file)
# Write the header row
csv_writer.writerow(['Title', 'Price', 'Rating'])

# Get the webpage
url = 'http://books.toscrape.com/catalogue/category/books/travel_2/index.html'
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

# Find all the books on the page
all_books = soup.find_all('article', class_='product_pod')

# Loop through each book and extract data
for book in all_books:
    # Get title
    title = book.h3.a['title']

    # Get price
    price = book.find('p', class_='price_color').text

    # Get rating
    rating_class = book.find('p', class_='star-rating')['class'][1]
    rating = f"{rating_class} out of Five"

    # Write the data to the CSV file
    csv_writer.writerow([title, price, rating])
    print(f'Scraped: {title}')

# Close the file and finish
csv_file.close()
print('Scraping complete! Check your books.csv file.')