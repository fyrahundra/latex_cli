# latex_cli/cli.py
import zipfile
import os
import requests
import webbrowser
import sys

API_URL = "http://localhost:8080/compile"  # replace with your API endpoint


EXCLUDED_EXTENSIONS = {
    ".pdf",
    ".aux",
    ".log",
    ".fls",
    ".fdb_latexmk",
    ".synctex.gz",
}


def should_include_file(file_name):
    lowered = file_name.lower()
    return not any(lowered.endswith(ext) for ext in EXCLUDED_EXTENSIONS)

def compile_folder(folder_path):
    zip_path = f"{folder_path}.zip"

    # 1️⃣ Zip the folder
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, _, files in os.walk(folder_path):
            for file in files:
                if not should_include_file(file):
                    continue
                full_path = os.path.join(root, file)
                rel_path = os.path.relpath(full_path, folder_path)
                zipf.write(full_path, rel_path)

    print(f"Created zip: {zip_path}")

    # 2️⃣ Upload to API
    with open(zip_path, 'rb') as f:
        response = requests.post(API_URL, files={"file": f})

    if response.status_code != 200:
        print(f"Error: {response.status_code}")
        body = response.text.strip()
        if body:
            print(body)
        return

    # 3️⃣ Save returned PDF
    filename = os.path.basename(folder_path)
    pdf_path = os.path.join(folder_path, f"{filename}.pdf")
    with open(pdf_path, "wb") as f:
        f.write(response.content)

    print(f"Saved PDF: {pdf_path}")

    # 4️⃣ Remove the zip
    os.remove(zip_path)
    print(f"Removed zip: {zip_path}")

    # 5️⃣ Open PDF in default viewer
    try:
        webbrowser.open_new(pdf_path)
        print("Opened PDF in default viewer.")
    except Exception as e:
        print(f"Failed to open PDF: {e}")


def main():
    if len(sys.argv) < 2:
        print("Usage: latexcli <folder_path>")
        sys.exit(1)
    compile_folder(sys.argv[1])


if __name__ == "__main__":
    main()