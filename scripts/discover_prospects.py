#!/usr/bin/env python3
"""Discover OSM-mapped home-service businesses near Athens, Georgia.

This script only queries OpenStreetMap's public Overpass API. It does not scrape
business websites, send messages, or infer that a business wants to be contacted.
Every candidate must be manually checked before outreach.
"""
from __future__ import annotations

import datetime as dt
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

LAT = 33.9519
LON = -83.3576
RADIUS_METERS = 30_000
ENDPOINT = "https://overpass-api.de/api/interpreter"
OUTPUT = Path("prospects/osm_candidates.json")

CRAFT_VALUES = [
    "cleaning", "gardener", "landscaper", "painter", "carpenter",
    "handyman", "roofer", "plumber", "electrician", "window_construction",
    "floorer", "glazier", "locksmith", "pest_control", "tiler",
]

def build_query() -> str:
    craft_regex = "|".join(re.escape(v) for v in CRAFT_VALUES)
    return f"""
[out:json][timeout:45];
(
  nwr(around:{RADIUS_METERS},{LAT},{LON})["name"]["craft"~"^({craft_regex})$"];
  nwr(around:{RADIUS_METERS},{LAT},{LON})["name"]["office"~"^(property_management)$"];
  nwr(around:{RADIUS_METERS},{LAT},{LON})["name"]["service"~"^(pressure_washing|cleaning|lawn_care)$"];
);
out center tags;
""".strip()

def fetch_overpass(query: str) -> dict:
    payload = urllib.parse.urlencode({"data": query}).encode("utf-8")
    request = urllib.request.Request(
        ENDPOINT,
        data=payload,
        headers={
            "User-Agent": "LeadLatchProspectFinder/0.1 (public GitHub project; weekly low-volume query)",
            "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
            "Accept": "application/json",
        },
        method="POST",
    )
    last_error = None
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                return json.loads(response.read().decode("utf-8"))
        except Exception as exc:  # network and rate-limit failures
            last_error = exc
            if attempt < 2:
                time.sleep(8 * (attempt + 1))
    raise RuntimeError(f"Overpass request failed after 3 attempts: {last_error}")

def get_value(tags: dict, *keys: str) -> str:
    for key in keys:
        value = tags.get(key)
        if value and str(value).strip():
            return str(value).strip()
    return ""

def candidate_from_element(element: dict) -> dict:
    tags = element.get("tags", {})
    center = element.get("center", {})
    lat = element.get("lat", center.get("lat"))
    lon = element.get("lon", center.get("lon"))
    address_parts = [
        get_value(tags, "addr:housenumber"),
        get_value(tags, "addr:street"),
        get_value(tags, "addr:city"),
        get_value(tags, "addr:state"),
        get_value(tags, "addr:postcode"),
    ]
    address = ", ".join(part for part in address_parts if part)
    website = get_value(tags, "contact:website", "website", "url")
    phone = get_value(tags, "contact:phone", "phone", "contact:mobile", "mobile")
    email = get_value(tags, "contact:email", "email")
    category = next(
        (f"{key}={tags[key]}" for key in ("craft", "service", "office") if tags.get(key)),
        "home_service",
    )
    return {
        "name": get_value(tags, "name", "brand", "operator"),
        "category": category,
        "address": address,
        "phone": phone,
        "email": email,
        "website": website,
        "opening_hours": get_value(tags, "opening_hours"),
        "latitude": lat,
        "longitude": lon,
        "osm_type": element.get("type", ""),
        "osm_id": element.get("id", ""),
        "osm_url": f"https://www.openstreetmap.org/{element.get('type','')}/{element.get('id','')}",
        "manual_review_required": True,
    }

def main() -> int:
    data = fetch_overpass(build_query())
    candidates = []
    seen = set()
    for element in data.get("elements", []):
        item = candidate_from_element(element)
        if not item["name"]:
            continue
        key = (item["name"].casefold(), item["website"].casefold(), item["osm_id"])
        if key in seen:
            continue
        seen.add(key)
        candidates.append(item)

    candidates.sort(key=lambda item: (item["category"], item["name"].casefold()))
    payload = {
        "generated_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "location": "Athens, Georgia, USA",
        "search_radius_meters": RADIUS_METERS,
        "source": "OpenStreetMap contributors via Overpass API",
        "license": "OpenStreetMap data is available under the Open Database License (ODbL); attribution is required.",
        "source_url": "https://www.openstreetmap.org/copyright",
        "candidate_count": len(candidates),
        "notice": (
            "Discovery candidates only. OSM coverage may be incomplete or outdated. "
            "Verify each business, current contact channel, service area, website form, "
            "and solicitation preferences before outreach. This script sends no messages."
        ),
        "candidates": candidates,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {len(candidates)} OSM candidate(s) to {OUTPUT}")
    return 0

if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"Prospect scan failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
