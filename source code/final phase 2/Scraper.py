#import
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup
import pandas as pd
import requests
from datetime import datetime

#serpai key
api_key = "b8d74eeff8264bc254ddb5630eaf48436419783f3b4a03f6063a671cd1fe60d8"

#scrape function => to be added to gui main python file
def scrape_ebay(query):

    
    # SELENIUM
   

    chrome_options = Options()
    chrome_options.add_argument("--headless")

    driver = webdriver.Chrome(options=chrome_options)

    search_url = "https://www.ebay.com/sch/i.html?_nkw=" + query #create search url with query

    driver.get(search_url)

    html_doc = driver.page_source

    driver.quit()


    
    # beautfulsoup 
   
   

    soup = BeautifulSoup(html_doc, "html.parser")

    page_title = soup.find("title")

    if page_title:
        project_header = page_title.get_text()
    else:
        project_header = "eBay Products Scraper"

 
    #Serpai
    
    url = "https://serpapi.com/search.json"

    params = {
        "engine": "ebay",
        "_nkw": query,
        "_pgn": 1,
        "_ipg": 100, #number of res
        "api_key": api_key
    }

    response = requests.get(url, params=params)
    results = response.json()

    products = results.get("organic_results", [])


  
    
    #collect the data
    data = []

    for item in products:

        name = item.get("title", "Null res")
        link = item.get("link", "Null link")

        price_data = item.get("price", "Null price")

        if type(price_data) == dict:
            price = price_data.get("raw", "Null price")
        else:
            price = price_data

        condition = item.get("condition", "N/A")
        shipping = item.get("shipping", "N/A")
        rating = item.get("rating", "N/A")
        reviews = item.get("reviews", "N/A")
        returns = item.get("returns", "N/A")
        thumbnail = item.get("thumbnail", "N/A")

        seller_data = item.get("seller", {})

        if type(seller_data) == dict:
            seller = seller_data.get("username", "N/A")
            seller_reviews = seller_data.get("reviews", "N/A")
            seller_feedback = seller_data.get("positive_feedback_in_percentage", "N/A")
        else:
            seller = "N/A"
            seller_reviews = "N/A"
            seller_feedback = "N/A"

        date = datetime.now().strftime("%Y-%m-%d") #get current date


        #append alll extracted data 
        data.append({
            "Project Header": project_header,
            "Search Query": query,
            "Name": name,
            "Price": price,
            "Condition": condition,
            "Shipping": shipping,
            "Rating": rating,
            "Reviews": reviews,
            "Returns": returns,
            "Seller": seller,
            "Seller Reviews": seller_reviews,
            "Seller Feedback": seller_feedback,
            "Date": date,
            "Image": thumbnail,
            "Link": link
        })
    #make df
    df = pd.DataFrame(data)
    #save to csv
    df.to_csv("ebay_scraped_products.csv", index=False)
    #return df to func when called
    return df

#test the function
if __name__ == "__main__":
    df = scrape_ebay("laptop")
    print(df)
    print("Total products:", len(df))