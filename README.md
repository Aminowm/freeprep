# FreePrep

Бесплатная подготовка к поступлению за границу: SAT, все AP, IELTS, TOEFL, TOPIK, CSCA, ЕНТ и другие экзамены. Интерфейс на 10 языках, без рекламы и платных функций.

Сайт: https://freeprep-omega.vercel.app

- 76 курсов с темами и подтемами, видео почти на каждую тему.
- 8 курсов с собственными конспектами, заданиями и пробниками: SAT Math, SAT Reading and Writing, IELTS, TOPIK I, CSCA Math, ЕНТ математика, ЕНТ математическая грамотность, AP Calculus AB. Всего 1537 заданий с объяснениями.
- Библиотека из 475 материалов и ссылки на официальные тесты.
- Результаты, советник с разбором ошибок и тест на профессию.

## Запуск на компьютере

Нужен Node.js 20.9 или новее.

```bash
npm install
```

```bash
npm run dev
```

Сайт откроется на http://localhost:3000. Без настроек работает всё, кроме входа и живого чата: прогресс хранится в браузере, а советник показывает встроенный разбор.

## Публикация

### 1. Vercel

Сайт опубликован: https://freeprep-omega.vercel.app. Проект в Vercel называется `freeprep`.

Первая версия собрана без связи с GitHub, поэтому новые правки сами на сайт не попадают. Чтобы попадали, свяжите проект с репозиторием один раз:

1. В настройках аккаунта Vercel добавьте вход через GitHub (раздел Authentication, Login Connections).
2. Откройте проект `freeprep`, Settings, Git и подключите этот репозиторий.

После этого каждый push в основную ветку обновляет сайт.

### 2. Аккаунты: Supabase и вход через Google

1. Создайте проект на [supabase.com](https://supabase.com).
2. Откройте SQL Editor, вставьте содержимое `supabase/schema.sql` и нажмите Run.
3. В [Google Cloud Console](https://console.cloud.google.com/apis/credentials) создайте OAuth client ID типа Web application. В поле Authorized redirect URIs укажите `https://ВАШ-ПРОЕКТ.supabase.co/auth/v1/callback`.
4. В Supabase откройте Authentication, Sign In / Providers, Google. Включите его и вставьте Client ID и Client Secret.
5. Там же в URL Configuration укажите адрес сайта в Site URL и добавьте `https://ВАШ-САЙТ/**` в Redirect URLs.
6. В Vercel откройте Settings, Environment Variables и добавьте `NEXT_PUBLIC_SUPABASE_URL` и `NEXT_PUBLIC_SUPABASE_ANON_KEY` (подойдёт publishable или anon key). Запустите Redeploy.

Ключ `service_role` (secret) сайту не нужен. Не добавляйте его.

### 3. Чат советника

1. Создайте ключ на [platform.claude.com](https://platform.claude.com) и сразу поставьте месячный лимит расходов.
2. Добавьте его в Vercel как `ANTHROPIC_API_KEY` и запустите Redeploy.
3. Модель можно сменить переменной `ADVISOR_MODEL`. По умолчанию стоит `claude-opus-5-6`, дешевле всего `claude-haiku-5-5`.

Чат платный для владельца сайта. Один посетитель может отправить 15 сообщений за 10 минут, но счётчик живёт в памяти сервера, поэтому лимит расходов в консоли обязателен.

Gemini сюда не подключён намеренно: условия Gemini API запрещают сервисы, которыми могут пользоваться люди младше 18 лет.

## Как менять содержание

Тексты лежат в `content/`, а сайт читает готовые файлы. После правок запустите сборку (нужен Python 3):

```bash
npm run content
```

```bash
npm run check
```

| Что | Где |
| --- | --- |
| Экзамены, разделы, темы | `content/catalog.txt` |
| Задания | `content/*.py`, по файлу на курс |
| Конспекты | `content/notes/` |
| Видео | `content/videos.txt`, названия и каналы в `content/youtube.json` |
| Библиотека | `content/library.txt` |
| Тест на профессию | `content/career.py`, `content/career/` |
| Тексты сайта | `src/i18n/en.json`, `src/i18n/ru.json`, остальные языки в `content/i18n/` |

Сборка останавливается, если у задания нет верного ответа, в переводе не хватает строки или видео нет в списке проверенных.

## Правила содержания

- Все задания написаны для FreePrep. Задания College Board, NIIED, CSCA и других организаций копировать нельзя, на них ведут ссылки.
- Видео показывает встроенный плеер YouTube. Сами файлы на сайте не хранятся.
- FreePrep не связан с организаторами экзаменов. Названия экзаменов принадлежат их владельцам.
