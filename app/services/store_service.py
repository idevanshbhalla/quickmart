import math
from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.store import DarkStore, StoreInventory
from app.repositories.catalog_repo import CatalogRepository

class StoreService:
    def __init__(self, db : AsyncSession):
        self.repo = CatalogRepository(db)

    @staticmethod
    def _haversine_km(lat1 : float, lon1 : float, lat2: float, lon2: float) -> float:
        earth_radius_km = 6371.0
        d_lat = math.radians(lat2-lat1)
        d_lon = math.radians(lon2-lon1)

        a = (
            math.sin(d_lat / 2) ** 2
            + math.cos(math.radians)
        )