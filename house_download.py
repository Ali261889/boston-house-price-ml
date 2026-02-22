
import os
import shutil
import kagglehub

DATASET = "fedesoriano/the-boston-houseprice-data"
CSV_NAME = "boston.csv"  

def main() -> None:
    os.makedirs("data", exist_ok=True)

    path = kagglehub.dataset_download(DATASET)
    print("Downloaded dataset folder:", path)

    files = os.listdir(path)
    print("Files in downloaded folder:", files)

    src = os.path.join(path, CSV_NAME)
    dst = os.path.join("data", CSV_NAME)

    if not os.path.exists(src):
        raise FileNotFoundError(
            f"Could not find '{CSV_NAME}' in downloaded folder.\n"
            f"Available files: {files}\n"
            f"Fix: update CSV_NAME in house_download.py to the correct file name."
        )

    shutil.copyfile(src, dst)
    print("Saved CSV to:", dst)

if __name__ == "__main__":
    main()