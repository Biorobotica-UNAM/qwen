"""Genera un revisor HTML autocontenido a partir del borrador, sin modificarlo."""
import hashlib
import json
from pathlib import Path


def main():
    root = Path(__file__).resolve().parents[2]
    source = root/'data/final_draft_v01/referencias_borrador.jsonl'
    payload = dict(version='draft-0.1',sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
                   rows=[json.loads(line) for line in source.read_text().splitlines() if line.strip()])
    migrations = root/'data/final_draft_v01/review_migrations.json'
    payload['migrations'] = [m for m in json.loads(migrations.read_text())
                             if m['to_sha256']==payload['sha256']] if migrations.exists() else []
    embedded = json.dumps(payload,ensure_ascii=False).replace('<','\\u003c').replace('\u2028','\\u2028').replace('\u2029','\\u2029')
    template = (Path(__file__).parent/'revisor_final.template.html').read_text()
    target = Path(__file__).parent/'Revisor_comandos_final_v01.html'
    target.write_text(template.replace('__DATASET__',embedded))
    print(target)


if __name__=='__main__': main()
