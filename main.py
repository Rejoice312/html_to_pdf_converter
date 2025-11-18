from fastapi import FastAPI
from pydantic import BaseModel
from playwright.sync_api import sync_playwright
import base64

app = FastAPI()

class HTMLRequest(BaseModel):
    html: str

@app.post("/html-to-pdf")
def html_to_pdf(payload: HTMLRequest):
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            
            # 1. Set the content and tell Playwright to emulate print media
            page.emulate_media(media="print")
            page.set_content(payload.html, wait_until="networkidle")
            
            # 2. Add 'print_background=True' to ensure colors/backgrounds from CSS are rendered
            pdf_bytes = page.pdf(
                format="A4", 
                print_background=True,
                prefer_css_page_size=True # Honors the @page size defined in CSS
            )
            browser.close()
            
            # Return base64 so JSON can transport it safely
            return {"pdf_base64": base64.b64encode(pdf_bytes).decode()}
    except Exception as e:
        # Catch any Playwright or PDF generation error and return an informative message
        return {"error": f"PDF generation failed: {str(e)}"}