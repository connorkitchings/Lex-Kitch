import zipfile
import os

os.makedirs('mock_docx/word', exist_ok=True)

xml_content = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
    <w:body>
        <w:p>
            <w:r>
                <w:t>COMMERCIAL LEASE AGREEMENT</w:t>
            </w:r>
        </w:p>
        <w:p>
            <w:r>
                <w:t>Commencement Date: 2026-06-15</w:t>
            </w:r>
        </w:p>
        <w:p>
            <w:r>
                <w:t>Monthly Rent: $5,000</w:t>
            </w:r>
        </w:p>
        <w:p>
            <w:r>
                <w:t>Section 8. Indemnification</w:t>
            </w:r>
        </w:p>
        <w:p>
            <w:r>
                <w:t>Tenant will indemnify, defend, and hold harmless Owner, its agents, and employees from and against any and all claims, liabilities, damages, or costs (including reasonable attorneys' fees) arising from Tenant's use of the Premises.</w:t>
            </w:r>
        </w:p>
    </w:body>
</w:document>
"""

with open('mock_docx/word/document.xml', 'w') as f:
    f.write(xml_content)

with zipfile.ZipFile('data/test_samples/mimic_lease.docx', 'w') as z:
    z.write('mock_docx/word/document.xml', 'word/document.xml')

print("Mock DOCX created at data/test_samples/mimic_lease.docx")
