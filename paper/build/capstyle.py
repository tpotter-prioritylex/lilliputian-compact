import sys,zipfile,shutil,re,os
p=sys.argv[1];tmp=p+'.tmp'
zi=zipfile.ZipFile(p);zo=zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED)
for it in zi.infolist():
    d=zi.read(it.filename)
    if it.filename=='word/styles.xml':
        s=d.decode()
        m=re.search(r'(<w:style [^>]*w:styleId="FigCaption"[^>]*>)(.*?)(</w:style>)',s,re.S)
        assert m, 'no FigCaption'
        body=m.group(2)
        body=re.sub(r'<w:rPr>.*?</w:rPr>','',body,flags=re.S)
        body=re.sub(r'<w:pPr>.*?</w:pPr>','',body,flags=re.S)
        body+='<w:pPr><w:spacing w:before="60" w:after="200"/></w:pPr><w:rPr><w:rFonts w:ascii="Liberation Sans" w:hAnsi="Liberation Sans" w:cs="Liberation Sans"/><w:sz w:val="18"/><w:szCs w:val="18"/></w:rPr>'
        s=s[:m.start()]+m.group(1)+body+m.group(3)+s[m.end():]
        d=s.encode()
    zo.writestr(it,d)
zo.close();shutil.move(tmp,p)
