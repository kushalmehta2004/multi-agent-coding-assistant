from functools import lru_cache
from os import getenv

from dotenv import load_dotenv
from pydantic import BaseModel, Field


class Settings(BaseModel):
    llm_provider: str = Field(default="mock")
    llm_model: str = Field(default="mock-model")
    max_revisions: int = Field(default=2, ge=0, le=2)
    log_level: str = Field(default="INFO")
    sandbox_mode: str = Field(default="local")


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    load_dotenv()
    return Settings(
        llm_provider=getenv("LLM_PROVIDER", "mock"),
        llm_model=getenv("LLM_MODEL", "mock-model"),
        max_revisions=int(getenv("MAX_REVISIONS", "2")),
        log_level=getenv("LOG_LEVEL", "INFO"),
        sandbox_mode=getenv("SANDBOX_MODE", "local"),
    )
