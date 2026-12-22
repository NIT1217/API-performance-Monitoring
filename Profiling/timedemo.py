
# we are finding response time of the each API

import time
import asyncio
import logging
from fastapi import FastAPI, Request

logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] (line %(lineno)d)-%(levelname)s-%(message)s",
    datefmt="%m-%d-%Y %H:%M:%S"
)

logger = logging.getLogger('profiler')

app = FastAPI()


# Generating a middleware for time calculation
@app.middleware('http')
async def add_timing(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    time_taken = time.time() - start_time
    logger.info(f"Request to {request.url.path} took {time_taken:.3f} seconds")
    return response


@app.get('/')
def home():
    return {"message": "Profiling Demo"}


@app.get('/slow')
async def slow_endpoint():
    await asyncio.sleep(3)
    return {"message": "this is a slow endpoint"}


@app.get('/fast')
async def fast_endpoint():
    return {"message": "this is a fast endpoint"}



