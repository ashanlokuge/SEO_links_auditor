# SEO Link Auditor 🚀

A fast, multi-threaded Python script to audit a list of URLs for HTTP status codes, redirects, and response times. Perfect for checking broken links or analyzing redirect chains in bulk.

## Features

*   **Multi-threaded**: Checks multiple URLs in parallel for high speed.
*   **Detailed Output**: Records Status Code, Final URL (for redirects), Response Time, and Errors.
*   **CSV Export**: Automatically saves results to `results.csv`.
*   **Custom User-Agent**: Mimics a real browser to avoid being blocked.
*   **Robust Error Handling**: Handles timeouts and connection errors gracefully.

## Prerequisites

*   Python 3.x
*   `requests` library

## Installation

1.  Clone the repository:
    ```bash
    git clone https://github.com/ashanlokuge/SEO_links_auditor.git
    cd SEO_links_auditor
    ```

2.  Install the required Python package:
    ```bash
    pip install requests
    ```

## Usage

1.  Create a file named `urls.txt` in the same directory.
2.  Add the URLs you want to check, one per line. Example:
    ```text
    google.com
    https://github.com
    example.com
    non-existent-site.com
    ```
3.  Run the script:
    ```bash
    python seo_auditor.py
    ```

## Output

The script will generate a `results.csv` file with the following columns:

*   **URL**: The original URL checked.
*   **Status**: HTTP status code (e.g., 200, 404, 500) or error type.
*   **Final URL**: The URL after any redirects (useful for checking redirect chains).
*   **Time (ms)**: Response time in milliseconds.
*   **Error**: Description of any error that occurred (e.g., Timeout, Connection Error).

## Example

**Input (`urls.txt`)**:
```
google.com
github.com
```

**Output (`results.csv`)**:
```csv
URL,Status,Final URL,Time (ms),Error
https://google.com,200,https://www.google.com/,150.23,
https://github.com,200,https://github.com/,320.45,
```

## License

This project is open source and available under the [MIT License](LICENSE).
