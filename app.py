from flask import Flask, render_template, request
from matching_pipeline import match_resume_file
import tempfile
import os

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/upload", methods=["POST"])
def upload():
    # Get the uploaded file
    file = request.files.get("resume")

    # Validate the file
    if not file or file.filename == "":
        return render_template(
            "error.html",
            message="Please select a resume before submitting."
        ), 400

    # Get and validate the file extension
    suffix = os.path.splitext(file.filename)[1].lower()

    if suffix not in [".pdf", ".docx"]:
        return render_template(
            "error.html",
            message="Unsupported file type. Please upload a PDF or DOCX."
        ), 400

    # Create a temporary file
    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as temp_file:
            file.save(temp_file)
            temp_path = temp_file.name

        # Get matching jobs
        matches = match_resume_file(temp_path)

        # Display results
        return render_template("results.html", matches=matches)

    except Exception as e:
        app.logger.exception("Error processing uploaded resume")

        return render_template(
            "error.html",
            message="An error occurred while processing the resume. Please try again."
        ), 500

    finally:
        # Delete the temporary file
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
