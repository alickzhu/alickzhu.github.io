import json
import os
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

ENDPOINT = (
    "https://api.apify.com/v2/acts/zapticx~google-scholar-profiles-scraper/"
    "run-sync-get-dataset-items?maxTotalChargeUsd=0.002&timeout=100"
)


def fetch_profile(scholar_id, token):
    payload = {
        "authorIds": [scholar_id],
        "maxProfiles": 1,
        "maxPublicationsPerProfile": 100,
    }
    request = Request(ENDPOINT, data=json.dumps(payload).encode(), headers={
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    })
    with urlopen(request, timeout=120) as response:
        rows = json.load(response)
    if len(rows) != 1 or rows[0].get("status") != "success":
        raise ValueError("Apify did not return one successful profile")
    return rows[0]


def count(value):
    if type(value) is not int or value < 0:
        raise ValueError("Invalid Scholar count")
    return value


def parse_profile(profile, scholar_id):
    if profile["scholarId"] != scholar_id or not profile["name"]:
        raise ValueError("Unexpected Scholar profile")
    if profile["publicationsTruncated"] or not profile["publications"]:
        raise ValueError("Incomplete publication list")

    publications = {}
    for paper in profile["publications"]:
        key = paper["scholarPublicationId"]
        if not key.startswith(scholar_id + ":") or key in publications or not paper["title"]:
            raise ValueError("Invalid or duplicate publication")
        publications[key] = {
            "author_pub_id": key,
            "bib": {"title": paper["title"], "pub_year": str(paper["publicationYear"] or "")},
            "num_citations": count(paper["citationCount"]),
        }
    if len(publications) != profile["publicationCountExtracted"]:
        raise ValueError("Inconsistent publication count")

    return {
        "scholar_id": scholar_id,
        "name": profile["name"],
        "citedby": count(profile["citationsAll"]),
        "citedby5y": count(profile["citationsRecent"]),
        "hindex": count(profile["hIndexAll"]),
        "hindex5y": count(profile["hIndexRecent"]),
        "i10index": count(profile["i10IndexAll"]),
        "i10index5y": count(profile["i10IndexRecent"]),
        "publications": publications,
    }


def main():
    scholar_id = os.environ["GOOGLE_SCHOLAR_ID"].strip()
    token = os.environ["APIFY_TOKEN"].strip()
    if not scholar_id or not token:
        raise SystemExit("Set GOOGLE_SCHOLAR_ID and APIFY_TOKEN in Actions secrets.")

    results = Path("results")
    stats_file = results / "gs_data.json"
    badge_file = results / "gs_data_shieldsio.json"
    previous = json.loads(stats_file.read_text()) if stats_file.exists() else {}
    previous.pop("updated", None)
    for attempt in range(1, 4):
        try:
            profile = fetch_profile(scholar_id, token)
            author = parse_profile(profile, scholar_id)
            if previous.get("citedby") and not author["citedby"]:
                raise ValueError("Unexpected zero citations")
            break
        except (URLError, TimeoutError, ValueError) as error:
            if attempt == 3 or isinstance(error, HTTPError) and error.code in (400, 401, 402, 403, 404):
                raise
            print(f"Attempt {attempt} failed ({error}). Retrying.")
            time.sleep(15 * attempt)

    print(f"Verified {author['citedby']} citations and {len(author['publications'])} publications.")
    results.mkdir(exist_ok=True)
    if previous != author:
        author["updated"] = profile["scrapedAt"]
        stats_file.write_text(json.dumps(author, ensure_ascii=False), encoding="utf-8")
    badge = {"schemaVersion": 1, "label": "citations", "message": str(author["citedby"])}
    badge_file.write_text(json.dumps(badge), encoding="utf-8")


if __name__ == "__main__":
    main()
