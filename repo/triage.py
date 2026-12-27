import csv,json,collections
src=json.load(open('evidence/before/sca.json'))['dependencies']
out=csv.writer(open('triage.csv','w',encoding='utf-8-sig',newline=''),delimiter=';')
out.writerow(['Пакет','Версія','ID','CVE','Кількість','Тріаж версії','Обґрунтування','Статус у новому маніфесті'])
for p in src:
    rows=collections.defaultdict(list)
    for v in p['vulns']: rows[v['id']].append(v)
    for k,vs in sorted(rows.items()):
        ids=sorted({a for v in vs for a in v['aliases']+[v['id']] if a.startswith('CVE-')})
        out.writerow([p['name'],p['version'],k,', '.join(ids),len(vs),'TP для збігу версії','Зафіксована та встановлена версія у відповіді pip-audit. Досяжність у PyGoat не перевірена. Повтори об’єднано.','Відсутній у повторному звіті' if not any(k==v['id'] for a in json.load(open('evidence/after/sca.json'))['dependencies'] for v in a['vulns']) else 'Перевірити'])
