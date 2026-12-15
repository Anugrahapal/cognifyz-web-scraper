from flask import Flask, render_template, request
from urllib.parse import urlparse
from scraper import fetch_page, EXTRACTORS

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/extract", methods=["POST"])
def extract():

    url = request.form.get("url", "").strip()
    extraction_type = request.form.get("extractor", "").strip()
    selector = request.form.get("selector", "").strip()

    # Check whether URL is empty.
    if not url:
        return render_template("results.html", error="Please enter a website URL.")

    # Check whether extraction type is valid.
    if extraction_type not in EXTRACTORS:
        return render_template(
            "results.html", error="Please select a valid extraction type."
        )

    # Add HTTPS if the user does not provide a scheme.
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    # Validate the URL before sending a request.
    try:
        parsed_url = urlparse(url)
        hostname = parsed_url.hostname
        if (
            parsed_url.scheme not in ("http", "https")
            or not hostname
            or "." not in hostname
            or " " in url
        ):
            raise ValueError("Invalid URL")
    except ValueError:
        return render_template(
            "results.html",
            error=(
                "Invalid website URL. " "Please enter a valid URL, such as example.com."
            ),
        )
    # Check CSS selector for custom extraction.
    if extraction_type == "custom" and not selector:
        return render_template("results.html", error="Please enter a CSS selector.")

    # Fetch website data.
    soup, result = fetch_page(url)
    if soup is None:
        return render_template("results.html", error=result)

    # Run the selected extractor.
    try:
        if extraction_type == "custom":
            data = EXTRACTORS[extraction_type](soup, selector)
        else:
            data = EXTRACTORS[extraction_type](soup, result)
    except ValueError as error:
        return render_template("results.html", error=str(error))
    except Exception:
        return render_template(
            "results.html",
            error=(
                "Unable to extract data from this website. "
                "Please check your selection and try again."
            ),
        )
    # Display extracted results.
    return render_template(
        "results.html", data=data, url=result, extraction_type=extraction_type
    )


if __name__ == "__main__":
    app.run(debug=True)
