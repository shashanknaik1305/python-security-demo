import requests

def get_website():
    response = requests.get("https://example.com")
    print("Website status:", response.status_code)

if __name__ == "__main__":
    get_website()
