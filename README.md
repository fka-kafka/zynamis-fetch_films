# fetch_films

Small utility to fetch film records from an API endpoint (for example Mockaroo).

Requirements

- Python 3.8+
- requests
- python-dotenv (if you want to load environment variables from a .env file)

Setup

1. Create a `.env` file in the project directory with the following keys:

```
URL=https://my.api/mockaroo/endpoint
MOCKAROO_API_KEY=your_api_key_here
```

2. Install dependencies (recommended in a virtualenv):

```bash
python -m pip install -r requirements.txt
```

Run

- Interactive (prompt):

```bash
python fetch_films.py
```

- From Python:

```python
from fetch_films import fetch_films
all_records = fetch_films()
names = fetch_films('movie_name')
```
