# Ubuntu 24.04 CIS Compliance

Комплект для аудита безопасности Ubuntu 24.04 LTS по **CIS Ubuntu Linux 24.04 LTS Benchmark v2.0.0** и общим практикам безопасности для закрытого контура.

В репозитории собраны:

- чек-лист с описанием проверок, командами, критериями PASS/FAIL и рисками;
- Makefile-комплект для автоматического запуска проверок и формирования Markdown-отчётов;
- исходный архив комплекта и распакованная рабочая версия.

## Структура каталога

```text
ubuntu-cism-compliance/
├── README.md                                  # этот файл
├── Чек-лист аудита Ubuntu 24.04 (CIS).md      # чек-лист на 333 рекомендации CIS
├── Makefile-проверки Ubuntu 24.04 (CIS).md    # описание и исходники Makefile-комплекта
├── ubuntu-audit-makefiles.zip                 # архив комплекта
└── ubuntu-audit/                              # распакованный Makefile-комплект
    ├── audit.py                               # движок проверок и генератор отчётов
    ├── audit.mk                               # общие цели Make: report, list, clean
    ├── Makefile                               # запуск отчётов по всем таблицам
    ├── Makefile.1-initial-setup               # Раздел 1 CIS — Initial Setup (82)
    ├── Makefile.2-services                    # Раздел 2 CIS — Services (45)
    ├── Makefile.3-network                     # Раздел 3 CIS — Network (35)
    ├── Makefile.4-firewall                    # Раздел 4 CIS — Host Based Firewall (5)
    ├── Makefile.5-access-control              # Раздел 5 CIS — Access Control (74)
    ├── Makefile.6-logging-auditing            # Раздел 6 CIS — Logging and Auditing (69)
    ├── Makefile.7-system-maintenance          # Раздел 7 CIS — System Maintenance (23)
    ├── Makefile.8-general-practices           # Общие практики G1–G14 (14)
    └── README.md                              # подробная документация комплекта
```

Всего **347 проверок**: 333 рекомендации CIS Benchmark и 14 общих практик для закрытого контура.

## Требования

- Ubuntu 24.04 LTS;
- `make`, `bash`, `python3`, `grep` и стандартные утилиты Ubuntu;
- запуск от `root` (`sudo`), поскольку проверки читают `/etc/shadow`, `/etc/audit`, journald, SSH-конфигурацию и другие привилегированные источники.

Проверки **ничего не изменяют** в системе: только запускают аудит-команды и сохраняют результаты в `.audit/` и `reports/`.

## Быстрый старт

```bash
cd ubuntu-audit

# Список проверок раздела 1
make -f Makefile.1-initial-setup list

# Одна конкретная проверка
sudo make -f Makefile.1-initial-setup check-1.1.1.1

# Весь раздел 1 с формированием отчёта
sudo make -f Makefile.1-initial-setup report
# отчёт: reports/1-initial-setup.md

# Все таблицы подряд через общий Makefile
sudo make report
```

Либо все Makefile вручную:

```bash
for mf in Makefile.*; do
  sudo make -f "$mf" report || echo "ERROR: $mf"
done
```

## Отчёты

После запуска отчёты формируются в `ubuntu-audit/reports/`:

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

Каждый отчёт содержит дату и хост, сводную таблицу результатов и подробные блоки по каждому требованию: статус, команду, правило оценки и сырой вывод `stdout + stderr`.

### Статусы

| Статус | Значение |
| --- | --- |
| `PASS` | Условие выполнено. |
| `FAIL` | Условие не выполнено или сработал запрещающий шаблон. |
| `REVIEW` | Нужна ручная оценка: организационная политика, ручное правило, таймаут или неоднозначный вывод. |

Ручные проверки в CIS-таблицах: `1.1.1.11`, `2.1.4`, `5.1.5`, `6.1.1.1.5`, `6.1.2.7`, `7.1.13`. В таблице общих практик: `G3`, `G14`.

## Параметры запуска

```bash
# Таймаут одной проверки (сек, по умолчанию 60)
sudo make -f Makefile.2-services report TIMEOUT=120

# Каталог промежуточных результатов
sudo make -f Makefile.2-services report AUDIT_DIR=/var/tmp/ubuntu-audit-results

# Путь отчёта
sudo make -f Makefile.2-services report REPORT=reports/custom-report.md

# Очистка результатов и отчёта таблицы
sudo make -f Makefile.8-general-practices clean
```

## Общие практики для закрытого контура (G1–G14)

`Makefile.8-general-practices` дополняет CIS требованиями организации:

- `G1` — доверенные зеркала APT (проверьте домены и запрещающие шаблоны в `PAT_*`);
- `G3` — Ubuntu Pro/ESM/Livepatch или компенсирующий регламент (ручная оценка);
- `G4` — поддерживаемый релиз Ubuntu и план обновлений;
- `G7` — внутренние LDAP/Kerberos/SSSD/AD;
- `G8` — MFA для административного SSH;
- `G11` — VPN и запрет публикации SSH на `Anywhere`;
- `G14` — резервное копирование и проверка восстановления (ручная оценка).

Шаблоны оценки находятся в переменных `PAT_*` в начале `Makefile.8-general-practices`, их можно адаптировать под инфраструктуру организации перед запуском.

## Диагностика

- **`make: command not found`** — `sudo apt install make`.
- **`python3: command not found`** — `sudo apt install python3`.
- **Проверка зависла** — измените `TIMEOUT`, например `TIMEOUT=30`; по таймауту проверка получит `REVIEW`.
- **Отчёт не обновился** — запускайте из каталога `ubuntu-audit` или указывайте путь: `make -f /opt/ubuntu-audit/Makefile...`.

## Источник

- `Чек-лист аудита Ubuntu 24.04 (CIS).md` — CIS Ubuntu Linux 24.04 LTS Benchmark v2.0.0 (05-28-2026).
- `Makefile-проверки Ubuntu 24.04 (CIS).md` и `ubuntu-audit-makefiles.zip` — перенесены из Obsidian (папка «Пентест»).

Подробности по комплекту — в [`ubuntu-audit/README.md`](ubuntu-audit/README.md).
