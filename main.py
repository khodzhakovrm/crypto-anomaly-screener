# main.py
from settings import Settings

def main():
    settings = Settings()
    print("✅ Настройки загружены:")
    print(f"  Админ ID: {settings.admin_telegram_id}")
    print(f"  Топ монет: {settings.default_top_n}")
    print(f"  Порог цены: {settings.default_price_change_pct}% на {settings.default_price_timeframe}")
    print(f"  Порог объёма: x{settings.default_volume_ratio} на {settings.default_volume_timeframe}")

if __name__ == "__main__":
    main()