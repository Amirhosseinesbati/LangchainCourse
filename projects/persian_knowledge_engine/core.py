"""Pure ingestion, chunk identity, ranking and version contracts."""
from collections import Counter
from dataclasses import dataclass
import csv
import hashlib
import io
import json
import math
from pathlib import Path
import re
import unicodedata

class Conflict(ValueError):
    """Stale or conflicting source version."""

@dataclass(frozen=True)
class Section:
    locator: str
    text: str

@dataclass(frozen=True)
class Chunk:
    id: str
    locator: str
    start: int
    text: str

def digest(value):
    return hashlib.sha256(json.dumps(value,ensure_ascii=False,sort_keys=True).encode()).hexdigest()

def parse_file(path, max_bytes=10_000_000):
    path=Path(path)
    with path.open("rb") as f:
        raw=f.read(max_bytes+1)
    if len(raw)>max_bytes:
        raise ValueError("file exceeds limit")
    ext=path.suffix.lower()
    if ext in {".txt",".md"}:
        sections=[Section("text",raw.decode("utf-8-sig"))]
    elif ext==".csv":
        reader=csv.DictReader(io.StringIO(raw.decode("utf-8-sig"),newline=""))
        if not reader.fieldnames or len(set(reader.fieldnames))!=len(reader.fieldnames):
            raise ValueError("missing or duplicate CSV headers")
        sections=[]
        for i,row in enumerate(reader,1):
            if None in row or any(v is None for v in row.values()):
                raise ValueError(f"malformed CSV row {i}")
            sections.append(Section(f"row:{i}","\n".join(f"{k}: {v}" for k,v in row.items())))
    elif ext==".pdf":
        from pypdf import PdfReader
        pdf=PdfReader(io.BytesIO(raw))
        if pdf.is_encrypted or len(pdf.pages)>300:
            raise ValueError("encrypted PDF or page limit")
        sections=[Section(f"page:{i}",page.extract_text() or "") for i,page in enumerate(pdf.pages,1)]
    else:
        raise ValueError("supported: txt, md, csv, pdf; OCR requires reviewed text")
    if not sections or any(not s.text.strip() for s in sections):
        raise ValueError("empty section; review extraction/OCR before indexing")
    return sections

def chunk_sections(sections,tenant,source,size=600,overlap=80):
    if not tenant or not source or not 0<=overlap<size:
        raise ValueError("invalid scope or chunk config")
    result=[]
    for section in sections:
        if not section.text.strip():
            raise ValueError("empty section")
        for start in range(0,len(section.text),size-overlap):
            body=section.text[start:start+size]
            key=digest([tenant,source,section.locator,start,size,overlap,body])
            if body.strip():
                result.append(Chunk(key,section.locator,start,body))
            if start+size>=len(section.text):
                break
    if not result or len({c.id for c in result})!=len(result):
        raise ValueError("missing or duplicate chunks")
    return result

def tokens(text):
    text=unicodedata.normalize("NFKC",text).translate(str.maketrans({"ك":"ک","ي":"ی","ى":"ی"}))
    return re.findall(r"[^\W_]+",text.replace("\u200c"," ").casefold())

def rank_bm25(query,docs,k=5,k1=1.5,b=.75):
    if k<=0: raise ValueError("positive k")
    if not docs: return []
    counts={key:Counter(tokens(text)) for key,text in docs.items()}
    avg=sum(sum(c.values()) for c in counts.values())/len(counts)
    if not avg: return []
    terms=set(tokens(query))
    df={t:sum(t in c for c in counts.values()) for t in terms}
    scores={}
    for key,c in counts.items():
        score=0.
        for term in terms:
            tf=c[term]
            if tf:
                idf=math.log(1+(len(docs)-df[term]+.5)/(df[term]+.5))
                score+=idf*tf*(k1+1)/(tf+k1*(1-b+b*sum(c.values())/avg))
        if score>0: scores[key]=score
    return sorted(scores,key=lambda key:(-scores[key],key))[:k]

def rrf(rankings,k=5,c=60):
    if k<=0 or c<=0: raise ValueError("positive k and c")
    scores=Counter()
    for ranking in rankings:
        for i,key in enumerate(dict.fromkeys(ranking),1):
            scores[key]+=1/(c+i)
    return sorted(scores,key=lambda key:(-scores[key],key))[:k]

def evaluate(ranked,relevant,k=5):
    if not relevant or k<=0: raise ValueError("nonempty qrels and positive k")
    top=ranked[:k]
    found=len(set(top)&set(relevant))
    first=next((i for i,key in enumerate(top,1) if key in relevant),None)
    return {"precision":found/k,"recall":found/len(relevant),"mrr":1/first if first else 0.}

def change_action(old,version,fingerprint,deleted):
    if version<1: raise ValueError("positive version")
    if old is None: return "write"
    old_version,old_fingerprint,old_deleted=old
    if version<old_version: raise Conflict("stale source version")
    if version==old_version:
        if fingerprint==old_fingerprint and deleted==old_deleted: return "skip"
        raise Conflict("same version, different content or metadata")
    return "write"

def validate_vector(vector,dimension):
    if len(vector)!=dimension or not all(math.isfinite(x) for x in vector) or not any(vector):
        raise ValueError("invalid embedding shape, value or zero norm")
    return list(vector)
