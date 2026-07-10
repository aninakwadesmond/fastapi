from fastapi import FastAPI; 

from router.user import userRoute

from config.connectMongoose import connectMongoose

app= FastAPI(); 

# connect to mongoose
connectMongoose()


# route navigation
app.include_router(userRoute)

