from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

router = APIRouter()
templates = Jinja2Templates("pages")


@router.get("/test")
def root(request: Request):
    return templates.TemplateResponse(request, "test.html")
