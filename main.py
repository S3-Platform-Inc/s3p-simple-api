import uvicorn
from dotenv import load_dotenv

def main():
    uvicorn.run("src.app:app", host="0.0.0.0", port=80, reload=True, proxy_headers=True)

if __name__ == "__main__":
    load_dotenv()
    main()
