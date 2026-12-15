# COGNIFYZ – Smart Web Data Extractor

COGNIFYZ is a Python-based web scraping application built with Flask, Requests, and BeautifulSoup. It allows users to extract useful information from websites through a simple and user-friendly web interface.

## Features

- Extract website titles and descriptions.
- Extract H1, H2, and H3 headings.
- Extract website links with absolute URLs.
- Extract image URLs and alternative text.
- Extract HTML tables.
- Custom data extraction using CSS selectors.
- Search extracted results.
- Export extracted data as CSV and JSON.
- User-friendly error handling.
- URL validation and basic SSRF protection.
- Response size and request timeout limits.
- Responsive web interface.

## Tech Stack

| Technology    | Purpose                         |
| ------------- | ------------------------------- |
| Python        | Core programming language       |
| Flask         | Web application framework       |
| Requests      | Fetch website content           |
| BeautifulSoup | Parse HTML                      |
| SoupSieve     | CSS selector support            |
| HTML5         | Web page structure              |
| CSS3          | Styling                         |
| JavaScript    | Search and export functionality |
| Bootstrap     | Responsive UI components        |

## How It Works

1. The user enters a website URL.
2. The user selects an extraction type.
3. Flask receives the submitted request.
4. Requests fetches the website's HTML content.
5. BeautifulSoup parses the HTML.
6. The selected extraction function processes the content.
7. Extracted results are displayed on the webpage.
8. Users can search and export the extracted data.

## Project Structure

```text
cognifyz/
│
├── app.py
├── scraper.py
├── requirements.txt
├── README.md
├── .gitignore
├── test_scraper.py
│
├── templates/
│   ├── index.html
│   └── results.html
│
└── static/
    ├── css/
    │   └── style.css
    │
    └── js/
        └── script.js
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Open the Project Folder

```bash
cd cognifyz
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

## How to Use

1. Open the application in your browser.
2. Enter the website URL.
3. Select the extraction type.
4. If you select Custom Extraction, enter a CSS selector.
5. Click the Extract button.
6. Search through the extracted results.
7. Export the data in CSV or JSON format.

## Supported Extraction Types

| Extraction Type | Description                          |
| --------------- | ------------------------------------ |
| Title           | Website title and description        |
| Headings        | H1, H2, and H3 headings              |
| Links           | Website hyperlinks                   |
| Images          | Image URLs and alternative text      |
| Tables          | HTML table data                      |
| Custom          | Extract elements using CSS selectors |

## CSS Selector Examples

| Selector        | Purpose                                     |
| --------------- | ------------------------------------------- |
| `h1`            | Select all H1 headings                      |
| `p`             | Select all paragraphs                       |
| `.container`    | Select elements with the container class    |
| `#main-content` | Select the element with the main-content ID |
| `a`             | Select all links                            |

## Security and Limitations

- Only HTTP and HTTPS URLs are supported.
- Non-public IP addresses and local network destinations are blocked.
- Requests have a timeout limit.
- Response downloads are limited to 5 MB.
- Redirect destinations are validated.
- Some websites may block automated requests or require JavaScript to load their content.
- This project is intended for educational and development purposes. Always respect website terms of service and scraping policies.

## Development

The application uses Flask's development server for local execution.

**Note:** Debug mode is intended for local development only. Disable debug mode before deploying the application publicly.

## Author

**Anugrah Narayan Pal**

Developed as a Python web scraping project.
