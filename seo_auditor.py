import requests
import csv
import concurrent.futures
import time

# CONFIGURATION
INPUT_FILE = 'urls.txt'      # File containing your list of URLs (one per line)
OUTPUT_FILE = 'results.csv'  # Output file name
MAX_THREADS = 10             # Number of parallel checks (Increase for speed, decrease if errors)
TIMEOUT = 5                  # Seconds to wait for a page to load before giving up

# We use a custom User-Agent so servers don't block us thinking we are a bot
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
}

def check_url(url):
    """
    Checks a single URL and returns a dictionary of data.
    """
    url = url.strip()
    if not url: 
        return None
    
    # Ensure URL has http/https
    if not url.startswith('http'):
        url = 'https://' + url

    try:
        # The actual request
        response = requests.get(url, headers=HEADERS, timeout=TIMEOUT, allow_redirects=True)
        
        return {
            'URL': url,
            'Status': response.status_code,
            'Final URL': response.url, # Useful to see if it redirected
            'Time (ms)': round(response.elapsed.total_seconds() * 1000, 2),
            'Error': ''
        }
    except requests.exceptions.Timeout:
        return {'URL': url, 'Status': 'Timeout', 'Final URL': '', 'Time (ms)': '', 'Error': 'Timed out'}
    except requests.exceptions.ConnectionError:
        return {'URL': url, 'Status': 'Error', 'Final URL': '', 'Time (ms)': '', 'Error': 'Connection Error'}
    except Exception as e:
        return {'URL': url, 'Status': 'Error', 'Final URL': '', 'Time (ms)': '', 'Error': str(e)}

def main():
    print(f"🚀 Starting SEO Audit on {INPUT_FILE}...")
    start_time = time.time()
    
    # Read URLs from file
    try:
        with open(INPUT_FILE, 'r') as f:
            urls = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"Error: Could not find {INPUT_FILE}. Please create it and add URLs.")
        return

    results = []
    
    # ThreadPoolExecutor handles the multitasking
    with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_THREADS) as executor:
        # Submit all tasks to the pool
        future_to_url = {executor.submit(check_url, url): url for url in urls}
        
        # Process results as they finish
        completed_count = 0
        for future in concurrent.futures.as_completed(future_to_url):
            data = future.result()
            if data:
                results.append(data)
                completed_count += 1
                print(f"[{completed_count}/{len(urls)}] Checked: {data['URL']} -> {data['Status']}")

    # Save to CSV
    if results:
        keys = results[0].keys()
        with open(OUTPUT_FILE, 'w', newline='', encoding='utf-8') as f:
            dict_writer = csv.DictWriter(f, fieldnames=keys)
            dict_writer.writeheader()
            dict_writer.writerows(results)
            
    duration = round(time.time() - start_time, 2)
    print(f"\n✅ Done! Checked {len(urls)} URLs in {duration} seconds.")
    print(f"📄 Results saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    main()