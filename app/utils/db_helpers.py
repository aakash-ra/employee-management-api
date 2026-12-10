from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError, OperationalError, SQLAlchemyError
from sqlalchemy.orm import Session
from app.utils.logger import get_logger

logger = get_logger()


def commit_or_rollback(db: Session) -> None:
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        logger.error("Integrity error, transaction rolled back: %s", type(exc).__name__)
        raise HTTPException(status_code=409, detail="Duplicate or invalid data, the change was not saved")
    except OperationalError:
        db.rollback()
        raise
    except SQLAlchemyError as exc:
        db.rollback()
        logger.error("Database error, transaction rolled back: %s", type(exc).__name__)
        raise HTTPException(status_code=500, detail="Database error, the change was not saved")