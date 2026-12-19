import zipfile,re,sys,shutil
src=sys.argv[1]; tmp=src+'.tmp'
zin=zipfile.ZipFile(src); zout=zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED)
for it in zin.infolist():
    b=zin.read(it.filename)
    if it.filename=='word/document.xml':
        d=b.decode('utf-8')
        d=re.sub(r'<w:tbl>.*?</w:tbl>',lambda m:m.group(0).replace('<w:pStyle w:val="Compact" />','<w:pStyle w:val="TableText" />'),d,flags=re.S)
        b=d.encode('utf-8')
    if it.filename=='word/styles.xml':
        s=b.decode('utf-8')
        st='<w:style w:type="paragraph" w:customStyle="1" w:styleId="TableText"><w:name w:val="Table Text"/><w:basedOn w:val="Compact"/><w:pPr><w:spacing w:before="10" w:after="10" w:line="228" w:lineRule="auto"/></w:pPr><w:rPr><w:sz w:val="18"/><w:szCs w:val="18"/></w:rPr></w:style>'
        s=s.replace('</w:styles>',st+'</w:styles>'); b=s.encode('utf-8')
    zout.writestr(it,b)
zout.close(); shutil.move(tmp,src)
