# Отчёт проверки: 4 Host Based Firewall

- **Таблица:** 4 — 4 Host Based Firewall
- **Сформирован:** 2026-12-15 12:57:04 MSK
- **Хост:** `k3sw3` (Linux-5.15.0-202-generic-x86_64-with-glibc2.35)
- **Проверок:** 5
- **PASS:** 1 · **FAIL:** 4 · **REVIEW:** 0

> [!info] Обозначения
> **PASS** — проверка выполнена и условия выполнены. **FAIL** — условие не выполнено или найден запрещающий шаблон. **REVIEW** — команда выполнена, но нужна ручная оценка (организационная политика, `manual`-правило, таймаут или неоднозначный вывод). В любом случае в отчёте сохранён сырой вывод команды.

## Сводка

| ID | Проверка | Статус | Код | Правило / причина |
| --- | --- | --- | --- | --- |
| 4.1.1 | Установлен ли пакет ufw | PASS | 0 | все условия выполнены |
| 4.1.2 | Служба ufw включена и работает | FAIL | 0 | не найден обязательный шаблон: Status:[[:space:]]+active([[:space:]]\|$) |
| 4.1.3 | Политика UFW для входящего трафика | FAIL | 0 | не найден обязательный шаблон: Default:[[:space:]]+(deny\|reject)[[:space:]]+\(incoming\) |
| 4.1.4 | Политика UFW для исходящего трафика | FAIL | 0 | не найден обязательный шаблон: (^\|[[:space:]])(deny\|reject)[[:space:]]+\(outgoing\) |
| 4.1.5 | Политика UFW для транзитного трафика | FAIL | 0 | не найден обязательный шаблон: (^\|[[:space:]])(disabled\|deny)[[:space:]]+\(routed\) |

## 4.1.1 — Установлен ли пакет ufw

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `ufw is installed`

**Команда:**

```bash
dpkg-query -s ufw &>/dev/null && echo "ufw is installed"
```

**Вывод (stdout + stderr):**

```text
ufw is installed
```

## 4.1.2 — Служба ufw включена и работает

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** не найден обязательный шаблон: Status:[[:space:]]+active([[:space:]]|$)
- **Шаблоны:**
  - `(^|[[:space:]])enabled([[:space:]]|$)`
  - `(^|[[:space:]])active([[:space:]]|$)`
  - `Status:[[:space:]]+active([[:space:]]|$)`

**Команда:**

```bash
systemctl is-enabled ufw.service
systemctl is-active ufw.service
ufw status
```

**Вывод (stdout + stderr):**

```text
enabled
active
Status: inactive
```

## 4.1.3 — Политика UFW для входящего трафика

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** не найден обязательный шаблон: Default:[[:space:]]+(deny|reject)[[:space:]]+\(incoming\)
- **Шаблоны:**
  - `Default:[[:space:]]+(deny|reject)[[:space:]]+\(incoming\)`

**Команда:**

```bash
ufw status verbose | awk -F',' '$1~/Default/ {print $1}'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 4.1.4 — Политика UFW для исходящего трафика

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** не найден обязательный шаблон: (^|[[:space:]])(deny|reject)[[:space:]]+\(outgoing\)
- **Шаблоны:**
  - `(^|[[:space:]])(deny|reject)[[:space:]]+\(outgoing\)`

**Команда:**

```bash
ufw status verbose | awk -F',' '$1~/Default/ {print $2}'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 4.1.5 — Политика UFW для транзитного трафика

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** не найден обязательный шаблон: (^|[[:space:]])(disabled|deny)[[:space:]]+\(routed\)
- **Шаблоны:**
  - `(^|[[:space:]])(disabled|deny)[[:space:]]+\(routed\)`

**Команда:**

```bash
ufw status verbose | awk -F',' '$1~/Default/ {print $3}'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

