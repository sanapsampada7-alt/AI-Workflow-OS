from fastapi import APIRouter

router = APIRouter(
    prefix="/fallback",
    tags=["Fallback"],
)


@router.get("/")
def get_fallback():
    return {
        "message": "Fallback API is working"
    }


@router.get("/health")
def fallback_health():
    return {
        "status": "healthy"
    }
