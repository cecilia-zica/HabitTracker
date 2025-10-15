# ====================================================
# Pixela Habit Tracker
# Author: Cecilia Zica
# Description: Tracks daily programming time using Pixela API
# ====================================================

from datetime import datetime
import requests
import os
from dotenv import load_dotenv

# === Load environment variables ===
load_dotenv()

USERNAME = os.getenv("PIXELA_USERNAME")
TOKEN = os.getenv("PIXELA_TOKEN")
GRAPH_ID = os.getenv("GRAPH_ID")

PIXELA_ENDPOINT = "https://pixe.la/v1/users"

# === 1. Create user ===
def create_user():
    user_params = {
        "token": TOKEN,
        "username": USERNAME,
        "agreeTermsOfService": "yes",
        "notMinor": "yes"
    }
    response = requests.post(url=PIXELA_ENDPOINT, json=user_params)
    print(response.text)

# === 2. Create graph ===
def create_graph():
    graph_endpoint = f"{PIXELA_ENDPOINT}/{USERNAME}/graphs"
    graph_config = {
        "id": GRAPH_ID,
        "name": "Programming Graph",
        "unit": "minutes",
        "type": "float",
        "color": "ajisai"
    }
    headers = {"X-USER-TOKEN": TOKEN}
    response = requests.post(url=graph_endpoint, json=graph_config, headers=headers)
    print(response.text)

# === 3. Add pixel (daily data) ===
def add_pixel():
    pixel_endpoint = f"{PIXELA_ENDPOINT}/{USERNAME}/graphs/{GRAPH_ID}"
    today = datetime.now().strftime("%Y%m%d")
    quantity = input("⏱️ How many minutes did you program today? ")

    pixel_data = {
        "date": today,
        "quantity": quantity
    }

    headers = {"X-USER-TOKEN": TOKEN}
    response = requests.post(url=pixel_endpoint, json=pixel_data, headers=headers)
    print(response.text)

# === 4. Update pixel ===
def update_pixel(new_quantity):
    today = datetime.now().strftime("%Y%m%d")
    pixel_endpoint = f"{PIXELA_ENDPOINT}/{USERNAME}/graphs/{GRAPH_ID}/{today}"
    headers = {"X-USER-TOKEN": TOKEN}
    new_pixel_data = {"quantity": new_quantity}
    response = requests.put(url=pixel_endpoint, json=new_pixel_data, headers=headers)
    print(response.text)

# === 5. Delete pixel ===
def delete_pixel():
    today = datetime.now().strftime("%Y%m%d")
    pixel_endpoint = f"{PIXELA_ENDPOINT}/{USERNAME}/graphs/{GRAPH_ID}/{today}"
    headers = {"X-USER-TOKEN": TOKEN}
    response = requests.delete(url=pixel_endpoint, headers=headers)
    print(response.text)

# === Run ===
if __name__ == "__main__":
    # create_user()    #  Run once only
    # create_graph()   #  Run once only
    add_pixel()        # Run daily
