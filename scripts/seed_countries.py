#!/usr/bin/env python3
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.core.database import SessionLocal
from app.models.configuration import Country, Region


def seed_countries():
    db = SessionLocal()

    countries_data = [
        {"name": "Tanzania", "iso_code_2": "TZ", "iso_code_3": "TZA", "phone_code": "+255"},
        {"name": "Kenya", "iso_code_2": "KE", "iso_code_3": "KEN", "phone_code": "+254"},
        {"name": "Uganda", "iso_code_2": "UG", "iso_code_3": "UGA", "phone_code": "+256"},
        {"name": "Rwanda", "iso_code_2": "RW", "iso_code_3": "RWA", "phone_code": "+250"},
        {"name": "South Africa", "iso_code_2": "ZA", "iso_code_3": "ZAF", "phone_code": "+27"},
        {"name": "Nigeria", "iso_code_2": "NG", "iso_code_3": "NGA", "phone_code": "+234"},
        {"name": "Ghana", "iso_code_2": "GH", "iso_code_3": "GHA", "phone_code": "+233"},
        {"name": "United Arab Emirates", "iso_code_2": "AE", "iso_code_3": "ARE", "phone_code": "+971"},
        {"name": "Saudi Arabia", "iso_code_2": "SA", "iso_code_3": "SAU", "phone_code": "+966"},
        {"name": "Qatar", "iso_code_2": "QA", "iso_code_3": "QAT", "phone_code": "+974"},
    ]

    for data in countries_data:
        existing = db.query(Country).filter(Country.iso_code_2 == data["iso_code_2"]).first()
        if existing:
            print(f"⚠️  Country already exists: {data['name']}")
            continue
        country = Country(**data)
        db.add(country)
        print(f"✅ Added country: {data['name']}")

    db.commit()
    print("✅ Countries seeded successfully!")

    # Seed regions for Tanzania
    tz = db.query(Country).filter(Country.iso_code_2 == "TZ").first()
    if tz:
        regions = [
            "Arusha", "Dar es Salaam", "Dodoma", "Geita", "Iringa", "Kagera",
            "Katavi", "Kigoma", "Kilimanjaro", "Lindi", "Manyara", "Mara",
            "Mbeya", "Morogoro", "Mtwara", "Mwanza", "Njombe", "Pemba North",
            "Pemba South", "Pwani", "Rukwa", "Ruvuma", "Shinyanga", "Simiyu",
            "Singida", "Songwe", "Tabora", "Tanga", "Zanzibar North",
            "Zanzibar South", "Zanzibar West"
        ]
        for name in regions:
            existing = db.query(Region).filter(Region.name == name, Region.country_id == tz.id).first()
            if existing:
                continue
            region = Region(country_id=tz.id, name=name)
            db.add(region)
            print(f"✅ Added region: {name}")
        db.commit()
        print("✅ Regions seeded for Tanzania!")
    else:
        print("⚠️  Tanzania not found, skipping regions")

    db.close()


if __name__ == "__main__":
    seed_countries()
