"""서버 설정값을 환경 변수에서 읽어 한곳에 모아 두는 모듈."""
import os
e = os.environ.get
class Settings:
    app_name = e("APP_NAME", "AI 운영 API")
    version = e("APP_VERSION", "1.0.0")
    host = e("APP_HOST", "127.0.0.1")
    port = int(e("APP_PORT", "8000"))
    db_name = e("DB_NAME", "ai_ops")
    db_user = e("DB_USER", "ai_ops")
    db_password = e("DB_PASSWORD", "change-me")
    @property
    def dsn(self):
        return (f"host=127.0.0.1 port=5432 dbname={self.db_name} "
                f"user={self.db_user} password={self.db_password}")
settings = Settings()
if __name__ == "__main__":
    print("서비스 :", settings.app_name, settings.version)
    print("주소   :", f"http://{settings.host}:{settings.port}")
    print("DB     :", settings.dsn.replace(settings.db_password, "****"))
