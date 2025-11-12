"""fetch_films

Small utility to fetch film records from an API endpoint (for example,
Mockaroo). The module reads ``URL`` and ``MOCKAROO_API_KEY`` from the
environment (use a ``.env`` file with python-dotenv if helpful).

This file intentionally keeps behavior minimal: call :func:`fetch_films` to
retrieve the JSON response, or run the module as a script to be prompted for a
single filter key.
"""

import os
import requests
from typing import Optional
from dotenv import load_dotenv


load_dotenv()


def fetch_films(filter: Optional[str]):
    """Fetch films from the configured API endpoint.

    Args:
        filter: Optional key name. When provided, the function returns a list of
            values equal to that key for each record in the response. When not
            provided, the full JSON-decoded response is returned.

    Returns:
        - If `filter` is provided: a list of values extracted from each record
          (list may contain KeyError if a record lacks the requested key).
        - Otherwise: the JSON-decoded response (typically a list of dicts).
        - On network or HTTP error: a dict with keys "message" and "details".

    """
    url = os.getenv("URL")
    mockaroo_api_key = os.getenv("MOCKAROO_API_KEY")
    headers = {
        "X-API-Key": mockaroo_api_key
    }

    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        # print(response.json())

        filtered_response = []
        if filter:
            response_list: list[dict[str, str]] = response.json()
            for item in response_list:
                filtered_response.append(item[filter])
            # print(filtered_response)
            return filtered_response

        return response.json()
    except requests.exceptions.RequestException as error:
        return {
            "message": "An error occured while fetching your data.",
            "details": f"{error}"
        }


if __name__ == "__main__":
    filter = input(
        "What do you want to filter by?\nid, movie_name, movie_genre, director, also_dop, budget or box_office: ")
    fetch_films(filter)
