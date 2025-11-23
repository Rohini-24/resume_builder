from supabase import create_client
import os
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
BUCKET_NAME = "resumes"

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

def upload_to_bucket(file_path, filename):
    with open(file_path, "rb") as file:
        storage = supabase.storage.from_(BUCKET_NAME)

        try:
            # Try overwriting the file (update)
            storage.update(
                path=filename,
                file=file
            )
        except Exception:
            # If update fails (file does not exist), then upload
            file.seek(0)
            storage.upload(
                path=filename,
                file=file
            )

    # Return public URL of the file
    return storage.get_public_url(filename)
