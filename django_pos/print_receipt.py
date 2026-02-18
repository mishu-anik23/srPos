import os
from django_pos.wsgi import *
from django_pos import settings
from django.template.loader import get_template
from django_pos.pdf_utils import html_to_pdf


def print_receipt():
    template = get_template("sales/receipt_pdf.html")
    context = {"name": "Jorge"}
    html_template = template.render(context)

    # CSS Bootstrap (optional)
    css_url = os.path.join(
        settings.BASE_DIR, 'static/css/receipt_pdf/bootstrap.min.css')

    pdf_bytes = html_to_pdf(html_template, css_path=css_url)
    with open("receipt.pdf", "wb") as f:
        f.write(pdf_bytes)

