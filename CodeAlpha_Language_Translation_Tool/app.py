
from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    translated_text = ""
    error = ""

    if request.method == "POST":

        text = request.form.get("text")
        source = request.form.get("source")
        target = request.form.get("target")

        if source == "auto":
            error = "Please select the source language."

        else:
            try:
                url = "https://api.mymemory.translated.net/get"

                params = {
                    "q": text,
                    "langpair": source + "|" + target
                }

                response = requests.get(
                    url,
                    params=params,
                    timeout=20
                )

                response.raise_for_status()
                result = response.json()

                if result["responseStatus"] == 200:
                    translated_text = result["responseData"]["translatedText"]
                else:
                    error = result.get("responseDetails", "Translation failed.")

            except Exception as e:
                error = "Translation failed: " + str(e)

    return render_template(
        "index.html",
        translated_text=translated_text,
        error=error
    )

if __name__ == "__main__":
    app.run(debug=True)
