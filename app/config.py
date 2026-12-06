from pydantic_settings import BaseSettings, SettingsConfigDict

#BaseSettings：提供配置管理能力，可以从环境变量读取配置。
#SettingsConfigDict：设置配置读取规则，例如 .env 文件路径和编码。
#settings = Settings()：创建统一配置对象，其他模块可以导入使用。

class Settings(BaseSettings):
    app_name: str = "学生管理系统 API"
    app_description: str = "基于 FastAPI 和 SQLite 的学生信息管理系统"
    app_version: str = "1.0.0"

    db_path: str = "student.db"

    log_level: str = "INFO"
    log_path: str = "logs/app.log"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()
