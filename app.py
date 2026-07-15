import os
import subprocess
import requests
from flask import Flask, render_template, request, redirect, url_for, session


# This ensures Python always finds your files no matter where you run the script from
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ENGINE_PATH = os.path.join(BASE_DIR, "engine.exe")
DB_PATH = os.path.join(BASE_DIR, "filter.db")
URLHAUS_API = "https://urlhaus.abuse.ch/downloads/text_online/"

app = Flask(__name__)
app.secret_key = "super-secret-phishing-shield-key"

def initialize_database():
    # Check if compiled version of c code exists. If not, attempt automatic compilation.
    if not os.path.exists(ENGINE_PATH):
        print("engine.exe not found! Compiling C source code...")
        
        # Track down the source path relative to app.py
        source_path = os.path.join(BASE_DIR, "engine.c")
        
        if not os.path.exists(source_path):
            print(f"CRITICAL ERROR: Could not find '{source_path}' to compile!")
            return

        try:
            # Added capture_output=True to catch compiler error messages if gcc fails
            result = subprocess.run(
                ["gcc", source_path, "-o", ENGINE_PATH], 
                capture_output=True, 
                text=True,
                check=True
            )
            print("C Engine compiled successfully!")
        except Exception as e:
            print(f"CRITICAL ERROR: Could not compile C code.")
            # If gcc prints an error (like syntax errors), show it here
            if hasattr(e, 'stderr') and e.stderr:
                print(f"Compiler Output:\n{e.stderr}")
            else:
                print(f"System Error: {e}")
            print("Please ensure 'gcc' is working in your environment path.")
            return  # HALT execution here so we don't crash later on missing files

    else:
        print("C Engine (engine.exe) is ready.")

    # 2. Check if database exists. If yes, skip downloading.
    if os.path.exists(DB_PATH):
        print("filter.db found. Skipping threat download.")
        return

    # 3. Download and seed data if DB is missing
    print("⚠️ filter.db not found. Initializing Bloom Filter Database...")
    print("🌐 Downloading live threat data from URLhaus...")
    
    try:
        response = requests.get(URLHAUS_API)
        response.raise_for_status()
        raw_lines = response.text.splitlines()
    except Exception as e:
        print(f"Failed to download data: {e}")
        return

    print("Compressing threats into the C Engine (This may take a moment)...")
    count = 0
    limit = 5000  # Adjust according to your FILTER_SIZE

    for line in raw_lines:
        if not line or line.startswith("#"):
            continue
            
        url = line.strip()
        
        # Safe execution wrapper for the subprocess
        try:
            subprocess.run([ENGINE_PATH, "add", url], check=True)
            count += 1
        except FileNotFoundError:
            print(f"❌ Execution stopped: '{ENGINE_PATH}' vanished or failed to run.")
            return
        
        if count % 1000 == 0:
            print(f"   -> Processed {count} malicious links...")
            
        if count >= limit:
            break

    print(f"Initialization Complete! Armed with {count} signatures.")


@app.route("/", methods=["GET", "POST"])
def home():


    if request.method == "POST":
        url_checked = request.form.get("url", "").strip()
        
        if url_checked:
            try:
                # Run the C engine
                result = subprocess.run(
                    [ENGINE_PATH, "check", url_checked], 
                    capture_output=True, 
                    text=True
                )
                session["verdict"] = result.stdout.strip()
                session["url"] = url_checked
            except Exception as e:
                session["verdict"] = f"ERROR: Could not run C engine ({str(e)})"
                session["url"] = url_checked
        
        return redirect(url_for("home"))

    
    verdict = session.pop("verdict", None)
    url_checked = session.pop("url", None)

    return render_template("index.html", verdict=verdict, url=url_checked)


if __name__ == "__main__":

    initialize_database()
    app.run(debug=False, use_reloader=False)