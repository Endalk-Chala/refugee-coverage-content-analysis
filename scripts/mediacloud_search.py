"""
Media Cloud search for the refugee coverage project.

What it does: runs the two case searches in Media Cloud's "United States - National"
collection, keeps only the web outlets in the sample, and writes one CSV per case
(outlet, date, headline, link).

How to run (once):
    pip install mediacloud
    python mediacloud_search.py YOUR_API_KEY

Your API key is on your profile page at search.mediacloud.org after you log in.
The two CSV files appear in the same folder as this script. Upload them to Claude.
"""
import csv
import datetime as dt
import sys

import mediacloud.api

US_NATIONAL = 34412234  # Media Cloud collection "United States - National"

# Outlets to keep, matched against each story's web address.
OUTLETS = {
    "foxnews.com": "Fox News",
    "cnn.com": "CNN",
    "msnbc.com": "MSNBC",
    "ms.now": "MSNBC",
    "npr.org": "NPR",
    "apnews.com": "AP",
    "reuters.com": "Reuters",
}

SEARCHES = {
    "afrikaner": {
        "query": '(Afrikaner* OR "white South African" OR "white South Africans" '
                 'OR "white farmer" OR "white farmers") AND (refugee* OR resettle* OR asylum)',
        "start": dt.date(2025, 1, 20),
        "end": dt.date(2026, 11, 30),
    },
    "parris": {
        "query": '"Operation PARRIS" OR (refugee* AND (Minnesota OR Minneapolis OR "St. Paul" '
                 'OR "Twin Cities")) OR (refugee* AND ("green card" OR "green cards" OR reverif* '
                 'OR "re-interview" OR reinterview* OR revet* OR "re-vet" OR "background check" '
                 'OR "already admitted"))',
        "start": dt.date(2025, 11, 1),
        "end": dt.date(2026, 11, 30),
    },
}


def outlet_for(story):
    address = (story.get("media_url") or story.get("url") or "").lower()
    for domain, name in OUTLETS.items():
        if domain in address:
            return name
    return None


def run(api_key):
    search = mediacloud.api.SearchApi(api_key)
    for case, spec in SEARCHES.items():
        total = search.story_count(spec["query"], spec["start"], spec["end"],
                                   collection_ids=[US_NATIONAL])
        print(f"{case}: Media Cloud reports {total}")
        rows, token, pages = [], None, 0
        while True:
            page, token = search.story_list(spec["query"], spec["start"], spec["end"],
                                            collection_ids=[US_NATIONAL],
                                            pagination_token=token)
            pages += 1
            for story in page:
                name = outlet_for(story)
                if name:
                    rows.append({
                        "case": case,
                        "outlet": name,
                        "publish_date": str(story.get("publish_date", ""))[:10],
                        "title": story.get("title", ""),
                        "url": story.get("url", ""),
                        "media_url": story.get("media_url", ""),
                    })
            print(f"  page {pages}: kept {len(rows)} stories so far")
            if token is None:
                break
        rows.sort(key=lambda r: (r["outlet"], r["publish_date"]))
        out = f"mediacloud_{case}.csv"
        with open(out, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else
                                    ["case", "outlet", "publish_date", "title", "url", "media_url"])
            writer.writeheader()
            writer.writerows(rows)
        print(f"  saved {len(rows)} stories to {out}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python mediacloud_search.py YOUR_API_KEY")
    run(sys.argv[1])
