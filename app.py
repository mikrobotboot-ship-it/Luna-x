from __future__ import annotations
import os, platform, socket, time, shutil
from pathlib import Path
from typing import Any
from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware

BASE = Path(__file__).resolve().parent
INDEX = BASE / "frontend" / "index.html"
START = time.time()

app = FastAPI(title="MikroBot NOVA", version="1.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

def result(**data: Any):
    return JSONResponse({"ok": True, **data})

@app.get("/", include_in_schema=False)
async def home():
    return FileResponse(INDEX, media_type="text/html")

@app.get("/api/health")
async def health():
    return result(status="ready", service="MikroBot NOVA", frontend=INDEX.exists())

@app.get("/api/status")
async def status():
    mem = shutil.disk_usage("/")
    return result(
        status="online",
        hostname=socket.gethostname(),
        platform=platform.platform(),
        python=platform.python_version(),
        uptime=round(time.time()-START, 1),
        disk_free_gb=round(mem.free/1024**3, 2),
        port=int(os.getenv("PORT", "8765")),
        low_memory_mode=True,
    )

@app.post("/api/diagnostic")
async def diagnostic(request: Request):
    try:
        body = await request.json()
    except Exception:
        body = {}
    text = str(body.get("config", ""))
    checks = {
        "backend": True,
        "frontend": INDEX.exists(),
        "api_json": True,
        "input_received": bool(text.strip()),
    }
    score = round(sum(checks.values()) / len(checks) * 100)
    return result(score=score, checks=checks, summary="Diagnóstico lógico concluído.")

@app.get("/api/network")
async def network():
    try:
        local_ip = socket.gethostbyname(socket.gethostname())
    except Exception:
        local_ip = "indisponível"
    return result(online=True, local_ip=local_ip, hostname=socket.gethostname())

@app.get("/api/system")
async def system():
    return result(
        os=platform.system(),
        release=platform.release(),
        machine=platform.machine(),
        processor=platform.processor() or "unknown",
        python=platform.python_version(),
    )

@app.post("/api/analyze")
async def analyze(request: Request):
    try:
        body = await request.json()
    except Exception:
        body = {}
    text = str(body.get("config", ""))
    warnings = []
    for key, label in [
        ("pppoe", "PPPoE"),
        ("dhcp", "DHCP"),
        ("dns", "DNS"),
        ("firewall", "Firewall"),
        ("nat", "NAT"),
        ("bridge", "Bridge"),
    ]:
        if key not in text.lower():
            warnings.append(f"{label}: não identificado no texto informado.")
    return result(
        score=max(0, 100 - len(warnings)*10),
        warnings=warnings,
        safe_mode=True,
        message="A análise apenas sugere verificações; não aplica alterações automaticamente.",
    )

@app.get("/api/agent")
async def agent():
    return result(
        agent="NOVA Local",
        mode="rule-based",
        autonomous_changes=False,
        message="Agente local ativo. Alterações de rede exigem confirmação manual.",
    )

@app.api_route("/api/{path:path}", methods=["GET","POST","PUT","PATCH","DELETE"])
async def unknown(path: str):
    return JSONResponse({"ok": False, "error": f"Endpoint /api/{path} não existe."}, status_code=404)

@app.get("/{path:path}", include_in_schema=False)
async def fallback(path: str):
    return FileResponse(INDEX, media_type="text/html")
