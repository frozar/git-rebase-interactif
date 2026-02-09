import datetime

def add_func(a, b):
    return a + b

def print_prefix_date(string):
    time_now = datetime.datetime.now()
    print(f"{time_now} {string}")
