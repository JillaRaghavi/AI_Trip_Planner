import os
import json
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


def generate_itinerary_pdf(trip):
    # ✅ Cross-platform safe path
    base_dir = os.path.dirname(os.path.abspath(__file__))
    pdf_dir = os.path.join(base_dir, "generated_pdfs")

    # create folder if not exists
    os.makedirs(pdf_dir, exist_ok=True)

    file_path = os.path.join(pdf_dir, f"trip_{trip['id']}.pdf")

    itinerary = json.loads(trip["itinerary"])

    c = canvas.Canvas(file_path, pagesize=A4)
    width, height = A4
    y = height - 40

    c.setFont("Helvetica-Bold", 16)
    c.drawString(40, y, f"Trip to {trip['destination']}")
    y -= 30

    for day in itinerary["itinerary"]:
        c.setFont("Helvetica-Bold", 14)
        c.drawString(40, y, f"Day {day['day']}")
        y -= 20

        c.setFont("Helvetica", 11)
        for time in ["morning", "afternoon", "evening"]:
            text = f"{time.title()}: {day[time]['place']} – {day[time]['activity']}"
            c.drawString(60, y, text)
            y -= 15

        y -= 10
        if y < 100:
            c.showPage()
            y = height - 40

    c.save()
    return file_path