# Відтворення

Працювати у новій папці з копією evidence, Linux Docker і Python 3 з venv. Запис замінює файли в робочій копії. Завантаження потрібні на етапі підготовки. Ціль виконується лише в ізольованих контейнерах.

```bash
git clone --no-checkout https://github.com/adeyosemanputra/pygoat.git PyGoat-full
git -C PyGoat-full checkout --detach 2aa4cc14f251e4a780e94e200aed6b36a5b15c21
python3 -m venv .venv14
.venv14/bin/python -m pip install playwright==1.66.1
.venv14/bin/python -m playwright install chromium
docker build -t rgr14-full-local evidence/environment
bash evidence/environment/collect.sh
bash evidence/environment/run.sh after additional
```

Без запису виконати bash evidence/environment/run.sh before та bash evidence/environment/run.sh after. У before очікуються рівно чотири FAIL 01, 02, 03, 05 і код 1. У after очікується 10 успішних та код 0. capture.py показує в браузері потік виводу процесу із затримкою підсумків для читання.

Dockerfile встановлює runtime.txt без коду цілі. Фактичні пакети у freeze.txt, образ в image.txt. Для точнішого повторення можна використати freeze.txt як runtime.txt у новій копії. Базовий образ задано тегом, склад при новій збірці може змінитися. Контейнер працює як UID 65534 з read-only, без capabilities, підвищення привілеїв, сокета Docker і публікації портів. Тимчасовий запис обмежений tmpfs та SQLite в пам’яті.
