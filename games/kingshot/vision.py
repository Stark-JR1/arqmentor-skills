"""Local only, read-only screenshot analysis. No Android interaction or network."""
import argparse,csv,hashlib,io,json,os,pathlib,re,shutil,subprocess,sys,tempfile,unicodedata
from datetime import datetime,timezone
from PIL import Image, ImageOps
ROOT=pathlib.Path(__file__).resolve().parent
RULES={
 'city': ('sawmill','serraria','kitchen','cozinha','alarm bell','sino de alarme','defense tower','torre de defesa','quarry','pedreira'),
 'drill': ('hero drill','drill slot','level resets','drill instructors','instrutores','vagas de treinamento'),
 'growth': ('crescimento','missoes principais','missoes secundarias','main missions','side missions'),
 'growth_event': ('path of growth','daily login','login days','login for','realm journey'),
 'heroes': ('herois','heroes','hero level','hero power','heroes power','habilidades'),
 'alliance': ('alliance info','alliance leader','alianca','lider da alianca','alliance members','membros','members'),
 'research': ('academy','academia','research','pesquisa','tecnologia'),
 'training': ('training','treinamento','train troops','treinar tropas'),
 'deployment': ('deployment','deploy troops','deploy','heroic infantry','heroic cavalry','heroic archer','formacao','march capacity','capacidade de marcha'),
 'town_center': ('town center','town center stats','centro da cidade','centro urbano'),
 'inventory': ('inventory','inventario','mochila','backpack'),
 'daily': ('daily missions','missoes diarias','daily quests','tarefas diarias'),
 'intel': ('intel missions','watchtower intel','missoes de inteligencia'),
 'world': ('world map','mapa mundial','gathering','coleta'),
 'events': ('events','eventos','event rewards','recompensas do evento'),
}
CURRENCY=re.compile(r'[$€£¥₹₩]|\b(?:brl|usd|eur)\b|\b(?:compr(?:ar|a|as)|purchase|buy|checkout|pagamento|pagar|recharge|top[ -]?up|vip|oferta|offer|gemas|gems|assinatura|subscription|pack|pacote|cartao semanal|weekly card|monthly card|daily deals)\b')
NUMBER=re.compile(r'(?<!\w)\d+(?:[.,]\d+)*(?:\s?[KMBkmb](?!\w))?(?!\w)')
FRACTION=re.compile(r'(?<!\d)\d+\s*/\s*\d+(?!\d)')
TIME=re.compile(r'\b\d{1,2}:\d{2}(?::\d{2})?\b')
def norm(text):
 return ''.join(c for c in unicodedata.normalize('NFKD',text.casefold()) if not unicodedata.combining(c))
def classify(text):
 t=re.sub(r"\s+", " ", norm(text))
 signals=list(dict.fromkeys(m.group() for m in CURRENCY.finditer(t)))
 scores={k:[x for x in v if re.search(r'(?<!\w)'+re.escape(x)+r'(?!\w)',t)] for k,v in RULES.items()}
 ranked=sorted(((len(v),k,v) for k,v in scores.items() if v),reverse=True)
 suggested=ranked[0][1] if ranked and ranked[0][0]>=2 and (len(ranked)==1 or ranked[0][0]>ranked[1][0]) else None
 return {'candidate':suggested,'evidence':{k:v for k,v in scores.items() if v},'commercial_signals':signals,'status':'STOP_COMMERCIAL_OR_CURRENCY' if signals else 'REVIEW_ONLY' if suggested else 'UNKNOWN','authorized_device_action':False}
def summarize(lines):
 result=[]
 for line in lines:
  t=line['text']
  if not t.strip(): continue
  matches=list(dict.fromkeys(FRACTION.findall(t)+TIME.findall(t)+NUMBER.findall(t)))
  if matches:result.append({'text':t,'numeric_candidates':matches,'confidence':line['confidence'],'bbox':line['bbox'],'verified':False})
 return result
def find_tesseract(explicit):
 if explicit: return explicit
 if os.environ.get('TESSERACT_EXE'): return os.environ['TESSERACT_EXE']
 exe=shutil.which('tesseract')
 if exe:return exe
 for p in [r'C:\Program Files\Tesseract-OCR\tesseract.exe',r'C:\Program Files (x86)\Tesseract-OCR\tesseract.exe',r'X:\02_RUNTIME\Tesseract-OCR\tesseract.exe']:
  if pathlib.Path(p).is_file():return p
 raise RuntimeError('Tesseract nao encontrado. Informe --tesseract CAMINHO')
