import fastapi
import API.standart_api as std_api

app = fastapi.FastAPI()
app.include_router(std_api.router)
