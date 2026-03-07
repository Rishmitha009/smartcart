# from xhtml2pdf import pisa
# from io import BytesIO

# def generate_pdf(template_html):
#     pdf = BytesIO()
#     pisa_status = pisa.CreatePDF(template_html, dest=pdf)

#     if pisa_status.err:
#         return None
#     return pdf

from io import BytesIO
from xhtml2pdf import pisa

def generate_pdf(html):

    result = BytesIO()
    pdf = pisa.CreatePDF(html, dest=result)

    if not pdf.err:
        return result.getvalue()
    return None


  