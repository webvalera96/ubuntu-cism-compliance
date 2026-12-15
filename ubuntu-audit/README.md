# Ubuntu 24.04 — Makefile-комплект аудита безопасности

Комплект предназначен для автоматического выполнения проверок из чек-листа
**«Чек-лист аудита Ubuntu 24.04 (CIS)»** и формирования Markdown-отчётов.

В комплект входят:

| Файл | Назначение |
| --- | --- |
| `audit.py` | Движок проверок: запускает команды, оценивает `PASS / FAIL / REVIEW`, сохраняет результаты и собирает отчёт. |
| `audit.mk` | Общие цели Make: `report`, `list`, `clean`, таймаут и каталог результатов. |
| `Makefile` | Необязательная оболочка: запуск отчётов сразу по всем таблицам. |
| `Makefile.1-initial-setup` | Раздел 1 CIS — Initial Setup (82 проверки). |
| `Makefile.2-services` | Раздел 2 CIS — Services (45 проверок). |
| `Makefile.3-network` | Раздел 3 CIS — Network (35 проверок). |
| `Makefile.4-firewall` | Раздел 4 CIS — Host Based Firewall (5 проверок). |
| `Makefile.5-access-control` | Раздел 5 CIS — Access Control (74 проверки). |
| `Makefile.6-logging-auditing` | Раздел 6 CIS — Logging and Auditing (69 проверок). |
| `Makefile.7-system-maintenance` | Раздел 7 CIS — System Maintenance (23 проверки). |
| `Makefile.8-general-practices` | Общие практики безопасности Ubuntu вне CIS для закрытого контура (`G1–G14`, 14 проверок). |

Итого: **347 проверок** — 333 рекомендации CIS Benchmark + 14 общих практик.

## Требования

- Ubuntu 24.04 LTS.
- `make`, `bash`, `python3`, `grep`, стандартные утилиты Ubuntu.
- Запуск от `root` (`sudo`), так как проверки читают `/etc/shadow`, `/etc/audit`,
  journald, SSH-конфигурацию и другие привилегированные источники.

> Проверки **ничего не изменяют** в системе: Makefile только запускают аудит-команды
> и записывают результаты в `.audit/` и `reports/`.

## Распаковка и первый запуск

```bash
unzip ubuntu-audit-makefiles.zip
cd ubuntu-audit

# Посмотреть список проверок одной таблицы
make -f Makefile.1-initial-setup list

# Запустить одну конкретную проверку
sudo make -f Makefile.1-initial-setup check-1.1.1.1

# Запустить весь раздел 1 и получить отчёт
sudo make -f Makefile.1-initial-setup report
# результат: reports/1-initial-setup.md

# Запустить все таблицы подряд (через общий Makefile)
sudo make report

# Или вручную по всем Makefile
for mf in Makefile.*; do
  sudo make -f "$mf" report || echo "ERROR: $mf"
done
```

После завершения отчёты лежат в каталоге `reports/`:

```text
reports/
├── 1-initial-setup.md
├── 2-services.md
├── 3-network.md
├── 4-firewall.md
├── 5-access-control.md
├── 6-logging-auditing.md
├── 7-system-maintenance.md
└── 8-general-practices.md
```

## Пример вывода в консоли

```text
$ sudo make -f Makefile.1-initial-setup report
[PASS] 1.1.1.1 Модуль ядра cramfs отключён
[FAIL] 1.1.1.2 Модуль ядра freevxfs отключён
[PASS] 1.1.1.3 Модуль ядра hfs отключён
...
Отчёт: /opt/ubuntu-audit/reports/1-initial-setup.md
```

## Пример отчёта

Каждый отчёт — обычный Markdown-файл, который можно открыть в Obsidian или любом
редакторе. Он содержит:

1. шапку с датой, хостом и количеством проверок;
2. сводную таблицу всех проверок;
3. подробный блок по каждой проверке: статус, команда, правило оценки и сырой вывод.

Фрагмент сводной таблицы:

