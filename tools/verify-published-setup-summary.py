#!/usr/bin/env python3
"""Verify signed production native OLED compatibility, without IPK build."""
import argparse, ast, hashlib, json, subprocess, tempfile, types
from pathlib import Path
import xml.etree.ElementTree as ET
PUBKEY=bytes.fromhex('fdf66f6da7b63c25b9d2d95022fee56241d8758525fbbedb4ffd6adaf4e7cba5')
PREFIX='update/runtime/'
def require(ok,msg):
    if not ok: raise ValueError(msg)
def read_git(path):
    return subprocess.check_output(['git','show','HEAD:'+path],timeout=60)
def sha(b):return hashlib.sha256(b).hexdigest()
def verified_runtime():
    raw,sig=read_git(PREFIX+'manifest.json'),read_git(PREFIX+'manifest.sig')
    require(len(sig)==64,'Signature length differs')
    with tempfile.TemporaryDirectory() as d:
        p=Path(d); (p/'manifest').write_bytes(raw); (p/'sig').write_bytes(sig)
        # Standard DER SubjectPublicKeyInfo for Ed25519; key extracted from published 1.0.154 decoder.
        (p/'key.der').write_bytes(bytes.fromhex('302a300506032b6570032100')+PUBKEY)
        subprocess.run(['openssl','pkeyutl','-verify','-pubin','-inkey',str(p/'key.der'),'-keyform','DER','-rawin','-in',str(p/'manifest'),'-sigfile',str(p/'sig')],check=True)
    m=json.loads(raw)
    require(m['format']=='warder-fullhdglass-runtime-v1' and m['abi']==1 and m['generation']>=15,'Current signed runtime does not include reviewed adaptation')
    outputs={}
    for n in ('runtime_setup_summary.py','service.py'):
        r=m['files'][n]; b=read_git(PREFIX+'blobs/'+r['sha256'])
        require(len(b)==r['size'] and sha(b)==r['sha256'],'Signed runtime object differs: '+n)
        outputs[n]=b
    return outputs
def module(atv=True,skin='hd_glass17/skin.xml'):
 return types.SimpleNamespace(isATV=atv,SKINXML='/usr/share/enigma2/hd_glass17/skin.xml',config=types.SimpleNamespace(skin=types.SimpleNamespace(primary_skin=types.SimpleNamespace(value=skin))))
def reg(xml,path='/usr/share/enigma2/hd_glass17/'):
 return {'SetupSummary':(ET.fromstring(xml),path)}

def verify(upstream,skin):
    tree=ast.parse((upstream/'Screens/Setup.py').read_bytes())
    summary=next(n for n in tree.body if isinstance(n,ast.ClassDef) and n.name=='SetupSummary')
    fields={n.targets[0].slice.value for n in ast.walk(summary) if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Subscript) and isinstance(n.targets[0].value,ast.Name) and n.targets[0].value.id=='self' and isinstance(n.targets[0].slice,ast.Constant)}
    old={'SetupTitle','SetupEntry','SetupValue'}
    if old<=fields:
        print('Native legacy SetupSummary aliases present; unchanged legacy contract')
        return
    require(not old & fields and {'entry','value'}<=fields,'Unreviewed native intermediate alias contract')
    parent=ast.parse((upstream/'Screens/Screen.py').read_bytes())
    parent_cls=next(n for n in parent.body if isinstance(n,ast.ClassDef) and n.name=='ScreenSummary')
    require(any(isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Subscript) and isinstance(n.targets[0].value,ast.Name) and n.targets[0].value.id=='self' and isinstance(n.targets[0].slice,ast.Constant) and n.targets[0].slice.value=='Title' for n in ast.walk(parent_cls)),'Native inherited Title missing')
    start=ast.parse((upstream/'StartEnigma.py').read_bytes())
    ctor=next(n for n in ast.walk(start) if isinstance(n,ast.FunctionDef) and n.name=='doInstantiateDialog')
    require('dialog = screen(' in ast.unparse(ctor.body[0]) and 'readSkin' in ast.unparse(ctor.body[2]),'Native instantiation order differs')
    objects=verified_runtime()
    service=ast.parse(objects['service.py'])
    activate=next(n for n in service.body if isinstance(n,ast.FunctionDef) and n.name=='activate')
    require(any(isinstance(n,ast.ImportFrom) and n.module=='runtime_setup_summary' and n.level==1 and any(a.name=='install' and a.asname=='install_setup_summary' for a in n.names) for n in ast.walk(activate)) and any(isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id=='install_setup_summary' and len(n.args)==1 and isinstance(n.args[0],ast.Name) and n.args[0].id=='original' for n in ast.walk(activate)),'Signed activation hook missing')
    ns={}
    exec(compile(objects['runtime_setup_summary.py'],'runtime_setup_summary.py','exec'),ns)
    repair,install,ALIASES=ns['repair'],ns['install'],ns['ALIASES']
    xmls=[ET.tostring(node,encoding='unicode') for node in ET.parse(skin).getroot().findall('screen') if node.get('name')=='SetupSummary']
    require(len(xmls)==2 and {ET.fromstring(x).get('id') for x in xmls}=={'1','2'},'Expected two OLED layouts')
    for x in xmls:
     r=reg(x); old=r['SetupSummary'][0]; orig=ET.tostring(old)
     native={'entry':object(),'value':object(),'Title':object()}
     assert repair(native,module(),r)
     new=r['SetupSummary'][0]
     assert ET.tostring(old)==orig
     for a,b in zip(old,new):
      assert a.tag==b.tag and {k:v for k,v in a.attrib.items() if k!='source'}=={k:v for k,v in b.attrib.items() if k!='source'}
      assert b.get('source') in native
     assert not repair(native,module(),r)
     for kwargs in ({'atv':False},{'skin':'other/skin.xml'}):
      r=reg(x); assert not repair(native,module(**kwargs),r)
     r=reg(x,path='/other');assert not repair(native,module(),r)
     r=reg(x);assert not repair(dict(native,SetupTitle=object(),SetupEntry=object(),SetupValue=object()),module(),r)
     r=reg(x);assert not repair({'entry':object(),'value':object()},module(),r)
     r=reg(x);r['SetupSummary'][0][0].set('render','Pixmap');assert not repair(native,module(),r)
     r=reg(x)
     class Native(dict):
      def __init__(self,parent):
       self.update(native)
       self.parent=parent
     assert install(module(),Native,r);assert not install(module(),Native,r)
     obj=Native('parent');assert obj.parent=='parent' and set(obj)==set(native) and all(n.get('source') in obj for n in r['SetupSummary'][0])
     print('OLED mock/negative/idempotent pass',old.get('id'))
    print('PASS: live signed runtime resolves reviewed native OLED source aliases, other geometry/systems retained')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--upstream',required=True,type=Path);p.add_argument('--skin',default=Path('source/package-root/usr/share/enigma2/hd_glass17/skin.xml'),type=Path);a=p.parse_args();verify(a.upstream,a.skin)
