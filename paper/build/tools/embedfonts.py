import zipfile,sys,shutil,re
src=sys.argv[1]; tx=sys.argv[2]; tmp=src+'.tmp'
zin=zipfile.ZipFile(src); names=zin.namelist()
zout=zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED)
K='{00000000-0000-0000-0000-000000000000}'
font=('<w:font w:name="Old Standard TT"><w:embedRegular w:fontKey="%s" r:id="rIdOS1" w:subsetted="0"/>'
      '<w:embedBold w:fontKey="%s" r:id="rIdOS2" w:subsetted="0"/><w:embedItalic w:fontKey="%s" r:id="rIdOS3" w:subsetted="0"/></w:font>')%(K,K,K)
rels=('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
 +''.join('<Relationship Id="rIdOS%d" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/font" Target="fonts/OldStandardTT-%s.ttf"/>'%(i+1,n) for i,n in enumerate(['regular','bold','italic']))+'</Relationships>')
for it in zin.infolist():
    b=zin.read(it.filename)
    if it.filename=='word/fontTable.xml':
        s=b.decode('utf-8')
        if 'xmlns:r=' not in s: s=s.replace('<w:fonts ','<w:fonts xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" ',1)
        s=s.replace('</w:fonts>',font+'</w:fonts>'); b=s.encode()
    if it.filename=='[Content_Types].xml':
        s=b.decode('utf-8')
        if 'Extension="ttf"' not in s: s=s.replace('<Default ','<Default Extension="ttf" ContentType="application/x-font-ttf"/><Default ',1)
        b=s.encode()
    if it.filename=='word/settings.xml':
        s=b.decode('utf-8')
        if 'embedTrueTypeFonts' not in s: s=re.sub(r'(<w:settings[^>]*>)',r'\1<w:embedTrueTypeFonts w:val="1"/>',s,1)
        b=s.encode()
    zout.writestr(it,b)
assert 'word/fontTable.xml' in names
zout.writestr('word/_rels/fontTable.xml.rels',rels)
for n in ['regular','bold','italic']:
    zout.write(f'{tx}/word/fonts/OldStandardTT-{n}.ttf',f'word/fonts/OldStandardTT-{n}.ttf')
zout.close(); shutil.move(tmp,src)
