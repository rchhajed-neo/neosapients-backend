from typing import Dict, Any, List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import text


class TenantRepository:
    """Generic repository for tenant-scoped tables using validated schema names."""

    @staticmethod
    def count_rows(db: Session, schema: str, table: str, where_sql: str = "", params: Optional[Dict[str, Any]] = None) -> int:
        sql = text(f"SELECT COUNT(*) FROM {schema}.{table}{where_sql}")
        return int(db.execute(sql, params or {}).scalar() or 0)

    @staticmethod
    def list_rows(
        db: Session,
        schema: str,
        table: str,
        skip: int,
        limit: int,
        where_sql: str = "",
        order_sql: str = "",
        params: Optional[Dict[str, Any]] = None,
    ) -> List[Dict[str, Any]]:
        sql = text(f"SELECT * FROM {schema}.{table}{where_sql}{order_sql} OFFSET :skip LIMIT :limit")
        bind = dict(params or {})
        bind.update({"skip": skip, "limit": limit})
        res = db.execute(sql, bind)
        items: List[Dict[str, Any]] = []
        for row in res:
            mapped = dict(row._mapping)
            for k, v in list(mapped.items()):
                if hasattr(v, "__class__") and getattr(v.__class__, "__name__", "") == "UUID":
                    mapped[k] = str(v)
            items.append(mapped)
        return items

    @staticmethod
    def column_exists(db: Session, schema: str, table: str, column: str) -> bool:
        q = text(
            """
            SELECT 1 FROM information_schema.columns
            WHERE table_schema = :schema AND table_name = :table AND column_name = :column
            LIMIT 1
            """
        )
        return db.execute(q, {"schema": schema, "table": table, "column": column}).first() is not None

    @staticmethod
    def fetch_by_id(db: Session, schema: str, table: str, id_value: str) -> Optional[Dict[str, Any]]:
        sql = text(f"SELECT * FROM {schema}.{table} WHERE id = :id LIMIT 1")
        row = db.execute(sql, {"id": id_value}).first()
        if row:
            mapped = dict(row._mapping)
            for k, v in list(mapped.items()):
                if hasattr(v, "__class__") and getattr(v.__class__, "__name__", "") == "UUID":
                    mapped[k] = str(v)
            return mapped
        return None

    @staticmethod
    def fetch_by_slug(db: Session, schema: str, table: str, slug: str) -> Optional[Dict[str, Any]]:
        sql = text(f"SELECT * FROM {schema}.{table} WHERE slug = :slug LIMIT 1")
        row = db.execute(sql, {"slug": slug}).first()
        if row:
            mapped = dict(row._mapping)
            for k, v in list(mapped.items()):
                if hasattr(v, "__class__") and getattr(v.__class__, "__name__", "") == "UUID":
                    mapped[k] = str(v)
            return mapped
        return None


