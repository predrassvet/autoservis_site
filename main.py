from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from db import get_services, init_db

SITE_INFO = {
    "name": "АКПП сервис",
    "address": "Москва, уточняется",
    "phone": "+7 (000) 000-00-00",
}


app = FastAPI()


templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"SITE_INFO": SITE_INFO, "services": get_services()},
    )


init_db()
