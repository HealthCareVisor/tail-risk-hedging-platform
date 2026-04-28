import io
from typing import List
import pandas as pd
from models import CatalogItem, OrderRecord

CATALOG_ALIASES = {
    "part number": "sku", "part_number": "sku", "item": "sku", "item_number": "sku",
    "product name": "name", "product_name": "name", "product": "name", "item_name": "name",
    "desc": "description", "product_description": "description",
    "product category": "category", "product_category": "category", "cat": "category",
    "mfr": "manufacturer", "mfg": "manufacturer", "brand": "manufacturer",
    "unit price": "unit_price", "price": "unit_price", "cost": "unit_price",
    "list_price": "unit_price",
}

ORDER_ALIASES = {
    "cust id": "customer_id", "account_id": "customer_id", "acct_id": "customer_id",
    "account id": "customer_id",
    "cust name": "customer_name", "account_name": "customer_name", "account": "customer_name",
    "account name": "customer_name", "customer": "customer_name",
    "sic": "sic_code", "sic code": "sic_code",
    "date": "order_date", "order date": "order_date", "invoice_date": "order_date",
    "part number": "sku", "part_number": "sku", "item": "sku", "item_number": "sku",
    "qty": "quantity", "qty_ordered": "quantity", "quantity_ordered": "quantity",
    "rev": "revenue", "amount": "revenue", "sales": "revenue", "ext_price": "revenue",
    "extended_price": "revenue", "line_revenue": "revenue",
}


def _normalize_cols(df: pd.DataFrame, aliases: dict) -> pd.DataFrame:
    df.columns = [c.strip().lower() for c in df.columns]
    return df.rename(columns=aliases)


def _str(val) -> str:
    if pd.isna(val):
        return ""
    return str(val).strip()


def _float(val) -> float:
    try:
        return float(str(val).replace(",", "").replace("$", "").strip())
    except (ValueError, TypeError):
        return 0.0


def parse_catalog(content: bytes) -> List[CatalogItem]:
    df = pd.read_csv(io.BytesIO(content))
    df = _normalize_cols(df, CATALOG_ALIASES)
    items = []
    for _, row in df.iterrows():
        sku = _str(row.get("sku", ""))
        name = _str(row.get("name", ""))
        if not sku or not name:
            continue
        items.append(CatalogItem(
            sku=sku,
            name=name,
            description=_str(row.get("description", "")),
            category=_str(row.get("category", "")),
            manufacturer=_str(row.get("manufacturer", "")),
            unit_price=_float(row.get("unit_price", 0)),
        ))
    return items


def parse_orders(content: bytes) -> List[OrderRecord]:
    df = pd.read_csv(io.BytesIO(content))
    df = _normalize_cols(df, ORDER_ALIASES)
    records = []
    for _, row in df.iterrows():
        cid = _str(row.get("customer_id", ""))
        sku = _str(row.get("sku", ""))
        if not cid or not sku:
            continue
        records.append(OrderRecord(
            customer_id=cid,
            customer_name=_str(row.get("customer_name", "")),
            industry=_str(row.get("industry", "")),
            sic_code=_str(row.get("sic_code", "")),
            order_date=_str(row.get("order_date", "")),
            sku=sku,
            quantity=_float(row.get("quantity", 0)),
            revenue=_float(row.get("revenue", 0)),
        ))
    return records
