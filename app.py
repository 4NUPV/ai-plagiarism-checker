from fastapi import FastAPI, UploadFile, File
from fastapi.responses import HTMLResponse
from text_extractor import extract_text
from plagiarism_checker import check_plagiarism
import os

app = FastAPI()


# ---------------- HOME PAGE ----------------
@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <html>
        <body style="font-family: Arial; text-align:center; margin-top:50px;">
            <h1>🚀 AI Plagiarism Checker</h1>

            <form action="/check/" enctype="multipart/form-data" method="post">
                <p>Select File to Check:</p>
                <input type="file" name="file1"><br><br>

                <button type="submit">Check Against Database</button>
            </form>

            <p style="margin-top:20px;">📂 Make sure your files are inside the <b>database</b> folder</p>
        </body>
    </html>
    """


# ---------------- COMPARE WITH DATABASE ----------------
def compare_with_database(input_text):
    results = []
    db_folder = "database"

    if not os.path.exists(db_folder):
        return []

    for file in os.listdir(db_folder):
        file_path = os.path.join(db_folder, file)

        try:
            db_text = extract_text(file_path)
            score = check_plagiarism(input_text, db_text)

            results.append({
                "file": file,
                "score": score
            })

        except Exception as e:
            print(f"Error processing {file}: {e}")
            continue

    # Sort by highest score
    results.sort(key=lambda x: x["score"], reverse=True)

    return results


# ---------------- CHECK ROUTE ----------------
@app.post("/check/", response_class=HTMLResponse)
async def check(file1: UploadFile = File(...)):

    # Save uploaded file
    file_path = f"uploaded_{file1.filename}"

    with open(file_path, "wb") as f:
        f.write(await file1.read())

    # Extract text
    input_text = extract_text(file_path)

    # Compare with database
    results = compare_with_database(input_text)

    # Build HTML output
    result_html = ""

    if not results:
        result_html = "<p>No files found in database.</p>"
    else:
        for i, r in enumerate(results[:5]):  # top 5
            result_html += f"""
            <div style='border:1px solid #ccc; padding:10px; margin:10px;'>
                <b>Rank {i+1}</b><br>
                <b>File:</b> {r['file']}<br>
                <b>Plagiarism Score:</b> {r['score']:.2f}%
            </div>
            """

    return f"""
    <html>
        <body style="font-family: Arial; padding:20px;">

            <h1>🔥 Database Comparison Result</h1>

            <h3>Top Matches:</h3>
            {result_html}

            <br><br>
            <a href="/">⬅️ Check another</a>

        </body>
    </html>
    """