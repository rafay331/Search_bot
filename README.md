# Search Bot

A simple CLI Bing search bot built with Python and Selenium that allows you to search Bing directly from your command line.

## Features

- Command-line interface for Bing searches
- Displays top 5 search results with titles and links
- Animated loading spinner during searches
- Clean exit functionality

## Requirements

- Python 3.6+
- Selenium
- Chrome browser
- ChromeDriver (compatible with your Chrome version)

## Installation

1. Install the required package:
```bash
pip install selenium
```

2. Download ChromeDriver that matches your Chrome browser version and place it in the project directory as `chromedriver.exe`.

## Usage

Run the bot:
```bash
python main.py
```

Then type your search queries at the prompt. Type 'exit' or 'quit' to close the application.

## Example

```
CLI Bing Search Bot
Type a query. Type 'exit' to quit.

Search> Python tutorials
Searching Bing...

Top Bing results:

1. Python Tutorial - W3Schools
   https://www.w3schools.com/python/

2. Python.org Official Tutorial
   https://docs.python.org/3/tutorial/

3. Real Python - Python Tutorials
   https://realpython.com/

Search> exit
Done.
```

## Note

Make sure your ChromeDriver version matches your Chrome browser version for the bot to work properly.
