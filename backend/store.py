from typing import List
from models import CatalogItem, OrderRecord, GapOpportunity, EmailDraft


class DataStore:
    catalog: List[CatalogItem] = []
    orders: List[OrderRecord] = []
    opportunities: List[GapOpportunity] = []
    drafts: List[EmailDraft] = []


store = DataStore()
