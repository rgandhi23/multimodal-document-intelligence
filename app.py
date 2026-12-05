from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.responses import HTMLResponse

from engine import MAX_BYTES, extract, render_pages

app = FastAPI(title="Multimodal Document Intelligence")


@app.get("/", response_class=HTMLResponse)
def home():
    return """<!doctype html><html><head><meta name='viewport' content='width=device-width,initial-scale=1'>
<title>Document Intelligence</title><style>body{font:16px system-ui;max-width:950px;margin:3rem auto;padding:0 1rem;background:#f5f7fb;color:#182338}main{background:white;padding:2rem;border-radius:16px}button{padding:.7rem 1rem}pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#eef2f7;padding:1rem}img{max-width:100%;margin:1rem 0;border:1px solid #ccc}</style></head><body><main><h1>Document Intelligence</h1><p>Upload an invoice PDF or image. Inspect every result against its source page. Human review is required for uncertain results.</p><form id='f'><input name='file' type='file' accept='.pdf,.png,.jpg,.jpeg' required><button>Extract fields</button></form><p id='status'></p><pre id='out'></pre><div id='pages'></div></main><script>
document.querySelector('#f').onsubmit=async e=>{e.preventDefault();let status=document.querySelector('#status');status.textContent='Processing…';document.querySelector('#pages').replaceChildren();try{let r=await fetch('/extract',{method:'POST',body:new FormData(e.target)});let j=await r.json();if(!r.ok)throw Error(j.detail);document.querySelector('#out').textContent=JSON.stringify({fields:j.fields,review_required:j.review_required,review_reasons:j.review_reasons},null,2);j.source_images.forEach((url,i)=>{let h=document.createElement('h2');h.textContent='Source page '+(i+1);let img=document.createElement('img');img.src=url;img.alt='Uploaded document page '+(i+1);document.querySelector('#pages').append(h,img)});status.textContent='Complete'}catch(x){status.textContent=x.message}}</script></body></html>"""


@app.post("/extract")
async def extract_file(file: UploadFile = File(...)):
    try:
        data = await file.read(MAX_BYTES + 1)
        pages = render_pages(data, file.filename or "")
        return {**extract(pages), "source_images": pages}
    except ValueError as exc:
        raise HTTPException(400, str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(503, str(exc)) from exc
