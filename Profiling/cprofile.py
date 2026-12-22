
import os
import time
import datetime
import cProfile
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

# The cProfile files will be saved in a folder
PROFILE_DIR = 'profile'
os.makedirs(PROFILE_DIR, exist_ok=True)

app = FastAPI()


# Middleware to create a profile for each endpoint
@app.middleware('http')
async def create_profile(request: Request, call_next):
    time_stamp = datetime.datetime.now().strftime("%m_%d_%Y_%H_%M_%S_%f")

    # Get the URL for each endpoint
    path = request.url.path.strip('/').replace('/', '_') or 'root'

    # Name convention of each profile
    profile_name = os.path.join(PROFILE_DIR, f'{path}_{time_stamp}.prof')

    profiler = cProfile.Profile()
    profiler.enable()

    response = await call_next(request)

    profiler.disable()
    profiler.dump_stats(profile_name)

    print(f"Profile saved: {profile_name}")

    return response


@app.get('/')
def home():
    return {"message": "cProfile demo"}


@app.get('/complete')
async def compute():
    time.sleep(1)

    result = sum(i * 2 for i in range(10000))

    return JSONResponse(content={"result": result})
                                    
                                                  
                                                  
                                        
