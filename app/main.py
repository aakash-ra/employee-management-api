from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import OperationalError, SQLAlchemyError
from app.routers import departments, employees
from app.utils.logger import get_logger


logger = get_logger()

app = FastAPI(title="Employee Management API", version="1.0.0")

app.include_router(employees.router)
app.include_router(departments.router)


@app.middleware("http")
async def log_requests(request: Request, call_next):
    response = await call_next(request)
    logger.info("%s %s -> %s", request.method, request.url.path, response.status_code)
    return response


@app.exception_handler(OperationalError)
async def database_connection_error(request: Request, exc: OperationalError):
    logger.error("Database connection failed: %s", type(exc).__name__)
    return JSONResponse(
        status_code=503,
        content={"detail": "Database connection failed. Please try again later."},
    )


@app.exception_handler(SQLAlchemyError)
async def database_error(request: Request, exc: SQLAlchemyError):
    logger.error("Unexpected database error: %s", type(exc).__name__)
    return JSONResponse(status_code=500, content={"detail": "Unexpected database error"})

@app.exception_handler(Exception)
async def unexpected_error_handler(request: Request, exc: Exception):
    logger.error("Unexpected error: %s", type(exc).__name__)
    return JSONResponse(status_code=500, content={"detail": "Internal server error"})


@app.get("/", tags=["Health"])
def root():
    return {"message": "Employee Management API is running"}