import os
from dotenv import load_dotenv
from neomodel import config

load_dotenv()

USER = os.getenv("NEO4J_USER")
PASSWORD = os.getenv("NEO4J_PASSWORD")

# Neomodel requires a single formatted URL string to connect
config.DATABASE_URL = f"bolt://{USER}:{PASSWORD}@localhost:7688"