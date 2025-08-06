from fastapi import FastAPI
from routes import pack, root, testpage

app = FastAPI(title="USC to SCP")

app.include_router(root.router)
app.include_router(pack.router)
app.include_router(testpage.router)
