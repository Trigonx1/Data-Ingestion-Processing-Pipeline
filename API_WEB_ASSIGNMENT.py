#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import numpy as np


# In[3]:


#TO GET DATA FROM API
import requests
#TO SCRAPE WEBSITE HTML
from bs4 import BeautifulSoup
#TO KEEP LOGS OF WHAT HAPPENED
import logging


# In[4]:


logging.basicConfig(
    filename='pipeline.log',
    level= logging.INFO,
    format= '%(asctime)s - %(levelname)s - %(message)s'
)


# API EXTRACTION

# In[24]:


try:
    url = "https://jsonplaceholder.typicode.com/users"
    response = requests.get(url)
    response.raise_for_status()

    data = response.json()

    users_list = []
    for user in data:
        users_list.append({
            "name": user.get("name"),
            "username": user.get("username"),
            "email": user.get("email"),
            "city": user.get("address", {}).get("city"),
            "company": user.get("company", {}).get("name")
        })

    users_df = pd.DataFrame(users_list)
    logging.info("API data fetched successfully")

except Exception as e:
    logging.error(f"API extraction failed: {e}")
    users_df = pd.DataFrame()


# In[42]:


print("\n✅ USERS DATA (Preview):")
print(users_df.head())
print("\nShape:", users_df.shape)


# In[10]:


url="https://jsonplaceholder.typicode.com/users"
response= requests.get(url)
data= response.json()
print(type(data))
print(len(data))


# WEB SCRAPING

# In[48]:


try:
    base_url = "https://books.toscrape.com/catalogue/page-{}.html"
    books_list = []

    for page in range(1, 6):
        url = base_url.format(page)
        response = requests.get(url)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, 'html.parser')
        articles = soup.find_all('article', class_='product_pod')

        for article in articles:
            title = article.h3.a['title']
            price = article.find('p', class_='price_color').text
            rating = article.find('p')['class'][1]

            books_list.append({
                "title": title,
                "price": price,
                "rating": rating
            })

    books_df = pd.DataFrame(books_list)
    logging.info("Web scraping completed successfully")

except Exception as e:
    logging.error(f"Scraping failed: {e}")
    books_df = pd.DataFrame()



# In[49]:


print("\n📚 BOOKS DATA (Preview):")
print(books_df.head())
print("\nShape:", books_df.shape)


# DATA CLEANING

# In[51]:


try:
    # USERS CLEANING
    if not users_df.empty:
        users_df.fillna("Unknown", inplace=True)

    # BOOKS CLEANING
    if not books_df.empty:
        books_df.fillna("Unknown", inplace=True)

        books_df["price"] = books_df["price"].str.replace("£", "", regex=False).astype(float)

        rating_map = {
            "One": 1,
            "Two": 2,
            "Three": 3,
            "Four": 4,
            "Five": 5
        }

        books_df["rating"] = books_df["rating"].map(rating_map)

    logging.info("Data cleaned successfully")

except Exception as e:
    logging.error(f"Cleaning failed: {e}")


# In[52]:


print("\n🧹 CLEANED BOOKS DATA:")
print(books_df.head())


# SAVE DATA

# In[30]:


try:
    users_df.to_csv("data/users.csv", index=False)
    books_df.to_csv("data/books.csv", index=False)

    logging.info("Data saved successfully")

except Exception as e:
    logging.error(f"Saving failed: {e}")

logging.info("Pipeline completed")


# In[57]:


print("\n💾 Files saved successfully!")
print("Check 'data' folder for users.csv and books.csv")


# In[264]:


user=[]


# In[268]:


logging.info("starting API Data Extraction...")
try:
    for item in data:
        name= item.get("name", "unknown")
        username= item.get("username","unknown")
        email=item.get("email", "unknown")
        city= item.get("address", {}).get("city","unknown")
        company=item.get("company",{}).get("name","unknown")
        user.append({
        "name":name,
        "username":username,
        "emal": email,
        "city": city,
        "company":company
        })

except Exception as e:
    logging.error(f"API data extraction failed:{e}")


# In[270]:


df=pd.DataFrame(user)
df.head()


# In[271]:


df.to_csv("user.csv",index=False)


# In[274]:


logging.info("starting the pipeline.")


# In[275]:


logging.info("API data fetched successfully.")


# In[278]:


logging.error("Could not fetch data properly.")


# In[280]:


logging.info("Pipeline completed successfully.")


# In[282]:


logging.info("Starting Web Scrapping...")


# In[284]:


url= "https://books.toscrape.com/"
response=requests.get(url)
html=response.text
print(response.status_code)
print(type(html))
print(len(html))


# In[285]:


soup= BeautifulSoup(html, "html.parser")


# In[286]:


print(soup.title.text)


# In[287]:


books= soup.find_all('article', class_='product_pod')
print(len(books))


# In[288]:


for book in books[:2]:
    title= book.h3.a['title']
    price =book.find('p', class_='price_color').text
    rating= book.find('p')['class'][1]
    print(title, price, rating)


# In[289]:


data=[]

for book in books:
    title= book.h3.a['title']
    price =book.find('p', class_='price_color').text
    rating= book.find('p')['class'][1]
    data.append({
    "title": title,
    "price": price,
    "rating": rating
    })


# In[291]:


df=pd.DataFrame(data)
df.head()


# In[298]:


df["price"]=df["price"].str.replace("£","").replace("Â","")


# In[300]:


rating_map= {'One':1, 'Two':2, 'Three':3, 'Four':4, 'Five':5}
df["rating"]=df["rating"].map(rating_map)


# In[302]:


df.head()


# In[304]:


df.to_csv("books.csv", index=False)
print("Books data saved successfully!")


# In[ ]:




