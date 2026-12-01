#!/usr/bin/env python3
import sys
import os
import json
import requests
import time
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.core.database import SessionLocal
from app.models.configuration import Country


def seed_all_countries():
    db = SessionLocal()

    print("📥 Fetching country data from GitHub source...")

    # More reliable source: countries.json from GitHub
    url = "https://raw.githubusercontent.com/dr5hn/countries-states-cities-database/master/countries.json"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        data = response.json()
    except Exception as e1:
        print(f"❌ GitHub source failed: {e1}")
        print("🔄 Trying alternative source...")

        try:
            # Alternative: REST Countries with specific fields
            url2 = "https://restcountries.com/v3.1/all?fields=name,cca2,cca3,idd"
            response = requests.get(url2, timeout=30)
            response.raise_for_status()
            data = response.json()

            # Check if data is a list of objects
            if data and isinstance(data, list) and isinstance(data[0], str):
                print("❌ API returned strings, not objects. Please try again later.")
                db.close()
                return

        except Exception as e2:
            print(f"❌ Alternative source also failed: {e2}")
            print("📝 Please run the script again later.")
            db.close()
            return

    # Handle different response formats
    if isinstance(data, list) and len(data) > 0:
        if isinstance(data[0], dict):
            # Data is already in the right format
            pass
        else:
            # Data is in an unexpected format
            print("❌ Unexpected data format. Please try again later.")
            db.close()
            return

    print(f"🌍 Processing {len(data)} countries...")

    count_added = 0
    count_skipped = 0

    for item in data:
        # Handle different data formats
        if "name" in item and "iso2" in item:
            # GitHub format
            country_name = item.get("name", "Unknown")
            country_code = item.get("iso2", "")
            country_code_3 = item.get("iso3", "")
            phone_code = item.get("phone_code", "")
        else:
            # REST Countries format
            country_name = item.get("name", {}).get("common", "Unknown")
            country_code = item.get("cca2", "")
            country_code_3 = item.get("cca3", "")
            idd = item.get("idd", {})
            root = idd.get("root", "")
            suffixes = idd.get("suffixes", [])
            phone_code = root + (suffixes[0] if suffixes else "")

        if not country_code:
            print(f"⚠️  Skipping {country_name} (missing country code)")
            count_skipped += 1
            continue

        # Check if country already exists
        existing = db.query(Country).filter(
            Country.iso_code_2 == country_code
        ).first()

        if existing:
            count_skipped += 1
            continue

        # Create new country
        country = Country(
            name=country_name,
            iso_code_2=country_code,
            iso_code_3=country_code_3 or "",
            phone_code=phone_code or "",
            is_active=True
        )
        db.add(country)
        count_added += 1

        # Print progress every 10 countries
        if count_added % 10 == 0:
            print(f"✅ Added {count_added} countries so far...")

    # Commit all changes
    db.commit()
    db.close()

    print("\n" + "=" * 50)
    print(f"✅ Countries seeded successfully!")
    print(f"   ➜ Added: {count_added} countries")
    print(f"   ➜ Skipped: {count_skipped} countries (already existed)")
    print("=" * 50)


if __name__ == "__main__":
    seed_all_countries()
