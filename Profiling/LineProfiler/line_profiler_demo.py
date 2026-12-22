import time
from fastapi import FastAPI

app=FastAPI()

def heavy_computation(n:int):
    result =0 
    for i in range(n):
        result+=i*2
    time.sleep(1)
    return result





# profiling this function

@profile 
def process_data(x:int):
    return heavy_computation(x)


#endpoints

@app.get('/profiling')
def profiling(a:int):
    return {'result':process_data(a)}

