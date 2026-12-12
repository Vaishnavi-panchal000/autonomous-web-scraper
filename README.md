# Autonomous Web Scraper & Data Extractor

## Project Overview
The Autonomous Web Scraper & Data Extractor is a Python-based project that automatically collects book information from a website and stores the extracted data in CSV and JSON formats.

This project uses Python libraries such as Requests and BeautifulSoup to retrieve, extract, and process website content efficiently.

## Objective
- Automate website data collection.
- Extract structured information from web pages.
- Store extracted data in CSV and JSON formats.
- Reduce manual data collection efforts.

## Technologies Used
- Python
- Requests
- BeautifulSoup4
- CSV
- JSON

## Website Used
[Books to Scrape](https://books.toscrape.com/)

## Features
- Automatically scrapes multiple web pages.
- Extracts 100 book records.
- Collects book titles and prices.
- Retrieves availability information.
- Identifies book ratings.
- Collects product URLs.
- Stores extracted data in CSV and JSON formats.

## Project Structure

```text
autonomous-web-scraper/
│
├── scraper.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── output/
    ├── books_data.csv
    └── books_data.json
```

## Installation and Setup

### 1. Clone the Repository

**GitHub:**
```bash
git clone https://github.com/Vaishnavi-panchal000/autonomous-web-scraper.git
```

**GitLab:**
```bash
git clone https://gitlab.com/vaishnavipanchal629/autonomous-web-scraper.git
```

### 2. Navigate to the Project Folder

```bash
cd autonomous-web-scraper
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

For Windows:

```powershell
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Scraper

```bash
python scraper.py
```

## Output

The scraper generates two output files:

- `output/books_data.csv`
- `output/books_data.json`

Each file contains 100 extracted book records with the following fields:

- Title
- Price
- Availability
- Rating
- Product URL
- Page Number

## Expected Result

```text
Scraping page 1...
Scraping page 2...
Scraping page 3...
Scraping page 4...
Scraping page 5...

Scraping completed!
Total records collected: 100
CSV saved at: output/books_data.csv
JSON saved at: output/books_data.json
```

## Learning Outcomes
- Understanding web scraping fundamentals.
- Working with Requests and BeautifulSoup.
- Extracting structured information from HTML.
- Handling website pagination.
- Exporting data into CSV and JSON formats.
- Managing projects using Git and Git hosting platforms.

## Internship Details
**Week 1 – Task 1: Autonomous Web Scraper & Data Extractor**
