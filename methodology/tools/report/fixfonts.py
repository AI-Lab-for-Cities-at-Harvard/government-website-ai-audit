"""Reference word/fontTable.xml from document.xml.rels (docx 9.0.2 writes it unreferenced). Usage: fixfonts.py in.docx out.docx"""
import sys, zipfile, re
src, dst = sys.argv[1], sys.argv[2]
zin = zipfile.ZipFile(src)
zout = zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED)
for item in zin.infolist():
    if item.filename.endswith("/"): continue
    data = zin.read(item.filename)
    if item.filename == "word/_rels/document.xml.rels" and b"fontTable" not in data:
        data = data.replace(b"</Relationships>", b'<Relationship Id="rIdFontTable1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/fontTable" Target="fontTable.xml"/></Relationships>')
    if item.filename == "[Content_Types].xml" and b"/word/fontTable.xml" not in data:
        data = data.replace(b"</Types>", b'<Override PartName="/word/fontTable.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.fontTable+xml"/></Types>')
    zout.writestr(item, data)
zout.close()
print("fixed", dst)
