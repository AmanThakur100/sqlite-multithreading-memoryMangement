from logger import logging

def add(a,b):
    logging.debug("This addition operation is taking place")
    return a+b;

logging.debug("addition functionn is called")

add(10,15)