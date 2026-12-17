"""Read a screened CSV shortlist and print a Markdown comparison to stdout."""
import argparse
import csv
from datetime import datetime, timezone
import html
import http.client
import json
import re
import sys
from urllib.parse import urlencode

import tmdb


def shortlist(stream):
    rows = csv.reader(stream, strict=True)
    if next(rows, None) != ["title", "year", "reason"]:
        raise ValueError("Expected CSV header title,year,reason")
    candidates = []
    for row in rows:
        if not row:
            continue
        if len(row) != 3 or not all(field.strip() for field in row):
            raise ValueError(f"Missing or extra field on line {rows.line_num}")
        title, year, reason = map(str.strip, row)
        if not re.fullmatch("[0-9]{4}", year):
            raise ValueError(f"Expected a four-digit year on line {rows.line_num}")
        candidates.append((title, year, reason))
    if not candidates:
        raise ValueError("No candidates supplied.")
    return candidates


def matches(movie, title, year):
    names = [movie.get(key) for key in ("title", "original_title")]
    return (str(movie.get("release_date")).startswith(year + "-")
            and any(isinstance(n, str) and n.strip().casefold() == title.casefold()
                    for n in names))


def resolve(title, year):
    query = urlencode({"query": title, "primary_release_year": year})
    result = tmdb.request("search/movie?" + query)
    pages = result["total_pages"]
    if pages > 10:
        raise ValueError("Over 10 search pages, review manually")
    ids = {m["id"] for m in result["results"] if matches(m, title, year)}
    for page in range(2, pages + 1):
        result = tmdb.request(f"search/movie?{query}&page={page}")
        if result["page"] != page or result["total_pages"] != pages:
            raise ValueError("Search changed during lookup")
        ids.update(m["id"] for m in result["results"] if matches(m, title, year))
    if not ids:
        raise ValueError("No exact title and year match")
    if len(ids) != 1:
        raise ValueError("Ambiguous title and year")
    movie_id = ids.pop()
    if type(movie_id) is not int or movie_id <= 0:
        raise ValueError("Invalid movie ID")
    return movie_id


def cell(value):
    if isinstance(value, list):
        value = ", ".join(value)
    if isinstance(value, int):
        return f"{value:,}"
    text = html.escape(" ".join((value or "Unknown").split()))
    return text.replace(chr(92), "&#92;").replace("|", "&#124;")


def report(candidates):
    print("TMDB v3 · retrieved", datetime.now(timezone.utc).isoformat(timespec="seconds"))
    print("Revenue window, currency and US release eligibility unverified.\n")
    print("| Candidate | Reason | Status | Source | Budget | Revenue | Genres | Director | Cast | Synopsis |")
    print("|" + "---|" * 10)
    seen = {}
    searches = {}
    failed = False
    for title, year, reason in candidates:
        source = "—"
        fields = ["—"] * 6
        try:
            key = (title.casefold(), year)
            if key not in searches:
                searches[key] = resolve(title, year)
            movie_id = searches[key]
            source = f"[TMDB {movie_id}](https://www.themoviedb.org/movie/{movie_id})"
            if movie_id in seen:
                status = "Duplicate of " + cell(seen[movie_id])
            else:
                movie = tmdb.lookup(movie_id)
                if not matches(movie, title, year):
                    raise ValueError("Movie details disagree with search")
                fields = [cell(movie[k]) for k in
                          ("budget", tmdb.REVENUE, "genres", "directors", "cast", "synopsis")]
                seen[movie_id] = title
                status = "Matched"
        except (OSError, http.client.HTTPException, KeyError, TypeError,
                AttributeError, UnicodeError, json.JSONDecodeError):
            status = "Network or response error"
            failed = True
        except ValueError as error:
            status = cell(str(error))
            failed = True
        print("| " + " | ".join([cell(f"{title} ({year})"), cell(reason),
                                 status, source, *fields]) + " |")
    print(f"\n{len(seen)} distinct matches from {len(candidates)} candidates.")
    return int(failed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=argparse.FileType("r", encoding="utf-8-sig"),
                        help="CSV path or - for standard input")
    args = parser.parse_args()
    try:
        with args.csv_file as stream:
            candidates = shortlist(stream)
        tmdb.token()
    except (ValueError, OSError, csv.Error) as error:
        parser.error(str(error))
    return report(candidates)


if __name__ == "__main__":
    sys.exit(main())
