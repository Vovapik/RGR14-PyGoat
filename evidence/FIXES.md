# Зміни в patches/lab_policy.py

Модуль підключається першим через tests/lab_settings.py у режимі after. Вихідна копія Git залишається чистою. Для відкату в тестах використати before.

## 01. Ім’я вузла
Після штатного get_host дозволено лише localhost на всіх шляхах. Інші локальні імена та нестандартний порт виключено. Приймання — test_01_host і test_06_form.

## 02. Походження запиту
Для методів зміни стану на /register і /login/ потрібне точне https://localhost. Стандартна перевірка CSRF збережена. Клієнти без Origin отримають 403. Приймання — test_02_origin, test_07_validation, test_08_csrf і test_login_policy.

## 03. Кешування
Для відповідей форм від наступного обробника patch_cache_control додає private і no-store. На /login/ no-store уже діяв. Раніше збережені копії не видаляються. Приймання — test_03_cache, test_09_login, test_login_policy.

## 04. Політика переходів
Змін коду немає. test_04_referrer та test_09_login контролюють штатне same-origin.

## 05. Адресат форми
Обидва шляхи отримують form-action 'self'. Наявна CSP зберігається окремою політикою у тому ж заголовку. Текст перевіряють test_05_forms, test_existing_csp і test_login_policy. test_unrelated_response контролює межі дії. Виконання браузером потребує окремої перевірки.
