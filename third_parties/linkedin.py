import os
import requests
from dotenv import load_dotenv

load_dotenv()

def scrape_linkedIn_profile(ln_profile_url:str, mock = False):
    if mock:
        linkedIn_scrapin_data_url = "https://gist.githubusercontent.com/emarco177/859ec7d786b45d8e3e3f688c6c9139d8/raw/32f3c85b9513994c572613f2c8b376b633bfc43f/eden-marco-scrapin.json"
        response = requests.get(linkedIn_scrapin_data_url, timeout=10)
        data = response.json().get("person")
        data = {
            k: v
            for k, v in data.items()
            if v not in ([], "", "", None) and k not in ["certifications"]
        }
        return data




if __name__ == "__main__":
    print(
        scrape_linkedIn_profile(
        ln_profile_url= "https://www.linkedin.com/in/sudhir-kulat007/", mock= True
        )
    )