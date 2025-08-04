from flask import Flask, render_template
from uv_fetcher import fetch_mumbai_uv

app = Flask(__name__)

@app.route('/')
def home():
    uv_index = fetch_mumbai_uv()
    return render_template("index.html", uv_index=uv_index)

