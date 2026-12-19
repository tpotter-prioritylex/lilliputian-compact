import zipfile,re,sys,shutil
src=sys.argv[1]; tmp=src+'.tmp'
zin=zipfile.ZipFile(src); zout=zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED)
def fix(m):
    t=m.group(0)
    # rows never split
    t=re.sub(r'<w:trPr\s*/>','<w:trPr><w:cantSplit/></w:trPr>',t)
    t=re.sub(r'<w:tr>(?!<w:trPr)','<w:tr><w:trPr><w:cantSplit/></w:trPr>',t)
    t=re.sub(r'<w:tr( [^>]*)?>(?!<w:trPr)',lambda x:x.group(0)+'<w:trPr><w:cantSplit/></w:trPr>',t)
    rows=len(re.findall(r'<w:tr[ >]',t))
    if rows<=22:  # keep whole table on one page
        t=t.replace('<w:pPr><w:pStyle w:val="TableText" />','<w:pPr><w:pStyle w:val="TableText" /><w:keepNext/>')
    return t
for it in zin.infolist():
    b=zin.read(it.filename)
    if it.filename=='word/document.xml':
        d=b.decode('utf-8')
        d=re.sub(r'<w:tbl>.*?</w:tbl>',fix,d,flags=re.S)
        b=d.encode('utf-8')
    zout.writestr(it,b)
zout.close(); shutil.move(tmp,src)
