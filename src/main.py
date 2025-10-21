from fastapi import FastAPI, Header, HTTPException, status

from router import router

app = FastAPI()
app.include_router(router)

