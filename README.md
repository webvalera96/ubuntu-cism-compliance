# Ubuntu 24.04 CIS Compliance

Комплект для аудита безопасности Ubuntu 24.04 LTS по **CIS Ubuntu Linux 24.04 LTS Benchmark v2.0.0** и общим практикам безопасности для закрытого контура.

В репозитории собраны:

- чек-лист с описанием проверок, командами, критериями PASS/FAIL и рисками;
- Ansible-комплект для автоматического запуска проверок и формирования Markdown-отчётов.

## Структура каталога

```text
ubuntu-cism-compliance/
├── README.md                                  # этот файл
├── Чек-лист аудита Ubuntu 24.04 (CIS).md      # чек-лист на 333 рекомендации CIS
└── ubuntu-audit/                              # Ansible-комплект
    ├── ansible.cfg                            # inventory, пути к ролям/модулям/фильтрам
    ├── inventory.ini                          # inventory по умолчанию (localhost)
    ├── site.yml                               # playbook аудита (роли cis и general)
    ├── library/
    │   ├── cis_audit.py                       # модуль проверок CIS
    │   └── general_audit.py                   # модуль общих практик
    ├── module_utils/
    │   └── audit_common.py                    # общий движок выполнения и оценки
    ├── filter_plugins/
    │   └── audit_filters.py                   # фильтры отчёта и выборки
    ├── templates/
    │   └── report.md.j2                       # общий шаблон Markdown-отчёта
    ├── tasks/
    │   └── tag_manifest.yml                   # объявление тегов cis/general/section/check
    ├── roles/
    │   ├── cis/                               # разделы 1–7 CIS (333 проверки)
    │   └── general/                           # раздел 8, G1–G14 (14 проверок)
    ├── tests/                                 # модульные и fixture-тесты
    └── README.md                              # подробная документация комплекта
```

Всего **347 проверок**: 333 рекомендации CIS Benchmark (разделы 1–7) и 14 общих практик для закрытого контура (раздел 8, `G1–G14`).

## Требования

- **Контроллер:** `ansible-core` (команда `ansible-playbook`).
- **Целевые хосты:** Ubuntu 24.04 LTS; `bash`, `python3`, `grep` и стандартные утилиты Ubuntu.
- **Привилегии:** запуск с `become: true` (`sudo`), поскольку проверки читают `/etc/shadow`, `/etc/audit`, journald, SSH-конфигурацию и другие привилегированные источники. Нужен `sudo` без пароля или флаг `-K`.

Проверки в основном только читают систему и сохраняют результаты на контроллере в `.audit/` и `reports/`. Исключение: проверка `1.2.2.1` запускает `apt update`; для строго read-only аудита исключите её через `--skip-tags check-1.2.2.1`.

> Отчёты и JSON содержат сырой вывод привилегированных команд. Храните `.audit/` и `reports/` с ограниченным доступом.

## Быстрый старт

Все команды выполняются из каталога `ubuntu-audit`:

```bash
cd ubuntu-audit

# Проверить синтаксис playbook
ansible-playbook site.yml --syntax-check

# Посмотреть доступные теги
ansible-playbook site.yml --list-tags

# Один раздел CIS (раздел 4 — Host Based Firewall, 5 проверок)
ansible-playbook site.yml --tags section-4 -K

# Только общие практики G1–G14 (раздел 8)
ansible-playbook site.yml --tags general -K

# Одна конкретная проверка
ansible-playbook site.yml --tags check-1.1.1.1 -K

# Все проверки (333 CIS + 14 общих практик)
ansible-playbook site.yml -K
```

По умолчанию используется `inventory.ini` с локальным хостом `localhost`. Для удалённого хоста создайте inventory (например, `hosts.ini`) и передайте его через `-i`:

```ini
[audit]
audit-host ansible_host=192.0.2.10 ansible_user=ubuntu
```

```bash
ansible-playbook -i hosts.ini site.yml -K
```

## Отчёты

Результаты формируются **на контроллере** в `ubuntu-audit/`:

