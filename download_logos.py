import os
import requests

LOGO_DIR = "static/logos"
os.makedirs(LOGO_DIR, exist_ok=True)

logos = {
    "coursera.png": "https://upload.wikimedia.org/wikipedia/commons/7/75/Coursera_logo.svg",
    "google.png": "https://upload.wikimedia.org/wikipedia/commons/2/2f/Google_2015_logo.svg",
    "kaggle.png": "https://upload.wikimedia.org/wikipedia/commons/7/7c/Kaggle_logo.png",
    "fastai.png": "https://raw.githubusercontent.com/fastai/fastai-logo/master/fastai.png",
    "mit.png": "https://upload.wikimedia.org/wikipedia/commons/0/0c/MIT_logo.svg",
    "ibm.png": "https://upload.wikimedia.org/wikipedia/commons/5/51/IBM_logo.svg",
    "oreilly.png": "https://upload.wikimedia.org/wikipedia/commons/5/5c/O%27Reilly_logo.svg",
    "eccouncil.png": "https://www.eccouncil.org/wp-content/uploads/2019/07/ec-council-logo.png",
    "comptia.png": "https://upload.wikimedia.org/wikipedia/commons/5/5a/CompTIA_logo.svg",
    "default.png": "https://upload.wikimedia.org/wikipedia/commons/a/ac/No_image_available.svg"
}

def download_logo(name, url):
    path = os.path.join(LOGO_DIR, name)

    if os.path.exists(path):
        print(f"✔ Already exists — {name}")
        return

    print(f"⬇ Downloading {name}...")

    try:
        response = requests.get(url, timeout=20)
        response.raise_for_status()

        with open(path, "wb") as f:
            f.write(response.content)

        print(f"✔ Saved {name}")

    except Exception as e:
        print(f"❌ Failed to download {name}: {e}")

for name, url in logos.items():
    download_logo(name, url)

print("\n🎉 All logo downloads processed.")