def languages(exe):
 r=subprocess.run([exe,'--list-langs'],capture_output=True,text=True,encoding='utf-8',errors='replace',check=True,timeout=20)
 return set(r.stdout.splitlines()[1:])
def extract(tsv,scale=1):
 groups={}
 for row in csv.DictReader(io.StringIO(tsv),delimiter='\t',quoting=csv.QUOTE_NONE):
  word=(row.get('text') or '').strip()
  try: conf=float(row['conf'])
  except (ValueError,KeyError,TypeError):continue
  if not word or conf<0:continue
  key=tuple(row.get(k) for k in ('page_num','block_num','par_num','line_num'))
  x,y,w,h=[int(row[k]) for k in ('left','top','width','height')]
  groups.setdefault(key,[]).append((word,conf,x,y,w,h))
 lines=[]
 for items in groups.values():
  left=min(i[2] for i in items);top=min(i[3] for i in items);right=max(i[2]+i[4] for i in items);bottom=max(i[3]+i[5] for i in items)
  lines.append({'text':' '.join(i[0] for i in items),'confidence':round(sum(i[1] for i in items)/len(items),1),'bbox':[round(n/scale) for n in (left,top,right,bottom)]})
 return lines
def analyze(path,exe=None,lang=None,reference=False):
 path=pathlib.Path(path)
 data=path.read_bytes()
 with Image.open(io.BytesIO(data)) as original:
  size=original.size
  if size[0]*size[1]>20_000_000:raise ValueError('Imagem muito grande')
  scale=2 if size[0]<900 else 1
  image=ImageOps.autocontrast(ImageOps.grayscale(original)).resize((size[0]*scale,size[1]*scale),Image.Resampling.LANCZOS)
 exe=find_tesseract(exe);available=languages(exe)
 lang=lang or ('por+eng' if {'por','eng'}<=available else 'por' if 'por' in available else 'eng')
 if not set(lang.split('+'))<=available:raise RuntimeError('Idiomas OCR ausentes: '+lang)
 with tempfile.TemporaryDirectory() as d:
  tmp=pathlib.Path(d)/'input.png';image.save(tmp)
  proc=subprocess.run([exe,str(tmp),'stdout','-l',lang,'--psm','11','tsv'],capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=60,check=True)
 lines=extract(proc.stdout,scale)
 result=classify('\n'.join(x['text'] for x in lines))
 return {'schema_version':1,'analysis_time_utc':datetime.now(timezone.utc).isoformat(),'source':str(path.resolve()),'source_kind':'public_reference' if reference else 'user_supplied_screenshot','sha256':hashlib.sha256(data).hexdigest(),'resolution':list(size),'ocr_language':lang,'warning':'OCR heuristico; nao prova seguranca, atualidade ou identidade. Valores nao verificados. Nenhuma acao autorizada.','classification':result,'lines':lines,'numbers':summarize(lines)}
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('image');p.add_argument('--tesseract');p.add_argument('--lang');p.add_argument('--out',default=str(ROOT/'report.json'));p.add_argument('--reference',action='store_true');a=p.parse_args()
 try:
  r=analyze(a.image,a.tesseract,a.lang,a.reference)
  dst=pathlib.Path(a.out)
  if dst.resolve()==pathlib.Path(a.image).resolve():raise ValueError('Saida igual a imagem')
  dst.parent.mkdir(parents=True,exist_ok=True)
  with tempfile.NamedTemporaryFile('w',encoding='utf-8',dir=dst.parent,delete=False) as f:
   json.dump(r,f,ensure_ascii=False,indent=2);temp=pathlib.Path(f.name)
  temp.replace(dst)
  print(json.dumps({'report':str(dst),'status':r['classification']['status'],'candidate':r['classification']['candidate'],'lines':len(r['lines']),'numeric_lines':len(r['numbers']),'ocr_language':r['ocr_language']},ensure_ascii=True))
 except Exception as e:
  print('ERRO: '+str(e),file=sys.stderr);return 1
 return 0
if __name__=='__main__':raise SystemExit(main())
