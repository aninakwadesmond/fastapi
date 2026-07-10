from fastapi import FastAPI
from .routes.userRoute import userRoute
from config.connectMongoose import connectMongoose
from app.routes.orders import orderRouter
from app.routes.admins import adminRouter

app = FastAPI()

# connecting mongoose
connectMongoose()


app.include_router(userRoute)
app.include_router(orderRouter)
app.include_router(adminRouter)