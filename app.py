# app.py - The "Build" Script
import datetime

def generate_html():
    now = datetime.datetime.now()
    html = f"""
    <html>
    <head><title>CI/CD Demo</title></head>
    <body>
        <h1>Deployment Successful!</h1>
        <p>Built at: {now}</p>
    </body>
    </html>
    """
    return html

if __name__ == "__main__":
    print(generate_html())