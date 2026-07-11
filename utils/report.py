from reportlab.pdfgen import canvas


def create_report(report):

    pdf = canvas.Canvas("Interview_Report.pdf")

    y = 800

    for line in report.split("\n"):

        pdf.drawString(40, y, line)

        y -= 20

    pdf.save()