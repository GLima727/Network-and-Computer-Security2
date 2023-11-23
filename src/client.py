import requests

def connect():
    url = 'http://localhost:5000/restaurant'  

    response = requests.get(url)

    if response.status_code == 200:
    else:
        print(f"Failed to retrieve users. Status code: {response.status_code}")

if __name__ == "__main__":
    connect()