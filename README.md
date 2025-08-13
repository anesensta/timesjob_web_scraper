# TimesJobs Web Scraper

A Python script that scrapes Python-related job postings from [TimesJobs](https://www.timesjobs.com/) and saves them as text files.

## Features
- Scrapes job title, company name, skills, date posted, and apply link.
- Filters out jobs with unwanted skills entered by the user.
- Saves each job's details to a separate `.txt` file.
- Automatically refreshes every 10 minutes.

## Requirements
- Python 3.x
- Libraries: `beautifulsoup4`, `lxml`, `requests`

## Installation
1. Clone this repository:
   ```bash
   git clone https://github.com/YOUR_USERNAME/timesjobs-web-scraper.git
