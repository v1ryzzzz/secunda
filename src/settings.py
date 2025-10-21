import pydantic_settings
import dotenv

dotenv.load_dotenv()


class Settings(pydantic_settings.BaseSettings):
    sql_connection_string: str

    postgres_user: str
    postgres_password: str
    postgres_host: str
    postgres_port: int
    postgres_db: str

    api_key: str

    @property
    def connection_string(self):
        return (
            self.sql_connection_string.format(
                self.postgres_user, self.postgres_password,
                self.postgres_host, self.postgres_port, self.postgres_db,
            )
        )


settings = Settings()
