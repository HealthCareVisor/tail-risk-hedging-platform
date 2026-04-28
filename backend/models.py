from pydantic import BaseModel
from typing import Optional, List


class CatalogItem(BaseModel):
    sku: str
    name: str
    description: Optional[str] = ""
    category: Optional[str] = ""
    manufacturer: Optional[str] = ""
    unit_price: Optional[float] = 0.0


class OrderRecord(BaseModel):
    customer_id: str
    customer_name: str
    industry: Optional[str] = ""
    sic_code: Optional[str] = ""
    order_date: str
    sku: str
    quantity: float
    revenue: float


class GapOpportunity(BaseModel):
    customer_id: str
    customer_name: str
    industry: Optional[str] = ""
    gap_category: str
    opportunity_score: float
    candidate_skus: List[str]
    categories_buying: List[str]


class EmailDraft(BaseModel):
    id: str
    customer_id: str
    customer_name: str
    gap_category: str
    candidate_skus: List[str]
    draft_subject: str
    draft_body: str
    status: str = "pending"  # pending | sent | ignored
    opportunity_score: float = 0.0


class CategoryBought(BaseModel):
    category: str
    last_order_date: str
    total_revenue: float


class GapSKU(BaseModel):
    sku: str
    name: str
    why_fits: str
    opportunity_score: float


class CoachingCard(BaseModel):
    customer_id: str
    customer_name: str
    industry: Optional[str] = ""
    categories_buying: List[CategoryBought]
    gap_skus: List[GapSKU]
    talking_points: List[str]
    new_catalog_additions: List[str]
