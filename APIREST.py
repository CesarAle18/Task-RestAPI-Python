import requests
import json

class APIClient:
    def __init__(self, base_url="https://jsonplaceholder.typicode.com"):
        self.base_url = base_url

    def basic_get_request(self):
        try:
            url = f"{self.base_url}/posts/1"
            response = requests.get(url, timeout=(5, 10)) 

            if response.status_code == 200:
                data = response.json()
                print(f"GET Request Successful!")
                print(f"Title: {data['title']}")
                print(f"Body: {data['body']}")
            else:
                print(f"GET Request Failed with status code: {response.status_code}")

        except Exception as e:
            print(f"An error occurred: {e}")

    def basic_post_request(self):
        try:
            new_data = {
                "title": "My First Post",
                "body": "My First Post Body with Python",
                "userId": 1
            }

            url = f"{self.base_url}/posts"
            response = requests.post(url, json=new_data, timeout=(5, 10)) 

            if response.status_code == 201:
                response_data = response.json()
                print(f"POST Request Successful!")
                print(f"ID: {response_data['id']}")
                print(f"Title: {response_data['title']}")
            else:
                print(f"POST Request Failed with status code: {response.status_code}")

        except Exception as e:
            print(f"An error occurred: {e}")

    def basic_error_handling(self):
        try:
            url = f"{self.base_url}/invalid_endpoint"
            response = requests.get(url, timeout=5)

            if response.status_code == 200:
                data = response.json()
                print(f"Request Successful!: ")
            elif response.status_code == 404:
                print(f"Error 404: Resource not found.")
            else:
                print(f"Error: Received status code {response.status_code}")
            
        except requests.exceptions.Timeout:
            print("Request timed out. Please try again later.")
        except requests.exceptions.ConnectionError:
            print("Connection error. Please check your internet connection.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    print("Executing Basic API Request:")
    print("==============================")

    api_client = APIClient()
    
    api_client.basic_get_request()
    api_client.basic_post_request()
    api_client.basic_error_handling()