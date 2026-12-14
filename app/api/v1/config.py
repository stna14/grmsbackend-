from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import Optional

from app.core.database import get_db
from app.models.configuration import Country, Region
from app.models.employee import GuardFirearm, GuardSkill

router = APIRouter(prefix="/config", tags=["Configuration"])

# ============================================================
# COUNTRIES
# ============================================================
@router.get("/countries")
async def get_countries(
    search: Optional[str] = Query(None, description="Search by country name"),
    db: Session = Depends(get_db),
):
    """
    Get all countries for dropdown selection.
    Public endpoint – no authentication required.
    """
    query = db.query(Country).filter(Country.is_active == True)

    if search:
        query = query.filter(Country.name.ilike(f"%{search}%"))

    countries = query.order_by(Country.name).all()

    return [
        {"id": c.id, "name": c.name, "iso_code_2": c.iso_code_2, "phone_code": c.phone_code}
        for c in countries
    ]

# ============================================================
# REGIONS
# ============================================================
@router.get("/regions")
async def get_regions(
    country_id: str = Query(..., description="Country ID to filter regions"),
    db: Session = Depends(get_db),
):
    """
    Get all regions for a specific country.
    """
    regions = db.query(Region).filter(
        Region.country_id == country_id,
        Region.is_active == True
    ).order_by(Region.name).all()
    return [
        {"id": r.id, "name": r.name, "country_id": r.country_id}
        for r in regions
    ]


# ============================================================
# FIREARMS
# ============================================================
@router.get("/firearms")
async def get_firearms(db: Session = Depends(get_db)):
    """Get active firearms for the permit-step selector."""
    firearms = db.query(GuardFirearm).filter(
        GuardFirearm.is_active.is_(True)
    ).order_by(GuardFirearm.name).all()
    return [{"id": firearm.id, "name": firearm.name} for firearm in firearms]


# ============================================================
# SKILLS
# ============================================================
@router.get("/skills")
async def get_skills(db: Session = Depends(get_db)):
    """Get active skills for the employee profile."""
    skills = db.query(GuardSkill).filter(
        GuardSkill.is_active.is_(True)
    ).order_by(GuardSkill.category, GuardSkill.name).all()
    return [
        {"id": skill.id, "name": skill.name, "category": skill.category}
        for skill in skills
    ]
