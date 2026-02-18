# Run from django_pos folder with venv activated:
#   cd django_pos
#   .\run_tests.ps1

Write-Host "=== Checking Django ===" -ForegroundColor Cyan
python manage.py check
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "`n=== Testing PDF helper (xhtml2pdf) ===" -ForegroundColor Cyan
python -c "
import sys; sys.path.insert(0, '..')
from django_pos.pdf_utils import html_to_pdf
html = '<html><body><h1>Test</h1><p>PDF works.</p></body></html>'
pdf = html_to_pdf(html)
assert len(pdf) > 100 and pdf[:4] == b'%PDF', 'PDF output invalid'
print('PDF helper OK, generated', len(pdf), 'bytes')
"

if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "`n=== All checks passed. Run: python manage.py runserver ===" -ForegroundColor Green
