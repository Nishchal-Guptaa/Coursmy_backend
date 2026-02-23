from supabase import create_client
from ..core.config import settings

supabase = create_client(
    settings.normalized_supabase_url,
    settings.SUPABASE_SERVICE_KEY
)
