"""Read-only TMDB movie lookup for the personal prototype."""
import argparse
import http.client
import json
import os
from pathlib import Path
import re
import ssl
import sys


def token():
    key = "TMDB_READ_ACCESS_TOKEN"
    value = os.getenv(key, "")
    path = Path(__file__).with_name(".env")
    if not value and path.is_file():
        for line in path.read_text().splitlines():
            if line.startswith(key + "="):
                value = line.split("=", 1)[1].strip()
                break
    if not re.fullmatch(r"[A-Za-z0-9._~-]+", value):
        raise ValueError("Set TMDB_READ_ACCESS_TOKEN in .env.")
    return value


def request(path):
    auth = token()
    context = ssl.create_default_context()
    # Some macOS Python installations lack a default CA bundle.
    if sys.platform == "darwin" and not context.get_ca_certs() and not os.getenv("SSL_CERT_FILE"):
        context.load_verify_locations(cafile="/etc/ssl/cert.pem")
    connection = http.client.HTTPSConnection("api.themoviedb.org", timeout=15, context=context)
    try:
        connection.request("GET", "/3/" + path,
                           headers={"Authorization": "Bearer " + auth})
        response = connection.getresponse()
        if response.status != 200:
            raise ValueError(f"TMDB returned HTTP {response.status}.")
        data = json.load(response)
    finally:
        connection.close()
    if not isinstance(data, dict):
        raise ValueError("Unexpected TMDB response.")
    return data


REVENUE = "revenue (original run unverified)"


def amount(value):
    return value if type(value) is int and value > 0 else None


def lookup(movie_id):
    data = request(f"movie/{movie_id}?append_to_response=credits")
    if data.get("id") != movie_id:
        raise ValueError("Unexpected TMDB movie response.")
    credits = data.get("credits") or {}
    return {
        "source": f"https://www.themoviedb.org/movie/{movie_id}",
        "title": data.get("title"),
        "original_title": data.get("original_title"),
        "release_date": data.get("release_date"),
        "genres": [g["name"] for g in data.get("genres") or []],
        "synopsis": data.get("overview") or None,
        "budget": amount(data.get("budget")),
        REVENUE: amount(data.get("revenue")),
        "cast": [p["name"] for p in credits.get("cast", [])[:5]],
        "directors": [p["name"] for p in credits.get("crew", [])
                      if p.get("job") == "Director"],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("movie_id", type=int, nargs="?", default=49047)
    args = parser.parse_args()
    if args.movie_id <= 0:
        parser.error("Expected a positive TMDB movie ID.")
    try:
        print(json.dumps(lookup(args.movie_id), indent=2, ensure_ascii=False))
    except (OSError, http.client.HTTPException, json.JSONDecodeError,
            UnicodeError, AttributeError, KeyError, TypeError):
        sys.exit("TMDB request failed. Check network access and response format.")
    except ValueError as error:
        sys.exit(str(error))
