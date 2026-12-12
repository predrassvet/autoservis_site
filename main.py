from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

SITE_INFO = {
    "name": "АКПП сервис",
    "address": "Москва, уточняется",
    "phone": "+7 (000) 000-00-00",
}


app = FastAPI()


templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(
        request=request, name="index.html", context={"SITE_INFO": SITE_INFO}
    )
