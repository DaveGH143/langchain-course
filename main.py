
from dotenv import load_dotenv
import os

load_dotenv() # check for .env and load all variables




def main():
    print("Hello from lang-prac!")
    print(os.environ.get("OPENAI_API_KEY"))

if __name__ == "__main__":
    main()
