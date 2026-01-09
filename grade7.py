import requests
import pdfplumber
from io import BytesIO

# 1. Your unique file ID from the link
file_id = "12Vb6W1_Vzn9BEH2MsM2WmUwWL5OKoucK"

# 2. Use the DIRECT DOWNLOAD URL format
# This skips the Google Drive viewer and gets the raw PDF bytes
url = f"https://drive.google.com/uc?export=download&id={file_id}"

response = requests.get(url)

# 3. Check if we actually got a PDF (and not a login or error page)
if response.status_code == 200 and b'%PDF' in response.content[:4]:
    with pdfplumber.open(BytesIO(response.content)) as pdf:
        # Loop through pages and extract text
        for page in pdf.pages:
            content = page.extract_text()
            print(f"--- Page {page.page_number} ---")
            print(content)
else:
    print("Error: The downloaded file is not a valid PDF.")
    print("Ensure the file is shared as 'Anyone with the link can view'.")