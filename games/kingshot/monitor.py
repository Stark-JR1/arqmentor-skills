"""Read-only foreground-checked ADB screenshot monitor. Run locally, not in Codex."""
import argparse, hashlib, io, json, pathlib, re, subprocess, tempfile, time
from PIL import Image
from vision import analyze
from memory import ingest
PACKAGE='com.run.tower.defense'
def foreground(text):
    # Only accept one unambiguous resumed activity; Android builds vary.
    packages=set()
    for line in text.splitlines():
        if re.search(r'\b(?:topResumedActivity|mResumedActivity)\s*[:=]',line):
            match=re.search(r'\b([a-zA-Z0-9_.]+)/[a-zA-Z0-9_.$]+',line)
            if match: packages.add(match.group(1))
    return packages == {PACKAGE}
def adb_call(adb,serial,*args):
    return subprocess.run([adb,'-s',serial,*args],capture_output=True,timeout=20,check=True).stdout
def capture(adb,serial):
    def focused():
        return foreground(adb_call(adb,serial,'shell','dumpsys','activity','activities').decode('utf-8','replace'))
    if not focused():raise RuntimeError('Kingshot nao confirmado em primeiro plano; nenhuma captura armazenada')
    data=adb_call(adb,serial,'exec-out','screencap','-p')
    if not focused():raise RuntimeError('Foco mudou durante captura; descarte')
    if not data.startswith(b'\x89PNG\r\n\x1a\n'):raise RuntimeError('Invalid PNG')
    with Image.open(io.BytesIO(data)) as im:
        if im.format!='PNG' or im.width*im.height>20_000_000:raise ValueError('Invalid screenshot')
        im.verify()
    return data
def tick(args,last_hash):
    data=capture(args.adb,args.serial);key=hashlib.sha256(data).hexdigest()
    if key==last_hash:return key,False
    with tempfile.TemporaryDirectory() as d:
        png=pathlib.Path(d)/'capture.png';png.write_bytes(data)
        report=analyze(png,args.tesseract,args.lang)
    report['source']='local_adb_ephemeral'
    if report['classification']['status']=='STOP_COMMERCIAL_OR_CURRENCY':
        # Do not persist the raw screenshot or OCR text for a possible checkout.
        report['lines']=[];report['numbers']=[]
    ingest(args.db,report)
    print(json.dumps({'hash':key,'status':report['classification']['status'],'candidate':report['classification']['candidate'],'new_lines':len(report['lines']),'real_execution':False},ensure_ascii=True),flush=True)
    return key,report['classification']['status']!='REVIEW_ONLY'
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--adb',required=True);p.add_argument('--serial',required=True)
    p.add_argument('--tesseract');p.add_argument('--lang');p.add_argument('--db',default='memory.sqlite')
    p.add_argument('--interval',type=int,default=30);p.add_argument('--watch',action='store_true')
    args=p.parse_args();last=None
    try:
        while True:
            last,stop=tick(args,last)
            if stop or not args.watch:return
            time.sleep(max(15,args.interval))
    except KeyboardInterrupt:print('Monitor encerrado')
    except Exception as e:raise SystemExit('STOP: '+str(e))
if __name__=='__main__':main()
