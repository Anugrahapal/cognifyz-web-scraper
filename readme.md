# COGNIFYZ – Smart Web Data Extractor

COGNIFYZ is a web scraping project developed using Python. It uses Flask to provide a simple web interface where users can enter a website URL and extract different types of information from it.

The project uses Requests to fetch website content and BeautifulSoup to read and process the HTML. It also includes options to search extracted data and download the results in CSV or JSON format.

## What Can It Do?

- Extract website titles and meta descriptions.
- Collect H1, H2, and H3 headings.
- Find links available on a webpage.
- Extract image URLs and their alternative text.
- Read data from HTML tables.
- Extract specific elements using custom CSS selectors.
- Search through extracted results.
- Download results in CSV and JSON formats.
- Display useful error messages when something goes wrong.
- Validate URLs and block access to local or non-public network addresses.
- Handle request timeouts and limit downloaded response sizes.

## Technologies Used

| Technology    | How it is used                      |
| ------------- | ----------------------------------- |
| Python        | Main programming language           |
| Flask         | Handles the web application         |
| Requests      | Fetches webpage content             |
| BeautifulSoup | Parses HTML                         |
| SoupSieve     | Handles CSS selectors               |
| HTML          | Builds the webpage structure        |
| CSS           | Styles the application              |
| JavaScript    | Handles search and export features  |
| Bootstrap     | Helps create a responsive interface |

## How the Project Works

The application follows a simple process:

1. The user enters the URL of a website.
2. An extraction option is selected.
3. Flask receives the submitted form data.
4. Requests downloads the webpage content.
5. BeautifulSoup processes the HTML.
6. The selected extraction function collects the required information.
7. The extracted data is displayed on the results page.
8. The user can search the results or download them as a CSV or JSON file.

## Project Structure

```text
cognifyz-web-scraper/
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

## Getting Started

Follow these steps to run the project on your computer.

### 1. Clone the Repository

```bash
git clone https://github.com/Anugrahapal/cognifyz-web-scraper.git
```

### 2. Open the Project Folder

```bash
cd cognifyz-web-scraper
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install the Required Packages

```bash
python -m pip install -r requirements.txt
```

### 6. Start the Application

```bash
python app.py
```

Once the server starts, open your browser and visit:

```text
http://127.0.0.1:5000/
```

## Using the Application

Using COGNIFYZ is straightforward:

1. Enter the website URL in the input field.
2. Choose what information you want to extract.
3. For custom extraction, provide a CSS selector.
4. Click the Extract button.
5. View the collected information on the results page.
6. Use the search option to find specific results.
7. Download the data in CSV or JSON format if needed.

## Available Extraction Options

| Option   | What it extracts                        |
| -------- | --------------------------------------- |
| Title    | Website title and meta description      |
| Headings | H1, H2, and H3 elements                 |
| Links    | Links found on the webpage              |
| Images   | Image URLs and alternative text         |
| Tables   | Data available in HTML tables           |
| Custom   | Elements selected through CSS selectors |

## Some CSS Selector Examples

Custom extraction allows users to select specific HTML elements.

| CSS Selector    | Result                            |
| --------------- | --------------------------------- |
| `h1`            | All H1 headings                   |
| `p`             | All paragraphs                    |
| `.container`    | Elements with the container class |
| `#main-content` | Element with the main-content ID  |
| `a`             | All anchor elements               |

## Security and Limitations

Some basic security checks have been added to avoid unsafe requests.

- The application accepts HTTP and HTTPS URLs only.
- Local and non-public IP addresses are blocked.
- Request timeouts are configured to prevent requests from running indefinitely.
- Response downloads are limited to 5 MB.
- Redirect destinations are checked before following them.

There are also a few limitations. Some websites may block automated requests, while others load their content using JavaScript. Since this application works by processing downloaded HTML, it may not extract content that is loaded dynamically.

This project is intended for learning and development. Make sure to follow the website's terms of service and scraping policies when using it.

## Running Tests

The project also includes a test file named `test_scraper.py` to check different parts of the application.

Run the tests using:

```bash
python -m unittest test_scraper.py
```

## Author

**Anugrah Narayan Pal**

A Python web scraping project developed as part of practical learning and development.

## GitHub Repository

https://github.com/Anugrahapal/cognifyz-web-scraper
