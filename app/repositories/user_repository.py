from typing import Optional, Dict, Any, List
from sqlalchemy.orm import Session
from sqlalchemy import text
from fastapi import HTTPException, status
import logging

logger = logging.getLogger(__name__)

class UserRepository:
    """Repository for user-related database operations (platform scope)."""

    GET_EMP_SQL = text(
        """
        SELECT id, email, first_name, last_name, status
        FROM platform_core.employees
        WHERE LOWER(email) = LOWER(:email)
        LIMIT 1
        """
    )

    GET_ROLES_SQL = text(
        """
        SELECT r.role_name
        FROM platform_core.employee_roles er
        JOIN platform_core.roles r ON er.role_id = r.id
        WHERE er.employee_id = :emp_id
        """
    )

    VERIFY_PW_SQL = text(
        """
        SELECT 1
        FROM platform_core.employees
        WHERE LOWER(email) = LOWER(:email)
          AND password_hash = crypt(:password, password_hash)
        LIMIT 1
        """
    )

    @classmethod
    def get_platform_employee(cls, db: Session, email: str) -> Optional[Dict[str, Any]]:
        try:
            row = db.execute(cls.GET_EMP_SQL, {"email": email}).first()
            if not row:
                return None
            return {
                "id": str(row[0]),
                "email": row[1],
                "first_name": row[2],
                "last_name": row[3],
                "status": row[4],
            }
        except Exception as exc:
            logger.error(f"Error fetching platform employee: {exc}")
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Error accessing user data")

    @classmethod
    def verify_platform_password(cls, db: Session, email: str, password: str) -> bool:
        try:
            return db.execute(cls.VERIFY_PW_SQL, {"email": email, "password": password}).first() is not None
        except Exception as exc:
            logger.error(f"Error verifying password: {exc}")
            return False

    @classmethod
    def get_platform_roles(cls, db: Session, employee_id: str) -> List[str]:
        try:
            rows = db.execute(cls.GET_ROLES_SQL, {"emp_id": employee_id}).fetchall()
            return [r[0] for r in rows] or ["platform_user"]
        except Exception as exc:
            logger.error(f"Error fetching platform roles: {exc}")
            return ["platform_user"]



