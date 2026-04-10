from pymongo import MongoClient
from django.conf import settings

client = MongoClient(settings.MONGODB_SETTINGS['host'])
db = client[settings.MONGODB_SETTINGS['db']]

rides_col = db['rides']
bookings_col = db['bookings']
