import logging
#Structure config 
logging.basicConfig(
    filename='apps.log',
    filemode='w',
    level=logging.DEBUG,
    format='%(asctime)s -%(name)s -%(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)