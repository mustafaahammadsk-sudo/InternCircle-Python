import requests
from bs4 import BeautifulSoup

def scrape_quotes():
    url = "http://toscrape.com"
    print(f"Fetching quotes from {url}...\n")
    
    response = requests.get(url)
    if response.status_code == 200:
        soup = BeautifulSoup(response.text, "html.parser")
        quotes = soup.find_all("div", class_="quote")
        
        with open("scraped_quotes.txt", "w", encoding="utf-8") as file:
            for idx, q in enumerate(quotes[:10], start=1):
                text = q.find("span", class_="text").get_text()
                author = q.find("small", class_="author").get_text()
                line = f"{idx}. {text} — {author}\n"
                print(line.strip())
                file.write(line)
                
        print("\nSaved top 10 quotes to 'scraped_quotes.txt'!")
    else:
        print("Failed to retrieve the webpage.")

if __name__ == "__main__":
    scrape_quotes()
