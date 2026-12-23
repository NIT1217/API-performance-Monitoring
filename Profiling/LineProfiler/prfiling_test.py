from line_profiler_demo import process_data


@profile
def run():
    process_data(1000000)
    

if __name__=='__main__':
    run()
    