from fastapi import APIRouter, Request
from fastapi import HTTPException, Response

from db.services.crud import create, delete, get_all, get_by_id, update
from db.services.schemas import ServiceCreate, ServiceRead, ServiceUpdate
from deps import SessionDep
from config import templates
from security import check_credentials

router = APIRouter(tags=["web"])


@router.get("/")
async def index(request: Request):
    print(check_credentials("admin", "demo-password"))  # Example usage of check_credentials
    return templates.TemplateResponse(
        request=request, name="index.html", context={"title": "Главная страница"}
    )


@router.get("/admin")
async def admin(request: Request):
    return templates.TemplateResponse(
        request=request, name="admin.html", context={"title": "Админка"}
    )
