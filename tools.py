"""Hilfsfunktionen: Dateien lesen (PDF, Word, Excel, PowerPoint, Text) und Webseiten sicher abrufen."""
import asyncio
import io
import ipaddress
import re
import socket
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse

import httpx

MAX_FILE_BYTES = 6 * 1024 * 1024
TEXT_EXT = {".txt", ".md", ".csv", ".tsv", ".json", ".xml", ".html", ".htm", ".py", ".js", ".ts", ".java", ".c", ".cpp", ".cs", ".go",
            ".rs", ".php", ".rb", ".sql", ".css", ".yaml", ".yml", ".log", ".ini", ".tex", ".kt", ".swift", ".sh"}


def _clip(s: str, n: int) -> str:
    s = re.sub(r"[ \t]+\n", "\n", s)
    s = re.sub(r"\n{3,}", "\n\n", s).strip()
    return s[:n]


def extract_file(name: str, data: bytes, max_chars: int = 30000) -> str:
    ext = ("." + name.rsplit(".", 1)[-1].lower()) if "." in name else ""
    if len(data) > MAX_FILE_BYTES:
        raise ValueError("file_too_big")
    out = ""
    if ext == ".pdf":
        from pypdf import PdfReader
        r = PdfReader(io.BytesIO(data))
        out = "\n\n".join((p.extract_text() or "") for p in r.pages[:60])
    elif ext == ".docx":
        import docx
        d = docx.Document(io.BytesIO(data))
        parts = [p.text for p in d.paragraphs if p.text.strip()]
        for tb in d.tables[:10]:
            for row in tb.rows[:60]:
                parts.append(" | ".join(c.text.strip() for c in row.cells))
        out = "\n".join(parts)
    elif ext in (".xlsx", ".xlsm"):
        import openpyxl
        wb = openpyxl.load_workbook(io.BytesIO(data), read_only=True, data_only=True)
        parts = []
        for ws in wb.worksheets[:6]:
            parts.append(f"## Tabelle: {ws.title}")
            for i, row in enumerate(ws.iter_rows(values_only=True)):
                if i >= 300:
                    parts.append("…")
                    break
                parts.append("\t".join("" if v is None else str(v) for v in row[:30]))
        out = "\n".join(parts)
    elif ext == ".pptx":
        from pptx import Presentation
        prs = Presentation(io.BytesIO(data))
        parts = []
        for i, sl in enumerate(prs.slides, 1):
            parts.append(f"## Folie {i}")
            for sh in sl.shapes:
                if sh.has_text_frame and sh.text_frame.text.strip():
                    parts.append(sh.text_frame.text.strip())
        out = "\n".join(parts)
    elif ext in TEXT_EXT or not ext:
        for enc in ("utf-8", "utf-16", "latin-1"):
            try:
                out = data.decode(enc)
                break
            except Exception:
                continue
    else:
        raise ValueError("file_type")
    out = _clip(out, max_chars)
    if not out:
        raise ValueError("file_empty")
    return out


# ---------------------------------------------------------------- Webseiten
URL_RE = re.compile(r"https?://[^\s<>\"')\]]+")
_SKIP = {"script", "style", "noscript", "svg", "nav", "header", "footer", "form", "iframe", "template"}


class _Text(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts, self.title, self._skip, self._in_title = [], "", 0, False

    def handle_starttag(self, tag, attrs):
        if tag in _SKIP:
            self._skip += 1
        elif tag == "title":
            self._in_title = True
        elif tag in ("p", "br", "div", "li", "tr", "h1", "h2", "h3", "h4", "section", "article"):
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in _SKIP and self._skip:
            self._skip -= 1
        elif tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        elif not self._skip and data.strip():
            self.parts.append(data.strip() + " ")


def _public_host(host: str) -> bool:
    try:
        infos = socket.getaddrinfo(host, None)
    except Exception:
        return False
    if not infos:
        return False
    for info in infos:
        ip = ipaddress.ip_address(info[4][0])
        if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_multicast or ip.is_reserved or ip.is_unspecified:
            return False
    return True


async def fetch_url_text(url: str, max_chars: int = 12000):
    """Lädt eine öffentliche Webseite und gibt (Titel, Text) zurück. Interne Adressen sind gesperrt."""
    headers = {"User-Agent": "Mozilla/5.0 (compatible; LumoraBot/1.0)", "Accept": "text/html,text/plain,application/pdf;q=0.9,*/*;q=0.1"}
    async with httpx.AsyncClient(timeout=httpx.Timeout(8.0), follow_redirects=False, headers=headers) as http:
        for _ in range(4):
            u = urlparse(url)
            if u.scheme not in ("http", "https") or not u.hostname or u.port not in (None, 80, 443):
                raise ValueError("url_bad")
            if not await asyncio.to_thread(_public_host, u.hostname):
                raise ValueError("url_blocked")
            async with http.stream("GET", url) as r:
                if r.status_code in (301, 302, 303, 307, 308) and r.headers.get("location"):
                    url = urljoin(url, r.headers["location"])
                    continue
                if r.status_code != 200:
                    raise ValueError("url_status")
                ctype = r.headers.get("content-type", "").lower()
                buf = b""
                async for chunk in r.aiter_bytes():
                    buf += chunk
                    if len(buf) > 1_500_000:
                        break
            if "pdf" in ctype:
                return "", extract_file("seite.pdf", buf, max_chars)
            if not any(k in ctype for k in ("html", "text/plain", "xml")):
                raise ValueError("url_type")
            body = buf.decode(r.encoding or "utf-8", errors="replace")
            if "html" in ctype or "xml" in ctype:
                p = _Text()
                p.feed(body)
                return " ".join(p.title.split())[:150], _clip("".join(p.parts), max_chars)
            return "", _clip(body, max_chars)
    raise ValueError("url_redirects")
