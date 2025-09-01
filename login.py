from fastapi import FastAPI, Form, Depends
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.security import OAuth2PasswordRequestForm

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
