from pathlib import Path
from src.api_connector import connect_drive

BASE_PATH = Path().cwd()
API_FILE_PATH = BASE_PATH / "api"


def list_files(drive):
    results = drive.files().list(
        pageSize=20,
        fields="files(id, name, mimeType, size)"
    ).execute()

    files = results.get("files", [])

    for file in files:
        print(
            file["name"],
            file["id"],
            file["mimeType"]
        )

    return files

def main():
    drive = connect_drive(
        credential=API_FILE_PATH / "credentials.json",
        token=API_FILE_PATH / "token.json"
    )

    list_files(drive)
    return

# if "__name__" == "__main__":
#     try:
#         main()
#     except Exception as e:
#         print(e)
main()