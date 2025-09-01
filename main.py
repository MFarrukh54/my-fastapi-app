# from fastapi import FastAPI
# from app.db import Base, engine
# from app.routers import users
# from app.config import settings
#
# # create DB tables
# Base.metadata.create_all(bind=engine)
#
# app = FastAPI(title="User CRUD + Auth Example")
#
# app.include_router(users.router)


from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/login", response_class=HTMLResponse)
def login_form():
    return """
    <html>
        <body>
            <h2>Login</h2>
            <form action="/users/login" method="post">
                <label>Email:</label><br>
                <input type="text" name="username"><br><br>
                <label>Password:</label><br>
                <input type="password" name="password"><br><br>
                <input type="submit" value="Login">
            </form>
        </body>
    </html>
    """
