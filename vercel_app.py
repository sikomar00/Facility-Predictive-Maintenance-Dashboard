"""공개 배포(Vercel) 진입점. Dash 앱의 Flask 서버(WSGI)를 app으로 내보낸다.

로컬 실행은 그대로 `python -m src.wireframe_app`을 쓴다.
"""
from src.wireframe_app import app as dash_app

app = dash_app.server
