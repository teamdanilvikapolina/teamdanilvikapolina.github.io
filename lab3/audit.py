"""ЛР3, задание 2: аудит цитируемости страниц.

Запуск: python audit.py pages.json
pages.json: {"наша": "https://...", "соперник-1": "https://...", "соперник-2": "https://..."}
Результат: audit.csv
"""

import json
import re
import sys
from pathlib import Path

import pandas as pd
import trafilatura


def audit_one(name, url):
    html = trafilatura.fetch_url(url)
    if not html:
        return {"страница": name, "url": url, "ошибка": "fetch_url вернул None"}
    text = trafilatura.extract(html, include_comments=False) or ""
    words = re.findall(r"(?u)\b\w+\b", text)
    n = len(words)
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", text)
                 if len(s.strip()) > 15]
    return {
        "страница": name,
        "url": url,
        "слов": n,
        "предложений": len(sentences),
        "средняя длина предложения": round(n / max(len(sentences), 1), 1),
        "чисел на 100 слов": round(
            100 * len(re.findall(r"\b\d+(?:[.,]\d+)?\b", text)) / max(n, 1), 1),
        "цитат в кавычках": len(re.findall(r"«[^»]{10,}»", text)),
        "абсолютных ссылок": len(re.findall(r'<a\s[^>]*href="https?://',
                                            html or "")),
        "вопросов": text.count("?"),
        "тире в первом предложении": "—" in (sentences[0] if sentences else ""),
    }


def main():
    base = Path(__file__).resolve().parent
    cfg = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    rows = [audit_one(name, url) for name, url in cfg.items()]
    audit = pd.DataFrame(rows)
    audit.to_csv(base / "audit.csv", index=False, encoding="utf-8-sig")
    print(audit.to_string())


if __name__ == "__main__":
    main()