```markdown
| ID | Проверка | Статус | Код | Правило / причина |
| --- | --- | --- | --- | --- |
| 1.1.1.1 | Модуль ядра cramfs отключён | PASS | 0 | все условия выполнены |
| 1.1.1.2 | Модуль ядра freevxfs отключён | FAIL | 1 | не найден обязательный шаблон: blacklist freevxfs |
| 1.1.1.11 | Неиспользуемые модули файловых систем отключены | REVIEW | 0 | требуется ручная проверка по описанию/политике организации |
```

## Статусы

| Статус | Значение |
| --- | --- |
| `PASS` | Команда выполнена, условия PASS выполнены. |
| `FAIL` | Условие не выполнено или сработал запрещающий шаблон. |
| `REVIEW` | Команда выполнена, но нужна ручная оценка: организационная политика, ручное правило, таймаут или неоднозначный вывод. Сырой вывод при этом всегда сохранён в отчёте. |

Ручные проверки в CIS-таблицах: `1.1.1.11`, `2.1.4`, `5.1.5`, `6.1.1.1.5`,
`6.1.2.7`, `7.1.13`. В таблице общих практик ручные: `G3` и `G14`.

## Полезные параметры Make

```bash
# Увеличить таймаут одной проверки до 120 секунд
sudo make -f Makefile.2-services report TIMEOUT=120

# Изменить каталог промежуточных результатов
sudo make -f Makefile.2-services report AUDIT_DIR=/var/tmp/ubuntu-audit-results

# Переопределить путь отчёта
sudo make -f Makefile.2-services report REPORT=reports/custom-report.md

# Запустить только одну проверку
sudo make -f Makefile.6-logging-auditing check-6.1.2.1

# Посмотреть все цели таблицы
make -f Makefile.8-general-practices list

# Очистить результаты и отчёт таблицы
sudo make -f Makefile.8-general-practices clean
```

## Особенности таблицы общих практик (`G1–G14`)

`Makefile.8-general-practices` дополняет CIS требованиями для закрытого контура.
Несколько проверок зависят от принятых в организации доменов и регламентов:

- `G1` — доверенные зеркала APT: проверьте запрещающие шаблоны (`!archive\.ubuntu\.com`
  и др.) и при необходимости добавьте домены своей организации;
- `G4` — поддерживаемый релиз Ubuntu и план обновлений;
- `G7` — внутренние LDAP/Kerberos/SSSD/AD;
- `G8` — MFA для административного SSH;
- `G11` — VPN и запрет публикации SSH на `Anywhere`;
- `G3`, `G14` — ручная оценка регламента Ubuntu Pro/ESM и резервного копирования.

Шаблоны оценки находятся в переменных `PAT_*` в начале целей соответствующих
Makefile. Их можно поправить под инфраструктуру организации перед запуском.

## Как устроен запуск

Для каждого требования создана отдельная цель `check-<ID>`:

```makefile
check-1.1.1.1:
	@ID=1.1.1.1 TITLE='...' MODE=match CMD_VAR=CMD_1_1_1_1 PAT_VAR=PAT_1_1_1_1 \
		$(PYTHON) "$(KIT_DIR)audit.py" run
```

Команда проверки хранится в `define CMD_<ID>`, шаблоны оценки — в `define PAT_<ID>`.
Цель `report` зависит от всех `check-*`, запускает их, а затем вызывает
`audit.py report` и собирает общий Markdown-файл.

## Диагностика

- **`make: command not found`** — установите: `sudo apt install make`.
- **`python3: command not found`** — установите: `sudo apt install python3`.
- **Проверка зависла** — уменьшите/увеличьте `TIMEOUT`, например `TIMEOUT=30`;
  по таймауту проверка получит статус `REVIEW` и попадёт в отчёт.
- **Нужно перезапустить только одну проверку** — выполните
  `sudo make -f Makefile.<N>-... check-<ID>` и затем `report`.
- **Отчёт не обновился** — проверьте, что запуск идёт из каталога с `audit.py`
  или используйте `make -f /opt/ubuntu-audit/Makefile...`.
