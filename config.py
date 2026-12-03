import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("MTU3NzkwNzY3Nzk0MDY4Njg5OA.GAeWK-.lE8K81suQw0M4G9RtqD678b706v30sIQVoDQhA")

DEFAULT_PREFIX = "."

DATABASE_PATH = "database/auction.db"

DEFAULT_BASE_PRICE = 2
DEFAULT_INFLATION = 1
DEFAULT_MONEY_TYPE = "Crore"

BOT_COLOR = 0xD4AF37
