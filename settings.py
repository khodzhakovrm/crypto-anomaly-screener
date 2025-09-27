# settings.py
from pydantic_settings import BaseSettings
from pydantic import Field, validator, field_validator
from typing import Any, Dict


class Settings(BaseSettings):
    # Telegram
    telegram_bot_token: str
    admin_telegram_id: int

    # База данных
    database_url: str = Field(
        default="postgresql+asyncpg://user:pass@localhost:5432/screener"
    )

    # Настройки по умолчанию (для free-пользователей)
    default_top_n: int = Field(default=100, ge=10, le=500)
    default_price_change_pct: float = Field(default=8.0, ge=0.1, le=100.0)
    default_price_timeframe: str = Field(default="1h")
    default_volume_ratio: float = Field(default=2.5, ge=1.0, le=20.0)
    default_volume_timeframe: str = Field(default="1h")

    # Допустимые таймфреймы (валидация)
    allowed_timeframes: list[str] = ["5m", "15m", "1h", "4h", "12h", "1d"]

    @field_validator("default_price_timeframe", "default_volume_timeframe")
    @classmethod
    def validate_timeframe(cls, v: str, info: Any) -> str:
        # Получаем класс из контекста
        if hasattr(info, 'context') and info.context and 'allowed_timeframes' in info.context:
            allowed = info.context['allowed_timeframes']
        else:
            # Если контекст недоступен, используем стандартные значения
            allowed = ["5m", "15m", "1h", "4h", "12h", "1d"]

        if v not in allowed:
            raise ValueError(f"Timeframe must be one of {allowed}")
        return v

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

        @classmethod
        def prepare_context(cls, settings_cls: type) -> Dict[str, Any]:
            """Подготавливает контекст для валидаторов"""
            return {'allowed_timeframes': settings_cls.allowed_timeframes}