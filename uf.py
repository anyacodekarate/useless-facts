import requests

url="https://uselessfacts.jsph.pl/random.json?language=en"

def get_random_facts():
    response=requests.get(url)
    if response.status_code==200:
        fact_data=response.json()
        print(f"Did you know?{fact_data['text']}")
    else:
        print("Failed to fetch data")
    
while True:
    user_input=input("PRESS ENTER TO GET USELESS RANDOM FACT OR TYPE 'q'to quit")
    if user_input.lower()=='q':
        break
    get_random_facts()
