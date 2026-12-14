# VPc06

Пример подключения Python к PostgreSQL. Скрипт читает таблицу `public.users` из базы `test` и выводит пользователей в консоль.

Выполняйте команды из каталога проекта.

## Подготовка PostgreSQL

Запустите PostgreSQL на `localhost:5432`. Используйте пароль роли `postgres` для подключения. Если база `test` уже существует, пропустите первую команду.

```bash
createdb -h localhost -p 5432 -U postgres test
psql -h localhost -p 5432 -U postgres -d test -v ON_ERROR_STOP=1 -f init.sql
```

`init.sql` создаёт таблицу и добавляет три строки. Повторный запуск не дублирует эти записи.

## Запуск Python

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

Укажите пароль роли `postgres` в `DB_PASSWORD` в файле `.env`, затем запустите скрипт.

```bash
python main.py
```

Ожидаемый вывод для новой базы.

```text
(1, 'Анна', 24)
(2, 'Борис', 31)
(3, 'Вера', 28)
```
