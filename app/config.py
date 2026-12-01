import os
from dotenv import load_dotenv
from pathlib import Path
from fastapi.templating import Jinja2Templates

load_dotenv()

templates = Jinja2Templates(directory=Path(__file__).parent / "templates")

# PostgreSQL: DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/booking
DATABASE_URL = os.getenv("DATABASE_URL")
SECRET_KEY = os.getenv("SECRET_KEY")
ADMIN_PASSWORD_HASH = os.getenv("ADMIN_PASSWORD_HASH")
print(1)