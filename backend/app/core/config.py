import os
from dotenv import load_dotenv

load_dotenv()


class settings:

    MONGO_URI = os.getenv("MONGO_URI")
    DB_NAME = os.getenv("DB_NAME", "electrician_bot")

    # 🔥 ADD THIS (IMPORTANT)
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")