# 🍔 Burger King Using XPath Data Extraction

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![XPath](https://img.shields.io/badge/XPath-Parsing-red?style=for-the-badge)
![Web Scraping](https://img.shields.io/badge/Web-Scraping-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Project-Completed-success?style=for-the-badge)

A Python-based web scraping project designed to extract structured data from Burger King web pages using **XPath expressions**.  
This project demonstrates real-world web scraping, HTML parsing, and structured data extraction techniques.

---

## 📖 Overview

Burger King XPath Scraper is an automation project that extracts structured information from web pages using XPath queries.

The project performs an end-to-end workflow:

- Loads HTML pages
- Parses DOM structure
- Applies XPath queries
- Extracts product/menu data
- Cleans and validates data
- Stores structured output

This project demonstrates practical implementation of:

- Web Scraping
- XPath Querying
- HTML DOM Parsing
- Data Extraction Pipelines
- E-commerce Menu Scraping
- Python Automation

---

## 🎯 Why This Project?

The goal of this project is to understand how structured data can be extracted from complex HTML pages using XPath.

Key learning objectives:

- Working with XPath expressions
- Navigating HTML DOM structures
- Extracting menu/product information
- Handling structured web data
- Building scraping automation pipelines

---

## 🚀 Key Features

- 🔍 XPath-based data extraction  
- 🍔 Menu/product scraping  
- ⚡ Fast DOM traversal  
- 📦 Structured data output  
- 🧠 Clean query logic  
- 📊 HTML parsing automation  
- 🧾 Data cleaning and formatting  
- 🔄 Reusable scraping workflow  

---

## 🛠️ Technologies Used

| Technology     | Purpose |
|----------------|--------|
| Python         | Core Programming Language |
| Requests       | HTTP Requests |
| lxml / etree   | XPath Parsing |
| BeautifulSoup  | HTML Parsing (optional) |
| JSON           | Data Storage |
| Logging        | Debugging |

---

## 📊 Extracted Data

The scraper can extract:

- Product Name 🍔  
- Product Price 💰  
- Product Description 📄  
- Category / Menu Type 📂  
- Product Image URL 🖼️  
- Availability Status 📦  
- Product Links 🔗  

---

## 🏗️ Project Architecture

```text
Burger King Website
│
▼
Fetch HTML Pages
│
▼
Parse DOM Structure
│
▼
Apply XPath Queries
│
▼
Extract Menu Data
│
▼
Clean & Validate Data
│
▼
Store Structured Output
```
---

## 🔄 Workflow

```text
Send HTTP Request
│
▼
Get HTML Response
│
▼
Parse HTML DOM
│
▼
Apply XPath Expressions
│
▼
Extract Required Fields
│
▼
Save Structured Data
```
---

## 📁 Project Structure

```text
burger-king-using-xpath/
│
├── main.py
├── scraper.py
├── xpath_queries.py
├── utils.py
├── requirements.txt
├── output/
│ └── data.json
├── logs/
│ └── app.log
└── README.md
```
---

### Module Description

#### main.py
Main entry point that runs the scraping workflow.

#### scraper.py
Handles HTTP requests and XPath extraction logic.

#### xpath_queries.py
Stores all XPath expressions used for scraping.

#### utils.py
Helper functions for cleaning and formatting data.
---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/vishal-kushvanshi-2508/burger-king-using-xpath.git
```
---

## Navigate to Project

```bash
cd burger-king-using-xpath
```
---

## Create Virtual Environment

```bash
python -m venv venv
```
---

## Activate Environment
### Windows
```bash
venv\Scripts\activate
```

### Linux / macOS
```bash
source venv/bin/activate
```
---

## ▶️ Run Project

```bash
python main.py
```
---

## 📂 Output

```bash
{
    "product_name": "Whopper Burger",
    "price": "199",
    "category": "Burgers",
    "description": "Flame-grilled beef burger with fresh veggies",
    "availability": "Available"
}
```

--- 

## 🎯 Learning Outcomes

* XPath query writing
* Web scraping fundamentals
* HTML DOM traversal
* Data extraction techniques
* Real-world automation workflows
* Structured JSON generation
* Python scraping architecture
--- 

## 🔮 Future Improvements

* Async scraping for speed
* API integration if available
* Database storage (MongoDB/MySQL)
* CSV / Excel export
* Docker support
* Web dashboard for results
* Scheduled scraping automation
--- 

#### 🔗 GitHub Profiles

🔹 Professional Portfolio
https://github.com/vishal-kushvanshi-2508

🔹 Practice Projects & Learning
https://github.com/vishal-2508

