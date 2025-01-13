from os import getenv

MASTER_DB_URI = getenv('MASTER_DB_URI')
SLAVE_DB_URI = getenv('SLAVE_DB_URI')
PORT = int(getenv('PORT'))
