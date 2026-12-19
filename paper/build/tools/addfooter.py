"""Add a centered page-number footer to a pandoc-made docx."""
import sys, zipfile, shutil, re, os, tempfile
src = sys.argv[1]
tmp = tempfile.mktemp(suffix=".docx")
zin = zipfile.ZipFile(src)
files = {n: zin.read(n) for n in zin.namelist()}
zin.close()
footer = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
 '<w:ftr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
 '<w:p><w:pPr><w:jc w:val="center"/></w:pPr>'
 '<w:r><w:rPr><w:sz w:val="18"/></w:rPr><w:fldChar w:fldCharType="begin"/></w:r>'
 '<w:r><w:rPr><w:sz w:val="18"/></w:rPr><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>'
 '<w:r><w:rPr><w:sz w:val="18"/></w:rPr><w:fldChar w:fldCharType="separate"/></w:r>'
 '<w:r><w:rPr><w:sz w:val="18"/></w:rPr><w:t>1</w:t></w:r>'
 '<w:r><w:rPr><w:sz w:val="18"/></w:rPr><w:fldChar w:fldCharType="end"/></w:r>'
 '</w:p></w:ftr>')
files["word/footer_pn.xml"] = footer.encode()
rels = files["word/_rels/document.xml.rels"].decode()
rels = rels.replace("</Relationships>",
 '<Relationship Id="rIdFtrPN" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer_pn.xml"/></Relationships>')
files["word/_rels/document.xml.rels"] = rels.encode()
ct = files["[Content_Types].xml"].decode()
ct = ct.replace("</Types>",
 '<Override PartName="/word/footer_pn.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/></Types>')
files["[Content_Types].xml"] = ct.encode()
doc = files["word/document.xml"].decode()
if 'xmlns:r=' not in doc[:2000]:
    doc = doc.replace('<w:document ', '<w:document xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" ', 1)
i = doc.rfind("<w:sectPr")
j = doc.find(">", i)
doc = doc[:j+1] + '<w:footerReference w:type="default" r:id="rIdFtrPN"/>' + doc[j+1:]
import re as _re
def _keep(m):
    para=m.group(0)
    if "<w:drawing" not in para: return para
    if "<w:pPr>" in para: return para.replace("<w:pPr>","<w:pPr><w:keepNext/>",1)
    return _re.sub(r"^(<w:p(?: [^>]*)?>)", r"\1<w:pPr><w:keepNext/></w:pPr>", para, count=1)
doc=_re.sub(r"<w:p(?: [^>]*)?>.*?</w:p>", _keep, doc, flags=_re.S)
files["word/document.xml"] = doc.encode()
with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as z:
    for n, b in files.items():
        z.writestr(n, b)
shutil.move(tmp, src)
print("footer added")
