#!/usr/bin/env python3
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.core.database import SessionLocal
from app.models.configuration import Country


def seed_countries():
    db = SessionLocal()

    countries = [
        {"name": "Tanzania", "iso_code_2": "TZ", "iso_code_3": "TZA", "phone_code": "+255"},
        {"name": "Kenya", "iso_code_2": "KE", "iso_code_3": "KEN", "phone_code": "+254"},
        {"name": "Uganda", "iso_code_2": "UG", "iso_code_3": "UGA", "phone_code": "+256"},
        {"name": "Rwanda", "iso_code_2": "RW", "iso_code_3": "RWA", "phone_code": "+250"},
        {"name": "Burundi", "iso_code_2": "BI", "iso_code_3": "BDI", "phone_code": "+257"},
        {"name": "South Africa", "iso_code_2": "ZA", "iso_code_3": "ZAF", "phone_code": "+27"},
        {"name": "Nigeria", "iso_code_2": "NG", "iso_code_3": "NGA", "phone_code": "+234"},
        {"name": "Ghana", "iso_code_2": "GH", "iso_code_3": "GHA", "phone_code": "+233"},
        {"name": "United Arab Emirates", "iso_code_2": "AE", "iso_code_3": "ARE", "phone_code": "+971"},
        {"name": "Saudi Arabia", "iso_code_2": "SA", "iso_code_3": "SAU", "phone_code": "+966"},
        {"name": "Qatar", "iso_code_2": "QA", "iso_code_3": "QAT", "phone_code": "+974"},
        {"name": "Egypt", "iso_code_2": "EG", "iso_code_3": "EGY", "phone_code": "+20"},
        {"name": "Morocco", "iso_code_2": "MA", "iso_code_3": "MAR", "phone_code": "+212"},
        {"name": "India", "iso_code_2": "IN", "iso_code_3": "IND", "phone_code": "+91"},
        {"name": "China", "iso_code_2": "CN", "iso_code_3": "CHN", "phone_code": "+86"},
        {"name": "United States", "iso_code_2": "US", "iso_code_3": "USA", "phone_code": "+1"},
        {"name": "United Kingdom", "iso_code_2": "GB", "iso_code_3": "GBR", "phone_code": "+44"},
        {"name": "Canada", "iso_code_2": "CA", "iso_code_3": "CAN", "phone_code": "+1"},
        {"name": "Australia", "iso_code_2": "AU", "iso_code_3": "AUS", "phone_code": "+61"},
        {"name": "Germany", "iso_code_2": "DE", "iso_code_3": "DEU", "phone_code": "+49"},
        {"name": "France", "iso_code_2": "FR", "iso_code_3": "FRA", "phone_code": "+33"},
        {"name": "Italy", "iso_code_2": "IT", "iso_code_3": "ITA", "phone_code": "+39"},
        {"name": "Spain", "iso_code_2": "ES", "iso_code_3": "ESP", "phone_code": "+34"},
        {"name": "Portugal", "iso_code_2": "PT", "iso_code_3": "PRT", "phone_code": "+351"},
        {"name": "Netherlands", "iso_code_2": "NL", "iso_code_3": "NLD", "phone_code": "+31"},
        {"name": "Belgium", "iso_code_2": "BE", "iso_code_3": "BEL", "phone_code": "+32"},
        {"name": "Switzerland", "iso_code_2": "CH", "iso_code_3": "CHE", "phone_code": "+41"},
        {"name": "Sweden", "iso_code_2": "SE", "iso_code_3": "SWE", "phone_code": "+46"},
        {"name": "Norway", "iso_code_2": "NO", "iso_code_3": "NOR", "phone_code": "+47"},
        {"name": "Denmark", "iso_code_2": "DK", "iso_code_3": "DNK", "phone_code": "+45"},
        {"name": "Finland", "iso_code_2": "FI", "iso_code_3": "FIN", "phone_code": "+358"},
        {"name": "Ireland", "iso_code_2": "IE", "iso_code_3": "IRL", "phone_code": "+353"},
        {"name": "Brazil", "iso_code_2": "BR", "iso_code_3": "BRA", "phone_code": "+55"},
        {"name": "Argentina", "iso_code_2": "AR", "iso_code_3": "ARG", "phone_code": "+54"},
        {"name": "Mexico", "iso_code_2": "MX", "iso_code_3": "MEX", "phone_code": "+52"},
        {"name": "Japan", "iso_code_2": "JP", "iso_code_3": "JPN", "phone_code": "+81"},
        {"name": "South Korea", "iso_code_2": "KR", "iso_code_3": "KOR", "phone_code": "+82"},
        {"name": "Singapore", "iso_code_2": "SG", "iso_code_3": "SGP", "phone_code": "+65"},
        {"name": "Malaysia", "iso_code_2": "MY", "iso_code_3": "MYS", "phone_code": "+60"},
        {"name": "Indonesia", "iso_code_2": "ID", "iso_code_3": "IDN", "phone_code": "+62"},
        {"name": "Philippines", "iso_code_2": "PH", "iso_code_3": "PHL", "phone_code": "+63"},
        {"name": "Vietnam", "iso_code_2": "VN", "iso_code_3": "VNM", "phone_code": "+84"},
        {"name": "Thailand", "iso_code_2": "TH", "iso_code_3": "THA", "phone_code": "+66"},
        {"name": "Pakistan", "iso_code_2": "PK", "iso_code_3": "PAK", "phone_code": "+92"},
        {"name": "Bangladesh", "iso_code_2": "BD", "iso_code_3": "BGD", "phone_code": "+880"},
        {"name": "Nepal", "iso_code_2": "NP", "iso_code_3": "NPL", "phone_code": "+977"},
    ]

    count_added = 0
    count_skipped = 0

    for data in countries:
        existing = db.query(Country).filter(
            Country.iso_code_2 == data["iso_code_2"]
        ).first()

        if existing:
            count_skipped += 1
            continue

        country = Country(**data)
        db.add(country)
        count_added += 1
        print(f"✅ Added: {data['name']}")

    db.commit()
    db.close()

    print("\n" + "=" * 50)
    print(f"✅ Countries seeded successfully!")
    print(f"   ➜ Added: {count_added} countries")
    print(f"   ➜ Skipped: {count_skipped} countries (already existed)")
    print("=" * 50)


if __name__ == "__main__":
    seed_countries()
