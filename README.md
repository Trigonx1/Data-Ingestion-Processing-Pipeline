# 📊 Data Ingestion & Processing Pipeline

## 📌 Project Description

This project demonstrates a complete data pipeline that extracts, processes, and stores structured data from multiple sources.

The pipeline collects:

* User data from an API
* Book data from a website

---

## 🎯 Objectives

* Extract data from API
* Scrape data from a website
* Clean and transform raw data
* Log pipeline activities
* Handle errors gracefully
* Save structured data

---

## ⚙️ Technologies Used

* Python
* Pandas
* Requests
* BeautifulSoup
* Logging

---

## 🔄 Pipeline Process

### 1. API Data Extraction

* Source: https://jsonplaceholder.typicode.com/users
* Extracted fields:

  * name
  * username
  * email
  * city
  * company

---

### 2. Web Scraping

* Source: https://books.toscrape.com/
* Scraped:

  * title
  * price
  * rating
* Scraped across 5 pages

---

### 3. Data Cleaning

* Removed currency symbols from price
* Converted price to float
* Converted rating from text to numeric
* Handled missing values

---

### 4. Logging

* Logs pipeline start and completion
* Logs success and errors
* Stored in `logs/pipeline.log`

---

### 5. Output Files

* `data/users.csv`
* `data/books.csv`

---

## 📂 Project Structure

```
data-pipeline-project/
│
├── data/
├── logs/
├── src/
├── notebook/
├── README.md
└── requirements.txt
```

---

## ▶️ How to Run

```bash
python src/pipeline.py
```

---

## 📊 Sample Output

Users Data:

```
name | username | email | city | company
```

Books Data:

```
title | price | rating
```

---

## 🚨 Challenges Faced

* Handling nested API data
* Cleaning price format
* Converting rating values
* Managing scraping across multiple pages

---

## 🚀 Future Improvements

* Store data in SQL database
* Automate pipeline scheduling
* Build dashboard (Power BI)

---

## 👨‍💻 Author

Akanbi Abdulbasit (Trix)
