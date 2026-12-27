from pathlib import Path
from playwright.sync_api import sync_playwright
import re,subprocess,datetime
e=Path(__file__).resolve().parents[1]
with sync_playwright() as pw:
 b=pw.chromium.launch()
 size={'width':1440,'height':900}
 c=b.new_context(offline=True,viewport=size,record_video_dir=str(e/'videos'),record_video_size=size)
 p=c.new_page()
 v=p.video
 p.set_content("""<meta charset=utf-8><style>body{background:#102138;color:#eff5ff;margin:60px;font:23px sans-serif}small{color:#70e6c9}h1{font-size:36px}pre{font:22px/1.6 monospace}.pass{color:#70e6c9}.fail{color:#ffbb8e}</style><small>РГР 14　 /　 OWASP PyGoat　 /　 Django Client　 /　 Docker · network none</small><h1></h1><pre></pre><h2></h2>""")
 for stage,title in [('before','До змін'),('after','Після змін')]:
    p.locator('h1').evaluate('(e,t)=>e.textContent=t',title+' · Регресійні тести форм')
    p.locator('pre').evaluate("e=>e.textContent=''")
    p.locator('h2').evaluate("e=>e.textContent='Запуск контейнера…'")
    proc=subprocess.Popen(['bash',str(e/'environment/run.sh'),stage],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    lines=[]
    with (e/stage/'tests.log').open('w') as f:
        print(datetime.datetime.now(datetime.timezone.utc).isoformat(),file=f)
        for line in proc.stdout:
            f.write(line)
            if re.match(r'^(network=|SQLite |/register|/login/|test_\d+|Ran |OK$|FAILED)',line):
                lines.append(line.strip())
                p.locator('pre').evaluate("""(e,t)=>{let d=document.createElement('div');d.textContent=t;d.className=t.endsWith('ok')?'pass':t.includes('FAIL')?'fail':'';e.append(d)}""",line.strip())
        rc=proc.wait()
        print('exit=',rc,file=f)
    n=sum(x.endswith('... ok') for x in lines)
    assert n==(6 if stage=='before' else 10) and rc==int(stage=='before')
    p.locator('h2').evaluate('(e,t)=>e.textContent=t',f'Пройдено {n} з 10   ·   Код завершення {rc}')
    p.screenshot(path=str(e/'screenshots'/(stage+'.png')))
    p.wait_for_timeout(4200)
 c.close()
 v.path().rename(e/'videos/regression.webm')
 b.close()
