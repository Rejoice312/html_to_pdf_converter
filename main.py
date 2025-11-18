from fastapi import FastAPI
from pydantic import BaseModel
from playwright.sync_api import sync_playwright
import base64

app = FastAPI()

class HTMLRequest(BaseModel):
    html: str

@app.post("/html-to-pdf")
def html_to_pdf(payload: HTMLRequest):
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.set_content(payload.html, wait_until="networkidle")
        pdf_bytes = page.pdf(format="A4")
        browser.close()
        
    # Return base64 so JSON can transport it safely
    return {"pdf_base64": base64.b64encode(pdf_bytes).decode()}
