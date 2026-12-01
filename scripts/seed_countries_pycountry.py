#!/usr/bin/env python3
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pycountry
from app.core.database import SessionLocal
from app.models.configuration import Country


def seed_countries():
    db = SessionLocal()

    print("🌍 Fetching country data from pycountry...")

    count_added = 0
    count_skipped = 0

    for country in pycountry.countries:
        # Skip countries without a 2-letter code
        if not hasattr(country, 'alpha_2') or not country.alpha_2:
            continue

        country_code = country.alpha_2
        country_name = country.name
        country_code_3 = getattr(country, 'alpha_3', '')

        # Get phone code from another source (pycountry doesn't provide phone codes)
        # We'll fetch from an API or set it later
        phone_code = ""

        # Check if country already exists
        existing = db.query(Country).filter(
            Country.iso_code_2 == country_code
        ).first()

        if existing:
            count_skipped += 1
            continue

        country_entry = Country(
            name=country_name,
            iso_code_2=country_code,
            iso_code_3=country_code_3,
            phone_code=phone_code,
            is_active=True
        )
        db.add(country_entry)
        count_added += 1

        if count_added % 10 == 0:
            print(f"✅ Added {count_added} countries so far...")

    db.commit()
    db.close()

    print("\n" + "=" * 50)
    print(f"✅ Countries seeded successfully!")
    print(f"   ➜ Added: {count_added} countries")
    print(f"   ➜ Skipped: {count_skipped} countries (already existed)")
    print("=" * 50)


if __name__ == "__main__":
    seed_countries()
