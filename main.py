from typing import Annotated
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from db import get_services, init_db, add_request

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


@app.get("/thanks", response_class=HTMLResponse)
def thanks(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="thanks.html",
        context={"SITE_INFO": SITE_INFO},
    )


@app.post("/request")
def create_request(
    name: Annotated[str, Form()],
    phone: Annotated[str, Form()],
    car: Annotated[str | None, Form()] = None,
    problem: Annotated[str | None, Form()] = None,
):
    add_request(name, phone, car, problem)
    return RedirectResponse(url="/thanks", status_code=303)


init_db()
