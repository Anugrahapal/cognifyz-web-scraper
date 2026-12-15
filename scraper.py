import ipaddress
import socket
import requests
import soupsieve
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

# Browser-like request headers.
HEADERS = {"User-Agent": "Mozilla/5.0 (educational web scraping project)"}

# Security and request limits.
MAX_REDIRECTS = 5
MAX_RESPONSE_SIZE = 5 * 1024 * 1024
REQUEST_TIMEOUT = 10

# Allowed HTTP ports.
ALLOWED_PORTS = {"http": 80, "https": 443}


# Validate URL and block private or unsafe destinations.
def validate_url(url):
    try:
        parsed_url = urlparse(url)
        hostname = parsed_url.hostname
        if (
            parsed_url.scheme not in ("http", "https")
            or not hostname
            or " " in url
            or parsed_url.username
            or parsed_url.password
        ):
            return False
        port = parsed_url.port
        if port is not None and port != ALLOWED_PORTS[parsed_url.scheme]:
            return False
        # Resolve hostname into IP addresses.
        addresses = socket.getaddrinfo(
            hostname, port or ALLOWED_PORTS[parsed_url.scheme], type=socket.SOCK_STREAM
        )
        if not addresses:
            return False
        # Reject private, local and non-public IP addresses.
        for address in addresses:
            ip = ipaddress.ip_address(address[4][0])
            if not ip.is_global:
                return False
        return True
    except (ValueError, socket.gaierror, OSError):
        return False


# Fetch website HTML and convert it into a BeautifulSoup object.
def fetch_page(url):
    # Add HTTPS if the user does not provide a scheme.
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
    # Initial URL validation.
    if not validate_url(url):
        return None, (
            "Invalid or unsafe website URL. " "Please enter a valid public website URL."
        )
    try:
        # Disable environment-based proxy settings.
        with requests.Session() as session:
            session.headers.update(HEADERS)
            session.trust_env = False
            current_url = url
            # Handle redirects manually.
            for redirect_count in range(MAX_REDIRECTS + 1):
                response = session.get(
                    current_url,
                    timeout=REQUEST_TIMEOUT,
                    allow_redirects=False,
                    stream=True,
                )
                try:
                    # Handle redirects.
                    if response.is_redirect or response.is_permanent_redirect:
                        location = response.headers.get("Location")
                        if not location:
                            return None, ("The website returned an invalid redirect.")
                        if redirect_count >= MAX_REDIRECTS:
                            return None, (
                                "The website redirected too many times. "
                                "Please try another URL."
                            )
                        next_url = urljoin(current_url, location)
                        # Validate every redirect destination.
                        if not validate_url(next_url):
                            return None, (
                                "The website redirected to an unsafe destination."
                            )
                        current_url = next_url
                        continue
                    # Check HTTP response.
                    response.raise_for_status()
                    # Check declared response size.
                    content_length = response.headers.get("Content-Length")
                    if content_length:
                        try:
                            content_length = int(content_length)
                        except ValueError:
                            return None, (
                                "The website returned an invalid response size."
                            )
                        if content_length < 0:
                            return None, (
                                "The website returned an invalid response size."
                            )
                        if content_length > MAX_RESPONSE_SIZE:
                            return None, (
                                "The webpage is too large to process. "
                                "Maximum allowed size is 5 MB."
                            )
                    # Download response in small chunks.
                    content = []
                    downloaded_size = 0
                    for chunk in response.iter_content(chunk_size=64 * 1024):
                        if not chunk:
                            continue
                        downloaded_size += len(chunk)
                        # Stop downloading if size exceeds the limit.
                        if downloaded_size > MAX_RESPONSE_SIZE:
                            return None, (
                                "The webpage is too large to process. "
                                "Maximum allowed size is 5 MB."
                            )
                        content.append(chunk)
                    # Convert downloaded bytes into HTML text.
                    html = b"".join(content).decode(
                        response.encoding or "utf-8", errors="replace"
                    )
                    soup = BeautifulSoup(html, "html.parser")
                    return soup, response.url
                finally:
                    response.close()
    except requests.exceptions.Timeout:
        return None, (
            "The website is taking too long to respond. " "Please try again later."
        )
    except requests.exceptions.HTTPError as error:
        status_code = error.response.status_code
        if status_code == 400:
            message = "The website rejected the request (400)."
        elif status_code == 401:
            message = "Authentication is required to access this website."
        elif status_code == 403:
            message = "Access denied. " "This website does not allow the request."
        elif status_code == 404:
            message = "The requested webpage was not found. " "Please check the URL."
        elif status_code == 429:
            message = "Too many requests. " "Please wait before trying again."
        elif status_code >= 500:
            message = (
                "The website server is currently unavailable. "
                "Please try again later."
            )
        else:
            message = f"Unable to access the website (HTTP {status_code})."
        return None, message
    except requests.exceptions.ConnectionError:
        return None, (
            "Unable to connect to this website. "
            "Please check the URL and your internet connection."
        )
    except requests.exceptions.TooManyRedirects:
        return None, (
            "The website redirected too many times. " "Please try another URL."
        )
    except requests.exceptions.RequestException:
        return None, (
            "Something went wrong while accessing the website. " "Please try again."
        )


# Remove extra spaces and newlines from text.
def clean(text):
    return " ".join(text.split())


# Extract page title and meta description.
def get_title(soup, url):
    title = (
        soup.title.get_text(separator=" ", strip=True)
        if soup.title
        else "No title found"
    )
    meta = soup.find("meta", attrs={"name": "description"})
    description = meta.get("content", "") if meta else "No description found"
    return [{"Title": clean(title)}, {"URL": url}, {"Description": clean(description)}]


# Extract H1, H2 and H3 headings from a webpage.
def get_headings(soup, url):
    headings = []
    for tag in ["h1", "h2", "h3"]:
        elements = soup.find_all(tag)
        for element in elements:
            text = clean(element.get_text())
            if text:
                headings.append({"Tag": tag.upper(), "Heading": text})
    return headings


# Extract all links from a webpage.
def get_links(soup, url):
    links = []
    for element in soup.find_all("a", href=True):
        text = clean(element.get_text())
        link = urljoin(url, element["href"])
        links.append({"Text": text if text else "No text", "URL": link})
    return links


# Extract all images from a webpage.
def get_images(soup, url):
    images = []
    for element in soup.find_all("img", src=True):
        alt = clean(element.get("alt", ""))
        image_url = urljoin(url, element["src"])
        images.append(
            {"Alt Text": alt if alt else "No alt text", "Image URL": image_url}
        )
    return images


# Extract table data from a webpage.
def get_tables(soup, url):
    tables = []
    for table in soup.find_all("table"):
        rows = []
        for row in table.find_all("tr"):
            columns = row.find_all(["th", "td"])
            row_data = [clean(column.get_text()) for column in columns]
            if row_data:
                rows.append(row_data)
        if rows:
            tables.append({"URL": url, "Rows": rows})
    return tables


# Extract elements using a custom CSS selector.
def get_custom(soup, selector):
    try:
        elements = soup.select(selector)
    except soupsieve.SelectorSyntaxError:
        raise ValueError("Invalid CSS selector. " "Please enter a valid CSS selector.")
    results = []
    for element in elements:
        text = clean(element.get_text())
        if text:
            results.append({"Tag": element.name, "Text": text})
    return results


# Available extraction methods.
EXTRACTORS = {
    "title": get_title,
    "headings": get_headings,
    "links": get_links,
    "images": get_images,
    "tables": get_tables,
    "custom": get_custom,
}
