import os
try:
	from dotenv import load_dotenv
except ImportError:
	# Fallback: simple .env loader if python-dotenv is not installed
	def load_dotenv(path: str = ".env") -> bool:
		try:
			with open(path, "r", encoding="utf-8") as f:
				for line in f:
					line = line.strip()
					if not line or line.startswith("#"):
						continue
					if "=" in line:
						key, val = line.split("=", 1)
						key = key.strip()
						val = val.strip().strip('"').strip("'")
						# do not overwrite existing environment variables
						os.environ.setdefault(key, val)
			return True
		except FileNotFoundError:
			return False

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")  # set in .env
GOOGLE_OAUTH_CRED_FILE = os.getenv("GOOGLE_OAUTH_CRED_FILE", "credentials.json")
GOOGLE_TOKEN_FILE = os.getenv("GOOGLE_TOKEN_FILE", "token.json")

# Gmail/Calendar scopes
GMAIL_SCOPES = ["https://www.googleapis.com/auth/gmail.send", "https://www.googleapis.com/auth/gmail.readonly"]
CALENDAR_SCOPES = ["https://www.googleapis.com/auth/calendar.events", "https://www.googleapis.com/auth/calendar.readonly"]

# Memory threshold for compaction (messages)
MEMORY_COMPACT_THRESHOLD = int(os.getenv("MEMORY_COMPACT_THRESHOLD", "8"))
