from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    SUPABASE_URL: str
    SUPABASE_SERVICE_KEY: str

    class Config:
        env_file = ".env"
        
    @property
    def normalized_supabase_url(self):
        url = self.SUPABASE_URL.strip()
        if not url.endswith("/"):
            url += "/"
        return url

settings = Settings()