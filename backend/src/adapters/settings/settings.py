from pydantic import Field

from adapters.settings.base import BaseProjectSettings
from adapters.settings.database import DatabaseSettings


class Settings(BaseProjectSettings):
    DATABASE_SETTINGS: DatabaseSettings = Field(default_factory=DatabaseSettings)


settings = Settings()
