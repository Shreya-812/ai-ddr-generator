import pdfplumber
import pytesseract
from PIL import Image
import tempfile
import os
import re
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

class ReportExtractor:

    # -------------------------------
    # Inspection Text (Normal PDF)
    # -------------------------------
    def extract_text(self, file_path: str) -> str:

        text = ""

        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"

        return text.strip()


    # --------------------------------------
    # Thermal Stats (OCR + Smart Pairing)
    # --------------------------------------
    def extract_thermal_stats(self, pdf_path: str):

        all_hotspots = []
        all_coldspots = []

        with pdfplumber.open(pdf_path) as pdf:

            for page in pdf.pages:

                # Convert page to image
                image = page.to_image(resolution=300)

                with tempfile.NamedTemporaryFile(
                    suffix=".png",
                    delete=False
                ) as tmp:

                    image.save(tmp.name, format="PNG")
                    img_path = tmp.name

                # OCR page
                text = pytesseract.image_to_string(
                    Image.open(img_path)
                )

                os.remove(img_path)

                # Normalize
                text = text.replace("\n", " ")
                text = text.replace("Â", "")
                text = re.sub(r"\s+", " ", text)

                # Extract ALL temperature values on this page
                temps = re.findall(
                    r"([0-9]+\.?[0-9]*)\s*°?\s*C",
                    text
                )

                # Convert & filter realistic temperatures
                temps = [
                    float(t)
                    for t in temps
                    if 10.0 <= float(t) <= 60.0
                ]

                # If at least 2 temps exist,
                # assume highest = hotspot, lowest = coldspot
                if len(temps) >= 2:
                    page_hot = max(temps)
                    page_cold = min(temps)

                    all_hotspots.append(page_hot)
                    all_coldspots.append(page_cold)

        if not all_hotspots or not all_coldspots:
            return {
                "hotspot_avg": "Not Available",
                "coldspot_avg": "Not Available",
                "hotspot_range": "Not Available",
                "coldspot_range": "Not Available",
                "samples": 0
            }

        return {
            "hotspot_avg": round(
                sum(all_hotspots) / len(all_hotspots), 2
            ),
            "coldspot_avg": round(
                sum(all_coldspots) / len(all_coldspots), 2
            ),
            "hotspot_range": f"{min(all_hotspots)}–{max(all_hotspots)} °C",
            "coldspot_range": f"{min(all_coldspots)}–{max(all_coldspots)} °C",
            "samples": len(all_hotspots)
        }
