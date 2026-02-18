"""
PDF generation helper using xhtml2pdf (works on Windows without GTK/WeasyPrint).
"""
from io import BytesIO
from xhtml2pdf import pisa


def html_to_pdf(html_string, css_path=None):
    """
    Render HTML string to PDF bytes.
    Optionally inject CSS from a file into the HTML before conversion.
    """
    if css_path:
        try:
            with open(css_path, "r", encoding="utf-8") as f:
                css_content = f.read()
            # Inject CSS before </head> so layout/styles apply
            if "</head>" in html_string:
                html_string = html_string.replace(
                    "</head>", f"<style>{css_content}</style></head>"
                )
            else:
                html_string = f"<style>{css_content}</style>{html_string}"
        except OSError:
            pass  # Proceed without external CSS
    result = BytesIO()
    pisa_status = pisa.CreatePDF(html_string, dest=result, encoding="utf-8")
    if pisa_status.err:
        raise RuntimeError("PDF generation failed")
    return result.getvalue()
