from flask import Flask, render_template
import os

app = Flask(__name__, template_folder="templates")

@app.route("/")
def home():
    env = os.getenv("APP_ENV", "qa").upper()
    app.logger.info(f"Application running in {env} environment")
    app.logger.info(f"Application deployed successfully in {env}")
    return render_template("index.html", env=env)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)