```text
.audit/<host>/<table>/<id>.json   # результат каждой проверки
reports/<host>/                   # Markdown-отчёты по разделам
├── 1-initial-setup.md
├── 2-services.md
├── 3-network.md
├── 4-firewall.md
├── 5-access-control.md
├── 6-logging-auditing.md
├── 7-system-maintenance.md
└── 8-general-practices.md
```

`<host>` — имя хоста из inventory; в шапке отчёта указываются фактические `hostname` и платформа целевой системы. Каждый отчёт содержит дату, счётчики `PASS/FAIL/REVIEW`, сводную таблицу результатов и подробные блоки по каждому требованию: статус, команду, правило оценки и сырой вывод `stdout + stderr`.

### Статусы

| Статус | Значение |
| --- | --- |
| `PASS` | Условие выполнено. |
| `FAIL` | Условие не выполнено или сработал запрещающий шаблон. |
| `REVIEW` | Нужна ручная оценка: организационная политика, ручное правило, таймаут или неоднозначный вывод. |

Ручные проверки в CIS-разделах: `1.1.1.11`, `2.1.4`, `5.1.5`, `6.1.1.1.5`, `6.1.2.7`, `7.1.13`. В разделе общих практик: `G3`, `G14`.

## Параметры запуска

Выбор проверок доступен через теги (`cis`, `general`, `section-N`, `check-<ID>`) и переменные `audit_sections` / `audit_check_ids`:

```bash
# Таймаут одной проверки (сек, по умолчанию 60)
ansible-playbook site.yml --tags section-2 -e audit_timeout=120 -K

# Выбор раздела по переменной
ansible-playbook site.yml -e 'audit_sections=[4]' -K

# Выбор одной или нескольких проверок по переменной
ansible-playbook site.yml -e 'audit_check_ids=[1.1.1.1]' -K

# Пропустить проверку, запускающую apt update
ansible-playbook site.yml --skip-tags check-1.2.2.1 -K

# Очистить результаты и отчёты аудируемых хостов перед запуском
ansible-playbook site.yml -e audit_clean=true -K
```

Тег `general` выбирает раздел 8; для выбора по номеру используйте `-e 'audit_sections=[8]'`. Переменные фильтры пересекаются с выборкой по тегам, а `--skip-tags` исключает проверки, разделы или роли.

## Общие практики для закрытого контура (G1–G14)

Роль `general` дополняет CIS требованиями организации:

- `G1` — доверенные зеркала APT (проверьте домены и запрещающие шаблоны);
- `G3` — Ubuntu Pro/ESM/Livepatch или компенсирующий регламент (ручная оценка);
- `G4` — поддерживаемый релиз Ubuntu и план обновлений;
- `G7` — внутренние LDAP/Kerberos/SSSD/AD;
- `G8` — MFA для административного SSH;
- `G11` — VPN и запрет публикации SSH на `Anywhere`;
- `G14` — резервное копирование и проверка восстановления (ручная оценка).

Каталог и шаблоны оценки находятся в `ubuntu-audit/roles/general/vars/sections/8-general-practices.yml`; их можно адаптировать под инфраструктуру организации перед запуском.

## Диагностика

- **`ansible-playbook: command not found`** — установите `ansible-core` на контроллер.
- **`Missing sudo password`** — передайте `-K` или настройте `sudo` без пароля.
- **`python3` не найден на целевом хосте** — установите `python3` или задайте `ansible_python_interpreter`.
- **Проверка зависла** — увеличьте `audit_timeout`; по таймауту проверка получит `REVIEW` и попадёт в отчёт.
- **Тег не выбирает проверки** — сверьтесь с `ansible-playbook site.yml --list-tags`; неизвестные теги дают пустую выборку. Для раздела 8 используйте `--tags general` или `-e 'audit_sections=[8]'`.
- **Отчёт не обновился** — запускайте playbook из каталога `ubuntu-audit`; результаты пишутся на контроллере в `.audit/` и `reports/`.

## Источник

- `Чек-лист аудита Ubuntu 24.04 (CIS).md` — CIS Ubuntu Linux 24.04 LTS Benchmark v2.0.0 (05-28-2026).

Подробности по Ansible-комплекту — в [`ubuntu-audit/README.md`](ubuntu-audit/README.md).
