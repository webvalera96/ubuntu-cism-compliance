# Отчёт проверки: 6 Logging and Auditing

- **Таблица:** 6 — 6 Logging and Auditing
- **Сформирован:** 2026-12-15 12:58:21 MSK
- **Хост:** `k3sw3` (Linux-5.15.0-202-generic-x86_64-with-glibc2.35)
- **Проверок:** 69
- **PASS:** 6 · **FAIL:** 61 · **REVIEW:** 2

> [!info] Обозначения
> **PASS** — проверка выполнена и условия выполнены. **FAIL** — условие не выполнено или найден запрещающий шаблон. **REVIEW** — команда выполнена, но нужна ручная оценка (организационная политика, `manual`-правило, таймаут или неоднозначный вывод). В любом случае в отчёте сохранён сырой вывод команды.

## Сводка

| ID | Проверка | Статус | Код | Правило / причина |
| --- | --- | --- | --- | --- |
| 6.1.1.1.1 | Активен ли сервис systemd-journald | PASS | 0 | все условия выполнены |
| 6.1.1.1.2 | Отключён ли приём логов journald-remote | FAIL | 1 | вывод не пустой |
| 6.1.1.1.3 | Пересылка логов journald в rsyslog | PASS | 0 | все условия выполнены |
| 6.1.1.1.4 | Права на файлы журналов journald | FAIL | 1 | не найден обязательный шаблон: f[[:space:]]+[^[:space:]]*journal[[:space:]]+0[0-7][0-4]0\b |
| 6.1.1.1.5 | Ротация файлов журналов journald | REVIEW | 2 | требуется ручная проверка по описанию/политике организации |
| 6.1.1.1.6 | Постоянное хранение журналов journald | FAIL | 1 | не найден обязательный шаблон: Storage[[:space:]]*=[[:space:]]*persistent\b |
| 6.1.1.1.7 | Сжатие журналов journald | FAIL | 1 | не найден обязательный шаблон: Compress[[:space:]]*=[[:space:]]*yes\b |
| 6.1.2.1 | Установлен ли пакет rsyslog | PASS | 0 | все условия выполнены |
| 6.1.2.2 | Сервис rsyslog включён и активен | PASS | 0 | все условия выполнены |
| 6.1.2.3 | Режим создания лог-файлов rsyslog | PASS | 0 | все условия выполнены |
| 6.1.2.4 | Настроено ли логирование rsyslog | FAIL | 0 | не найден обязательный шаблон: [a-z*]+\.[a-z*]+[^[:space:]]*[[:space:]]+/var/log/syslog\b |
| 6.1.2.5 | Отправка логов rsyslog на удалённый хост | FAIL | 1 | не найден обязательный шаблон: (@@[^[:space:]]+\|target=[^[:space:]]+) |
| 6.1.2.6 | Запрет приёма логов от клиентов rsyslog | PASS | 1 | вывод пустой |
| 6.1.2.7 | Настроена ли ротация журналов logrotate | REVIEW | 0 | требуется ручная проверка по описанию/политике организации |
| 6.1.2.8 | Установлен ли пакет rsyslog-gnutls | FAIL | 1 | не найден обязательный шаблон: rsyslog-gnutls is installed |
| 6.1.2.9 | Пересылка rsyslog использует TLS gtls | FAIL | 1 | не найден обязательный шаблон: StreamDriver[[:space:]]*=[[:space:]]*"?gtls"? |
| 6.1.2.10 | Настройка CA-сертификата rsyslog | FAIL | 2 | не найден обязательный шаблон: DefaultNetstreamDriverCAFile[[:space:]]*=[[:space:]]*"[^"]+" |
| 6.1.3.1 | Права и владельцы файлов в /var/log | FAIL | 0 | вывод не пустой |
| 6.2.1.1 | Пакеты аудита установлены | FAIL | 1 | не найден обязательный шаблон: auditd is installed |
| 6.2.1.2 | Служба auditd включена и активна | FAIL | 1 | не найден обязательный шаблон: (^\|[[:space:]])enabled([[:space:]]\|$) |
| 6.2.1.3 | Аудит процессов до запуска auditd | FAIL | 0 | вывод не пустой |
| 6.2.1.4 | Задан лимит очереди audit_backlog_limit | FAIL | 0 | вывод не пустой |
| 6.2.2.1 | Размер хранилища журналов аудита | FAIL | 2 | не найден обязательный шаблон: max_log_file[[:space:]]*=[[:space:]]*[0-9]+ |
| 6.2.2.2 | Автоудаление старых журналов аудита отключено | FAIL | 2 | не найден обязательный шаблон: max_log_file_action[[:space:]]*=[[:space:]]*keep_logs |
| 6.2.2.3 | Реакция системы на переполнение журналов | FAIL | 2 | не найден обязательный шаблон: disk_full_action[[:space:]]*=[[:space:]]*(halt\|single) |
| 6.2.2.4 | Предупреждение при нехватке места под аудит | FAIL | 2 | не найден обязательный шаблон: space_left_action[[:space:]]*=[[:space:]]*(email\|exec\|single\|halt) |
| 6.2.3.1 | Аудит изменений sudoers | FAIL | 2 | не найден обязательный шаблон: -w[[:space:]]+/etc/sudoers[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+scope |
| 6.2.3.2 | Аудит действий от другого пользователя | FAIL | 2 | не найден обязательный шаблон: arch=b64.*euid!=uid.*execve.*user_emulation |
| 6.2.3.3 | Аудит изменений файла журнала sudo | FAIL | 2 | не найден обязательный шаблон: Defaults[[:space:]]+.*logfile[[:space:]]*= |
| 6.2.3.4 | Аудит изменения даты и времени | FAIL | 2 | не найден обязательный шаблон: (adjtimex\|settimeofday).*time-change |
| 6.2.3.5 | Аудит изменения имени хоста и домена | FAIL | 2 | не найден обязательный шаблон: arch=b32.*sethostname.*setdomainname.*system-locale |
| 6.2.3.6 | Аудит изменений /etc/issue и /etc/issue.net | FAIL | 2 | не найден обязательный шаблон: -w[[:space:]]+/etc/issue[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+system-locale |
| 6.2.3.7 | Аудит изменений /etc/hosts и /etc/hostname | FAIL | 2 | не найден обязательный шаблон: -w[[:space:]]+/etc/hosts[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+system-locale |
| 6.2.3.8 | Аудит изменений /etc/network и /etc/networks | FAIL | 2 | не найден обязательный шаблон: -w[[:space:]]+/etc/network[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+system-locale |
| 6.2.3.9 | Аудит изменений конфигурации netplan | FAIL | 2 | не найден обязательный шаблон: -w[[:space:]]+/etc/netplan[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+system-locale |
| 6.2.3.10 | Аудит запуска привилегированных команд | FAIL | 0 | не найден обязательный шаблон: OK: |
| 6.2.3.11 | Аудит изменений группы /etc/group | FAIL | 2 | не найден обязательный шаблон: -w[[:space:]]+/etc/group[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+identity |
| 6.2.3.12 | Аудит изменений /etc/passwd | FAIL | 2 | не найден обязательный шаблон: -w[[:space:]]+/etc/passwd[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+identity |
| 6.2.3.13 | Аудит изменений /etc/shadow и /etc/gshadow | FAIL | 2 | не найден обязательный шаблон: -w[[:space:]]+/etc/shadow[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+identity |
| 6.2.3.14 | Аудит изменений /etc/security/opasswd | FAIL | 2 | не найден обязательный шаблон: -w[[:space:]]+/etc/security/opasswd[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+identity |
| 6.2.3.15 | Аудит изменений nsswitch.conf | FAIL | 2 | не найден обязательный шаблон: -w /etc/nsswitch\.conf[[:space:]]+-p wa[[:space:]]+-k identity[[:space:]]+/etc/audit/rules\.d/ |
| 6.2.3.16 | Аудит изменений pam.conf и pam.d | FAIL | 2 | не найден обязательный шаблон: -w /etc/pam\.conf[[:space:]]+-p wa[[:space:]]+-k identity |
| 6.2.3.17 | Аудит неудачных попыток доступа к файлам | FAIL | 1 | не найден обязательный шаблон: always,exit.*creat.*exit=-EACCES.*(key=access\|-k[[:space:]]+access) |
| 6.2.3.18 | Аудит изменения прав и атрибутов файлов | FAIL | 1 | не найден обязательный шаблон: arch=b64.*(chmod\|chown\|setxattr\|removexattr).*auid>=.*perm_mod |
| 6.2.3.19 | Аудит монтирования файловых систем | FAIL | 1 | не найден обязательный шаблон: arch=b64.*-S[[:space:]]+mount.*auid>=.*(key=mounts\|-k[[:space:]]+mounts) |
| 6.2.3.20 | Аудит запуска и завершения сессий | FAIL | 2 | не найден обязательный шаблон: -w /var/run/utmp[[:space:]]+-p wa[[:space:]]+-k session |
| 6.2.3.21 | Аудит входов и выходов из системы | FAIL | 2 | не найден обязательный шаблон: -w /var/log/lastlog[[:space:]]+-p wa[[:space:]]+-k logins |
| 6.2.3.22 | Аудит удаления файлов пользователями | FAIL | 1 | не найден обязательный шаблон: arch=b64.*unlink.*rename.*auid>=.*(key=delete\|-k[[:space:]]+delete) |
| 6.2.3.23 | Аудит изменений конфигурации AppArmor | FAIL | 2 | не найден обязательный шаблон: -w /etc/apparmor/[[:space:]]+-p wa[[:space:]]+-k MAC-policy |
| 6.2.3.24 | Аудит использования команды chcon | FAIL | 1 | не найден обязательный шаблон: path=/usr/bin/chcon.*auid>=.*auid!=unset.*perm_chng |
| 6.2.3.25 | Аудит использования команды setfacl | FAIL | 1 | не найден обязательный шаблон: path=/usr/bin/setfacl.*auid>=.*auid!=unset.*perm_chng |
| 6.2.3.26 | Аудит использования команды chacl | FAIL | 1 | не найден обязательный шаблон: path=/usr/bin/chacl.*auid>=.*auid!=unset.*perm_chng |
| 6.2.3.27 | Аудит использования команды usermod | FAIL | 1 | не найден обязательный шаблон: path=/usr/sbin/usermod.*auid>=.*auid!=unset.*(key=usermod\|-k[[:space:]]+usermod) |
| 6.2.3.28 | Аудит загрузки и выгрузки модулей ядра | FAIL | 0 | не найден обязательный шаблон: always,exit.*init_module.*finit_module.*delete_module.*create_module.*query_module.*kernel_modules |
| 6.2.3.29 | Неизменяемость конфигурации аудита | FAIL | 0 | не найден обязательный шаблон: ^-e[[:space:]]+2$ |
| 6.2.3.30 | Совпадение активных и дисковых правил аудита | FAIL | 127 | не найден обязательный шаблон: augenrules:[[:space:]]+No change |
| 6.2.4.1 | Права на каталог журналов auditd | FAIL | 0 | не найден обязательный шаблон: (^\|[[:space:]])0?[0-7][0145]0([[:space:]]\|$) |
| 6.2.4.2 | Права на файлы журналов auditd | FAIL | 0 | вывод не пустой |
| 6.2.4.3 | Владелец файлов журналов auditd | FAIL | 0 | вывод не пустой |
| 6.2.4.4 | Группа файлов журналов auditd | FAIL | 0 | не найден обязательный шаблон: (^\|[[:space:]])log_group[[:space:]]*=[[:space:]]*(adm\|root)([[:space:]]\|$) |
| 6.2.4.5 | Права на конфигурацию auditd | FAIL | 1 | не найден обязательный шаблон: (^\|[[:space:]])0[0-7][0145]0([[:space:]]\|$) |
| 6.2.4.6 | Владелец файлов конфигурации auditd | FAIL | 1 | вывод не пустой |
| 6.2.4.7 | Группа файлов конфигурации auditd | FAIL | 1 | вывод не пустой |
| 6.2.4.8 | Права на утилиты аудита | FAIL | 1 | не найден обязательный шаблон: (^\|[[:space:]])0[0-7][0145][0145]([[:space:]]\|$) |
| 6.2.4.9 | Владелец утилит аудита | FAIL | 0 | вывод не пустой |
| 6.2.4.10 | Группа утилит аудита | FAIL | 0 | вывод не пустой |
| 6.3.1 | Установка AIDE и aide-common | FAIL | 1 | не найден обязательный шаблон: (^\|[[:space:]])aide is installed([[:space:]]\|$) |
| 6.3.2 | Ежедневная проверка целостности AIDE | FAIL | 3 | не найден обязательный шаблон: dailyaidecheck\.timer[[:space:]]+enabled |
| 6.3.3 | Контроль целостности утилит аудита в AIDE | FAIL | 127 | не найден обязательный шаблон: /sbin/(auditctl\|auditd\|ausearch\|aureport\|autrace\|augenrules) includes: |

## 6.1.1.1.1 — Активен ли сервис systemd-journald

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `^active$`

**Команда:**

```bash
systemctl is-active systemd-journald.service
```

**Вывод (stdout + stderr):**

```text
active
```

## 6.1.1.1.2 — Отключён ли приём логов journald-remote

- **Статус:** FAIL
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод не пустой

**Команда:**

```bash
systemctl is-enabled systemd-journal-remote.socket systemd-journal-remote.service | grep -P -- '^enabled'
systemctl is-active systemd-journal-remote.socket systemd-journal-remote.service | grep -P -- '^active'
```

**Вывод (stdout + stderr):**

```text
Failed to get unit file state for systemd-journal-remote.socket: No such file or directory
```

## 6.1.1.1.3 — Пересылка логов journald в rsyslog

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `ForwardToSyslog=yes`
  - `rsyslog\.service[[:space:]]+loaded[[:space:]]+active[[:space:]]+running`
  - `systemd-journald\.service[[:space:]]+loaded[[:space:]]+active[[:space:]]+running`

**Команда:**

```bash
systemd-analyze cat-config systemd/journald.conf | grep -i 'ForwardToSyslog'
systemctl list-units --type service | grep -P -- '(journald|rsyslog)'
```

**Вывод (stdout + stderr):**

```text
#ForwardToSyslog=yes
  rsyslog.service                                       loaded active running System Logging Service
  systemd-journald.service                              loaded active running Journal Service
```

## 6.1.1.1.4 — Права на файлы журналов journald

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: f[[:space:]]+[^[:space:]]*journal[[:space:]]+0[0-7][0-4]0\b
- **Шаблоны:**
  - `f[[:space:]]+[^[:space:]]*journal[[:space:]]+0[0-7][0-4]0\b`
  - `!f[[:space:]]+[^[:space:]]*journal[[:space:]]+0[0-7][0-4][1-7]\b`

**Команда:**

```bash
for f in /etc/tmpfiles.d/systemd.conf /usr/lib/tmpfiles.d/systemd.conf; do [ -f "$f" ] && grep -E '^\s*f\s' "$f"; done
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 6.1.1.1.5 — Ротация файлов журналов journald

- **Статус:** REVIEW
- **Режим:** manual
- **Код возврата:** 2
- **Причина / правило:** требуется ручная проверка по описанию/политике организации

**Команда:**

```bash
systemd-analyze cat-config systemd/journald.conf | tac | grep -Psi -- '\b(SystemMaxUse|SystemKeepFree|RuntimeMaxUse|RuntimeKeepFree|MaxFileSec)='
ls -l /etc/systemd/journald.conf /etc/systemd/journald.conf.d/*.conf 2>/dev/null
```

**Вывод (stdout + stderr):**

```text
#MaxFileSec=1month
#RuntimeKeepFree=
#RuntimeMaxUse=
#SystemKeepFree=
#SystemMaxUse=
-rw-r--r-- 1 root root 1282 Nov 21  2023 /etc/systemd/journald.conf
```

## 6.1.1.1.6 — Постоянное хранение журналов journald

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: Storage[[:space:]]*=[[:space:]]*persistent\b
- **Шаблоны:**
  - `Storage[[:space:]]*=[[:space:]]*persistent\b`

**Команда:**

```bash
systemd-analyze cat-config systemd/journald.conf | grep -P '^\s*Storage\s*='
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 6.1.1.1.7 — Сжатие журналов journald

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: Compress[[:space:]]*=[[:space:]]*yes\b
- **Шаблоны:**
  - `Compress[[:space:]]*=[[:space:]]*yes\b`

**Команда:**

```bash
systemd-analyze cat-config systemd/journald.conf | grep -P '^\s*Compress\s*='
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 6.1.2.1 — Установлен ли пакет rsyslog

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `rsyslog is installed`

**Команда:**

```bash
dpkg-query -s rsyslog &>/dev/null && echo "rsyslog is installed"
```

**Вывод (stdout + stderr):**

```text
rsyslog is installed
```

## 6.1.2.2 — Сервис rsyslog включён и активен

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `(^|[[:space:]])enabled([[:space:]]|$)`
  - `(^|[[:space:]])active([[:space:]]|$)`

**Команда:**

```bash
systemctl is-enabled rsyslog
systemctl is-active rsyslog.service
```

**Вывод (stdout + stderr):**

```text
enabled
active
```

## 6.1.2.3 — Режим создания лог-файлов rsyslog

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `\$FileCreateMode[[:space:]]+0[0-7][0-4]0\b`

**Команда:**

```bash
grep -Ps '^\h*\$FileCreateMode\h+0[0,2,4,6][0,2,4]0\b' /etc/rsyslog.conf /etc/rsyslog.d/*.conf
```

**Вывод (stdout + stderr):**

```text
/etc/rsyslog.conf:$FileCreateMode 0640
```

## 6.1.2.4 — Настроено ли логирование rsyslog

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** не найден обязательный шаблон: [a-z*]+\.[a-z*]+[^[:space:]]*[[:space:]]+/var/log/syslog\b
- **Шаблоны:**
  - `[a-z*]+\.[a-z*]+[^[:space:]]*[[:space:]]+/var/log/syslog\b`
  - `[a-z*]+\.[a-z*]+[^[:space:]]*[[:space:]]+/var/log/auth\.log\b`

**Команда:**

```bash
ls -l /var/log/
grep -v '^\s*#' /etc/rsyslog.conf
```

**Вывод (stdout + stderr):**

```text
total 4328
-rw-r--r--   1 root      root                  0 Dec 12 00:00 alternatives.log
-rw-r--r--   1 root      root                178 Dec 11 06:47 alternatives.log.1
-rw-r--r--   1 root      root                235 Mar 14  2026 alternatives.log.10.gz
-rw-r--r--   1 root      root               2825 Apr 26  2025 alternatives.log.11.gz
-rw-r--r--   1 root      root                469 Oct 21 06:36 alternatives.log.2.gz
-rw-r--r--   1 root      root                265 Sep  4 06:09 alternatives.log.3.gz
-rw-r--r--   1 root      root                543 Aug 26 06:16 alternatives.log.4.gz
-rw-r--r--   1 root      root                881 Jul 23 06:11 alternatives.log.5.gz
-rw-r--r--   1 root      root                830 Jun 19 06:19 alternatives.log.6.gz
-rw-r--r--   1 root      root                546 May 26  2026 alternatives.log.7.gz
-rw-r--r--   1 root      root                631 Apr 30  2026 alternatives.log.8.gz
-rw-r--r--   1 root      root                447 Mar 17  2026 alternatives.log.9.gz
-rw-r-----   1 root      adm                   0 Oct 20 00:00 apport.log
-rw-r-----   1 root      adm                 114 Oct 19 01:24 apport.log.1
-rw-r-----   1 root      adm                 153 Sep 23  2025 apport.log.2.gz
-rw-r-----   1 root      adm                 702 Sep 22  2025 apport.log.3.gz
-rw-r-----   1 root      adm                 139 Apr  6  2025 apport.log.4.gz
drwxr-xr-x   2 root      root               4096 Dec 15 06:27 apt
-rw-r-----   1 syslog    adm               24590 Dec 15 09:57 auth.log
-rw-r-----   1 syslog    adm               36326 Dec 12 23:17 auth.log.1
-rw-r-----   1 syslog    adm                2320 Dec  5 23:17 auth.log.2.gz
-rw-r-----   1 syslog    adm                2292 Nov 28 23:17 auth.log.3.gz
-rw-r-----   1 syslog    adm                2274 Nov 21 23:17 auth.log.4.gz
-rw-r--r--   1 root      root              64549 Sep 11  2024 bootstrap.log
-rw-rw----   1 root      utmp                  0 Dec  1 00:00 btmp
-rw-rw----   1 root      utmp                  0 Nov  1 00:00 btmp.1
-rw-r-----   1 root      adm               21297 Apr  6  2025 cloud-init-output.log
-rw-r-----   1 syslog    adm              425094 Apr  6  2025 cloud-init.log
drwxr-xr-x   2 root      root              28672 Dec 10 23:04 containers
drwxr-xr-x   2 root      root               4096 Sep 10  2024 dist-upgrade
-rw-r-----   1 root      adm              106637 Dec 11 06:47 dmesg
-rw-r-----   1 root      adm              102550 Dec  3 06:06 dmesg.0
-rw-r-----   1 root      adm               23461 Dec  1 06:34 dmesg.1.gz
-rw-r-----   1 root      adm               19016 Nov  7 17:57 dmesg.2.gz
-rw-r-----   1 root      adm               34029 Sep 22 06:19 dmesg.3.gz
-rw-r-----   1 root      adm               18950 Aug 26 04:09 dmesg.4.gz
-rw-r--r--   1 root      root              76983 Dec 15 06:27 dpkg.log
-rw-r--r--   1 root      root              55139 Nov 28 06:20 dpkg.log.1
-rw-r--r--   1 root      root               3446 Feb 27  2026 dpkg.log.10.gz
-rw-r--r--   1 root      root               2355 Jan 28  2026 dpkg.log.11.gz
-rw-r--r--   1 root      root               2505 Dec 16  2025 dpkg.log.12.gz
-rw-r--r--   1 root      root               4584 Oct 30 06:29 dpkg.log.2.gz
-rw-r--r--   1 root      root               6386 Sep 30 06:40 dpkg.log.3.gz
-rw-r--r--   1 root      root               4315 Aug 29 06:13 dpkg.log.4.gz
-rw-r--r--   1 root      root               6533 Jul 29 06:14 dpkg.log.5.gz
-rw-r--r--   1 root      root               2788 Jun 19 06:19 dpkg.log.6.gz
-rw-r--r--   1 root      root               3162 May 28  2026 dpkg.log.7.gz
-rw-r--r--   1 root      root               3530 Apr 30  2026 dpkg.log.8.gz
-rw-r--r--   1 root      root               4177 Mar 27  2026 dpkg.log.9.gz
-rw-r--r--   1 root      root              32032 May  4  2025 faillog
drwxrwx---   4 root      adm                4096 Jul 24  2024 installer
drwxr-sr-x+  3 root      systemd-journal    4096 Jul 24  2024 journal
-rw-r-----   1 syslog    adm                   0 Dec 13 00:00 kern.log
-rw-r-----   1 syslog    adm                1447 Dec  9 06:47 kern.log.1
-rw-r-----   1 syslog    adm                 787 Dec  5 23:22 kern.log.2.gz
-rw-r-----   1 syslog    adm                 329 Nov 28 15:37 kern.log.3.gz
-rw-r-----   1 syslog    adm                 111 Nov 20 16:37 kern.log.4.gz
drwxr-xr-x   2 landscape landscape          4096 Nov 21  2023 landscape
-rw-rw-r--   1 root      utmp             292292 Dec 15 09:57 lastlog
drwxr-xr-x   2 root      root               4096 Dec 15 00:00 openvswitch
drwxr-x---  20 root      root               4096 Dec  8 23:03 pods
drwx------   2 root      root               4096 Sep 11  2024 private
-rw-r-----   1 syslog    adm              665114 Dec 15 09:57 syslog
-rw-r-----   1 syslog    adm             1866989 Dec 13 00:00 syslog.1
-rw-r-----   1 syslog    adm              125451 Dec  6 00:00 syslog.2.gz
-rw-r-----   1 syslog    adm              160003 Nov 29 00:00 syslog.3.gz
-rw-r-----   1 syslog    adm              163497 Nov 22 00:00 syslog.4.gz
-rw-r--r--   1 root      root              29513 Dec 15 09:31 ubuntu-advantage.log
drwxr-x---   2 root      adm                4096 Dec  1 00:00 unattended-upgrades
-rw-rw-r--   1 root      utmp              89088 Dec 15 09:57 wtmp



module(load="imuxsock") # provides support for local system logging



module(load="imklog" permitnonkernelfacility="on")


$ActionFileDefaultTemplate RSYSLOG_TraditionalFileFormat

$RepeatedMsgReduction on

$FileOwner syslog
$FileGroup adm
$FileCreateMode 0640
$DirCreateMode 0755
$Umask 0022
$PrivDropToUser syslog
$PrivDropToGroup syslog

$WorkDirectory /var/spool/rsyslog

$IncludeConfig /etc/rsyslog.d/*.conf
```

## 6.1.2.5 — Отправка логов rsyslog на удалённый хост

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: (@@[^[:space:]]+|target=[^[:space:]]+)
- **Шаблоны:**
  - `(@@[^[:space:]]+|target=[^[:space:]]+)`

**Команда:**

```bash
grep "^*.*[^I][^I]*@" /etc/rsyslog.conf /etc/rsyslog.d/*.conf
grep -Psi -- '^\s*([^#]+\s+)?action\(([^#]+\s+)?\btarget=\"?[^#\"]+\"?\b' /etc/rsyslog.conf /etc/rsyslog.d/*.conf
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 6.1.2.6 — Запрет приёма логов от клиентов rsyslog

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
grep -Psi -- '^\h*module\(load=\"?imtcp\"?\)' /etc/rsyslog.conf /etc/rsyslog.d/*.conf
grep -Psi -- '^\h*input\(type=\"?imtcp\"?\b' /etc/rsyslog.conf /etc/rsyslog.d/*.conf
grep -Psi -- '^\h*\$ModLoad\h+imtcp\b' /etc/rsyslog.conf /etc/rsyslog.d/*.conf
grep -Psi -- '^\h*\$InputTCPServerRun\b' /etc/rsyslog.conf /etc/rsyslog.d/*.conf
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 6.1.2.7 — Настроена ли ротация журналов logrotate

- **Статус:** REVIEW
- **Режим:** manual
- **Код возврата:** 0
- **Причина / правило:** требуется ручная проверка по описанию/политике организации

**Команда:**

```bash
cat /etc/logrotate.conf
ls -l /etc/logrotate.d/
```

**Вывод (stdout + stderr):**

```text
# see "man logrotate" for details

# global options do not affect preceding include directives

# rotate log files weekly
weekly

# use the adm group by default, since this is the owning group
# of /var/log/syslog.
su root adm

# keep 4 weeks worth of backlogs
rotate 4

# create new (empty) log files after rotating old ones
create

# use date as a suffix of the rotated file
#dateext

# uncomment this if you want your log files compressed
#compress

# packages drop log rotation information into this directory
include /etc/logrotate.d

# system-specific logs may also be configured here.
total 52
-rw-r--r-- 1 root root 120 Sep 11  2021 alternatives
-rw-r--r-- 1 root root 126 Apr 22  2022 apport
-rw-r--r-- 1 root root 173 Apr  8  2022 apt
-rw-r--r-- 1 root root  91 Mar 18  2022 bootlog
-rw-r--r-- 1 root root 130 Oct 14  2019 btmp
-rw-r--r-- 1 root root 144 Jul 11  2024 cloud-init
-rw-r--r-- 1 root root 112 Sep 11  2021 dpkg
-rw-r--r-- 1 root root 413 Jun 29  2023 openvswitch-switch
-rw-r--r-- 1 root root 374 Dec 23  2021 rsyslog
-rw-r--r-- 1 root root 270 Jun 17  2024 ubuntu-pro-client
-rw-r--r-- 1 root root 209 Sep 19  2021 ufw
-rw-r--r-- 1 root root 235 Feb 19  2021 unattended-upgrades
-rw-r--r-- 1 root root 145 Oct 14  2019 wtmp
```

## 6.1.2.8 — Установлен ли пакет rsyslog-gnutls

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: rsyslog-gnutls is installed
- **Шаблоны:**
  - `rsyslog-gnutls is installed`

**Команда:**

```bash
dpkg-query -s rsyslog-gnutls &>/dev/null && echo "rsyslog-gnutls is installed"
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 6.1.2.9 — Пересылка rsyslog использует TLS gtls

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: StreamDriver[[:space:]]*=[[:space:]]*"?gtls"?
- **Шаблоны:**
  - `StreamDriver[[:space:]]*=[[:space:]]*"?gtls"?`

**Команда:**

```bash
grep -Psi -- '^\h*StreamDriver=\"gtls\"' /etc/rsyslog.conf /etc/rsyslog.d/*.conf
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 6.1.2.10 — Настройка CA-сертификата rsyslog

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** не найден обязательный шаблон: DefaultNetstreamDriverCAFile[[:space:]]*=[[:space:]]*"[^"]+"
- **Шаблоны:**
  - `DefaultNetstreamDriverCAFile[[:space:]]*=[[:space:]]*"[^"]+"`
  - `[^[:space:]]+:[[:space:]]*OK\b`

**Команда:**

```bash
grep -Psi -- 'DefaultNetstreamDriver' /etc/rsyslog.conf /etc/rsyslog.d/*
openssl verify "$(grep -Pso '(?<=DefaultNetstreamDriverCAFile=\")[^\"]+' /etc/rsyslog.conf /etc/rsyslog.d/* 2>/dev/null | head -1)"
```

**Вывод (stdout + stderr):**

```text
Could not open file or uri for loading certificate file from 
40F7C2A9A37F0000:error:16000069:STORE routines:ossl_store_get0_loader_int:unregistered scheme:../crypto/store/store_register.c:237:scheme=file
40F7C2A9A37F0000:error:80000002:system library:file_open:No such file or directory:../providers/implementations/storemgmt/file_store.c:267:calling stat()
Unable to load certificate file
```

## 6.1.3.1 — Права и владельцы файлов в /var/log

- **Статус:** FAIL
- **Режим:** empty
- **Код возврата:** 0
- **Причина / правило:** вывод не пустой

**Команда:**

```bash
find -L /var/log -type f \( -perm /0137 -o ! -user root -o ! -group root \) -print0 | xargs -0 -r stat -Lc '%n:%#a:%U:%G'
```

**Вывод (stdout + stderr):**

```text
/var/log/syslog.3.gz:0640:syslog:adm
/var/log/alternatives.log.6.gz:0644:root:root
/var/log/apport.log.4.gz:0640:root:adm
/var/log/dpkg.log.11.gz:0644:root:root
/var/log/dmesg.3.gz:0640:root:adm
/var/log/dpkg.log.3.gz:0644:root:root
/var/log/syslog.1:0640:syslog:adm
/var/log/dmesg.4.gz:0640:root:adm
/var/log/kern.log:0640:syslog:adm
/var/log/lastlog:0664:root:utmp
/var/log/dmesg.0:0640:root:adm
/var/log/ubuntu-advantage.log:0644:root:root
/var/log/dpkg.log.12.gz:0644:root:root
/var/log/kern.log.4.gz:0640:syslog:adm
/var/log/btmp.1:0660:root:utmp
/var/log/alternatives.log.1:0644:root:root
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@87ccb1f901cd4c2d83d64b2277bd68bc-000000000002116e-00065a760f1b763c.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@87ccb1f901cd4c2d83d64b2277bd68bc-0000000000093b3c-00065c6482226301.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@f5033906b63e4110a3f8d7566a1920b5-00000000000766db-000658d87a8f1037.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@87ccb1f901cd4c2d83d64b2277bd68bc-0000000000108ecd-00065d5552206cca.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@87ccb1f901cd4c2d83d64b2277bd68bc-0000000000211608-00065f6b8d221af4.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@f5033906b63e4110a3f8d7566a1920b5-000000000002833e-00065781066a02bb.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@f5033906b63e4110a3f8d7566a1920b5-0000000000042480-000657f49caf41a1.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@000659d0dda64273-cd0979c0c164b8fd.journal~:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@ae5bd6acec94413f86c216d0bad81abd-0000000000000001-0006594100ebb40b.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@87ccb1f901cd4c2d83d64b2277bd68bc-000000000004bf91-00065b405a49c771.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@87ccb1f901cd4c2d83d64b2277bd68bc-00000000000f1802-00065d22cb813116.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@87ccb1f901cd4c2d83d64b2277bd68bc-00000000000c2a93-00065cbfa4f3f76a.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@0006594100ecc02c-0f9baae4ab7323ce.journal~:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@5abb6dd8ca8643c49ef93a32ae51c66e-0000000000000001-00065fb37527a032.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@87ccb1f901cd4c2d83d64b2277bd68bc-0000000000134d12-00065dad5252fbff.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@f5033906b63e4110a3f8d7566a1920b5-000000000005c5ed-0006586745e2c60f.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@87ccb1f901cd4c2d83d64b2277bd68bc-00000000001fcb07-00065f3f71cc5f1b.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@87ccb1f901cd4c2d83d64b2277bd68bc-00000000001d0a5a-00065ee89e5dbdf9.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@87ccb1f901cd4c2d83d64b2277bd68bc-00000000000165f4-00065a409564a749.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@87ccb1f901cd4c2d83d64b2277bd68bc-000000000011f481-00065d82ec3bf08e.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@000659d0fb800863-36232758188eaad5.journal~:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@87ccb1f901cd4c2d83d64b2277bd68bc-0000000000000001-000659eb60b6d00f.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@87ccb1f901cd4c2d83d64b2277bd68bc-00000000000413ff-00065b0f9668caa9.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@00065fb37528642e-75a2b652370f8758.journal~:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@87ccb1f901cd4c2d83d64b2277bd68bc-000000000018d969-00065e605e504f87.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@87ccb1f901cd4c2d83d64b2277bd68bc-0000000000056b11-00065b716608f9c1.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@87ccb1f901cd4c2d83d64b2277bd68bc-000000000016163f-00065e079b862a29.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@87ccb1f901cd4c2d83d64b2277bd68bc-0000000000178313-00065e36deb94d82.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@87ccb1f901cd4c2d83d64b2277bd68bc-0000000000081963-00065c351b50af91.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@87ccb1f901cd4c2d83d64b2277bd68bc-000000000002bd0d-00065aa9a058033e.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/user-1000.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@ae5bd6acec94413f86c216d0bad81abd-000000000000b51e-000659717c7858ed.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@87ccb1f901cd4c2d83d64b2277bd68bc-00000000000ab27c-00065c91e60b4be3.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@87ccb1f901cd4c2d83d64b2277bd68bc-00000000001babad-00065ebce25f226b.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@87ccb1f901cd4c2d83d64b2277bd68bc-00000000001a3470-00065e8b4c5b5663.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@87ccb1f901cd4c2d83d64b2277bd68bc-00000000001e7038-00065f16588c55da.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/user-1000@b811b1a59ba5401c8c07be49c412ef32-0000000000086cd8-00065c4bdc507e35.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@f5033906b63e4110a3f8d7566a1920b5-0000000000069612-0006589fad02e4ed.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@000659e20449a1fa-e359f8fb204d2061.journal~:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@000659eb60b78095-0bc154c13f1002eb.journal~:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@87ccb1f901cd4c2d83d64b2277bd68bc-0000000000076d59-00065c04b7f7f45b.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@87ccb1f901cd4c2d83d64b2277bd68bc-0000000000061672-00065ba24edaeea1.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@87ccb1f901cd4c2d83d64b2277bd68bc-000000000014b26b-00065ddaa00db8e3.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@f5033906b63e4110a3f8d7566a1920b5-000000000004f4b5-0006582e37098a6c.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@87ccb1f901cd4c2d83d64b2277bd68bc-000000000006c1f4-00065bd372c592e0.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@f5033906b63e4110a3f8d7566a1920b5-000000000003545f-000657bbc7d56ef1.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@87ccb1f901cd4c2d83d64b2277bd68bc-000000000000b52b-00065a135aa09519.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@87ccb1f901cd4c2d83d64b2277bd68bc-00000000000da1f3-00065cf05aeb32a5.journal:0640:root:systemd-journal
/var/log/journal/a85a76658f6c475ca0b1868a17b47122/system@87ccb1f901cd4c2d83d64b2277bd68bc-000000000003685d-00065adbdd8c377c.journal:0640:root:systemd-journal
/var/log/alternatives.log.5.gz:0644:root:root
/var/log/alternatives.log:0644:root:root
/var/log/dpkg.log.8.gz:0644:root:root
/var/log/syslog.2.gz:0640:syslog:adm
/var/log/apt/term.log:0640:root:adm
/var/log/apt/history.log.1.gz:0644:root:root
/var/log/apt/history.log.10.gz:0644:root:root
/var/log/apt/history.log.7.gz:0644:root:root
/var/log/apt/history.log.4.gz:0644:root:root
/var/log/apt/term.log.10.gz:0640:root:adm
/var/log/apt/term.log.7.gz:0640:root:adm
/var/log/apt/history.log.6.gz:0644:root:root
/var/log/apt/term.log.4.gz:0640:root:adm
/var/log/apt/history.log.5.gz:0644:root:root
/var/log/apt/eipp.log.xz:0644:root:root
/var/log/apt/term.log.1.gz:0640:root:adm
/var/log/apt/history.log.9.gz:0644:root:root
/var/log/apt/history.log.12.gz:0644:root:root
/var/log/apt/term.log.11.gz:0640:root:adm
/var/log/apt/term.log.6.gz:0640:root:adm
/var/log/apt/history.log.11.gz:0644:root:root
/var/log/apt/term.log.12.gz:0640:root:adm
/var/log/apt/term.log.3.gz:0640:root:adm
/var/log/apt/term.log.2.gz:0640:root:adm
/var/log/apt/term.log.8.gz:0640:root:adm
/var/log/apt/history.log:0644:root:root
/var/log/apt/history.log.3.gz:0644:root:root
/var/log/apt/term.log.5.gz:0640:root:adm
/var/log/apt/history.log.8.gz:0644:root:root
/var/log/apt/history.log.2.gz:0644:root:root
/var/log/apt/term.log.9.gz:0640:root:adm
/var/log/apport.log.3.gz:0640:root:adm
/var/log/syslog.4.gz:0640:syslog:adm
/var/log/dpkg.log:0644:root:root
/var/log/alternatives.log.8.gz:0644:root:root
/var/log/auth.log.4.gz:0640:syslog:adm
/var/log/dpkg.log.5.gz:0644:root:root
/var/log/dpkg.log.7.gz:0644:root:root
/var/log/kern.log.2.gz:0640:syslog:adm
/var/log/dmesg.2.gz:0640:root:adm
/var/log/installer/media-info:0755:root:root
/var/log/installer/curtin-install.log:0644:root:root
/var/log/installer/casper-md5check.json:0644:root:root
/var/log/installer/device-map.json:0644:root:root
/var/log/installer/block/discover.log:0644:root:root
/var/log/installer/block/probe-data.json:0644:root:root
/var/log/apport.log:0640:root:adm
/var/log/kern.log.1:0640:syslog:adm
/var/log/auth.log.1:0640:syslog:adm
/var/log/unattended-upgrades/unattended-upgrades-dpkg.log.4.gz:0644:root:adm
/var/log/unattended-upgrades/unattended-upgrades.log.4.gz:0644:root:root
/var/log/unattended-upgrades/unattended-upgrades-shutdown.log:0644:root:root
/var/log/unattended-upgrades/unattended-upgrades.log.1.gz:0644:root:root
/var/log/unattended-upgrades/unattended-upgrades-dpkg.log.2.gz:0644:root:adm
/var/log/unattended-upgrades/unattended-upgrades-dpkg.log.1.gz:0644:root:adm
/var/log/unattended-upgrades/unattended-upgrades-shutdown.log.2.gz:0644:root:root
/var/log/unattended-upgrades/unattended-upgrades-dpkg.log.3.gz:0644:root:adm
/var/log/unattended-upgrades/unattended-upgrades.log.6.gz:0644:root:root
/var/log/unattended-upgrades/unattended-upgrades.log.5.gz:0644:root:root
/var/log/unattended-upgrades/unattended-upgrades-dpkg.log.5.gz:0644:root:adm
/var/log/unattended-upgrades/unattended-upgrades-dpkg.log:0644:root:adm
/var/log/unattended-upgrades/unattended-upgrades.log:0644:root:root
/var/log/unattended-upgrades/unattended-upgrades-shutdown.log.1.gz:0644:root:root
/var/log/unattended-upgrades/unattended-upgrades.log.2.gz:0644:root:root
/var/log/unattended-upgrades/unattended-upgrades-dpkg.log.6.gz:0644:root:adm
/var/log/unattended-upgrades/unattended-upgrades.log.3.gz:0644:root:root
/var/log/alternatives.log.11.gz:0644:root:root
/var/log/alternatives.log.4.gz:0644:root:root
/var/log/alternatives.log.7.gz:0644:root:root
/var/log/alternatives.log.3.gz:0644:root:root
/var/log/apport.log.2.gz:0640:root:adm
/var/log/kern.log.3.gz:0640:syslog:adm
/var/log/dpkg.log.10.gz:0644:root:root
/var/log/alternatives.log.9.gz:0644:root:root
/var/log/dpkg.log.6.gz:0644:root:root
/var/log/dpkg.log.2.gz:0644:root:root
/var/log/alternatives.log.10.gz:0644:root:root
/var/log/auth.log.3.gz:0640:syslog:adm
/var/log/dmesg:0640:root:adm
/var/log/auth.log.2.gz:0640:syslog:adm
/var/log/wtmp:0664:root:utmp
/var/log/syslog:0640:syslog:adm
/var/log/bootstrap.log:0644:root:root
/var/log/dpkg.log.1:0644:root:root
/var/log/dpkg.log.4.gz:0644:root:root
/var/log/btmp:0660:root:utmp
/var/log/cloud-init.log:0640:syslog:adm
/var/log/cloud-init-output.log:0640:root:adm
/var/log/dpkg.log.9.gz:0644:root:root
/var/log/auth.log:0640:syslog:adm
/var/log/apport.log.1:0640:root:adm
/var/log/dmesg.1.gz:0640:root:adm
/var/log/faillog:0644:root:root
/var/log/alternatives.log.2.gz:0644:root:root
/var/log/pods/metallb_metallb-speaker-jp6ks_fc30bcf1-dd29-4f07-83d0-007fdaeecb27/speaker/66.log.20261001-033602.gz:0644:root:root
/var/log/pods/argo-cd_argo-cd-argocd-repo-server-776884d68b-mgmd2_42727fc9-51d2-42ef-b80d-e3614972bddb/repo-server/0.log.20261107-094951.gz:0644:root:root
/var/log/pods/argo-cd_argo-cd-argocd-repo-server-776884d68b-mgmd2_42727fc9-51d2-42ef-b80d-e3614972bddb/repo-server/1.log.20261214-191301.gz:0644:root:root
/var/log/pods/argo-cd_argo-cd-argocd-repo-server-776884d68b-mgmd2_42727fc9-51d2-42ef-b80d-e3614972bddb/repo-server/1.log.20261214-235425.gz:0644:root:root
/var/log/pods/argo-cd_argo-cd-argocd-repo-server-776884d68b-mgmd2_42727fc9-51d2-42ef-b80d-e3614972bddb/repo-server/0.log.20261107-052427.gz:0644:root:root
/var/log/pods/argo-cd_argo-cd-argocd-repo-server-776884d68b-mgmd2_42727fc9-51d2-42ef-b80d-e3614972bddb/repo-server/0.log.20261107-015153.gz:0644:root:root
/var/log/pods/argo-cd_argo-cd-argocd-repo-server-776884d68b-mgmd2_42727fc9-51d2-42ef-b80d-e3614972bddb/repo-server/1.log.20261215-042419.gz:0644:root:root
/var/log/pods/scs_scs-wiki-pipeline-644d4fbb66-9rbsl_16de0928-f0af-4af7-a807-1c50c8aa4fa7/pipeline/1.log.20261212-140921.gz:0644:root:root
/var/log/pods/scs_scs-wiki-pipeline-644d4fbb66-9rbsl_16de0928-f0af-4af7-a807-1c50c8aa4fa7/pipeline/0.log.20261102-181737.gz:0644:root:root
/var/log/pods/scs_scs-wiki-pipeline-644d4fbb66-9rbsl_16de0928-f0af-4af7-a807-1c50c8aa4fa7/pipeline/0.log.20261031-011330.gz:0644:root:root
/var/log/pods/scs_scs-wiki-pipeline-644d4fbb66-9rbsl_16de0928-f0af-4af7-a807-1c50c8aa4fa7/pipeline/1.log.20261207-052712.gz:0644:root:root
/var/log/pods/scs_scs-wiki-pipeline-644d4fbb66-9rbsl_16de0928-f0af-4af7-a807-1c50c8aa4fa7/pipeline/0.log.20261028-090827.gz:0644:root:root
/var/log/pods/scs_scs-wiki-pipeline-644d4fbb66-9rbsl_16de0928-f0af-4af7-a807-1c50c8aa4fa7/pipeline/1.log.20261209-214811.gz:0644:root:root
/var/log/pods/litellm_litellm-5c88f64f76-dqd99_e913bb66-542b-4c94-8e97-d166a4608780/xray/1.log.20261210-102253.gz:0644:root:root
/var/log/pods/litellm_litellm-5c88f64f76-dqd99_e913bb66-542b-4c94-8e97-d166a4608780/xray/1.log.20261205-182519.gz:0644:root:root
/var/log/pods/litellm_litellm-5c88f64f76-dqd99_e913bb66-542b-4c94-8e97-d166a4608780/xray/1.log.20261201-022246.gz:0644:root:root
/var/log/pods/litellm_litellm-5c88f64f76-dqd99_e913bb66-542b-4c94-8e97-d166a4608780/litellm/1.log.20261209-063127.gz:0644:root:root
/var/log/pods/litellm_litellm-5c88f64f76-dqd99_e913bb66-542b-4c94-8e97-d166a4608780/litellm/0.log.20261102-232322.gz:0644:root:root
/var/log/pods/litellm_litellm-5c88f64f76-dqd99_e913bb66-542b-4c94-8e97-d166a4608780/litellm/0.log.20261107-021714.gz:0644:root:root
/var/log/pods/litellm_litellm-5c88f64f76-dqd99_e913bb66-542b-4c94-8e97-d166a4608780/litellm/1.log.20261204-054335.gz:0644:root:root
/var/log/pods/litellm_litellm-5c88f64f76-dqd99_e913bb66-542b-4c94-8e97-d166a4608780/litellm/0.log.20261107-020213.gz:0644:root:root
/var/log/pods/litellm_litellm-5c88f64f76-dqd99_e913bb66-542b-4c94-8e97-d166a4608780/litellm/1.log.20261129-031433.gz:0644:root:root
/var/log/pods/longhorn-system_longhorn-manager-vtp67_eaa58eff-685b-4575-9807-9819ced3c4a6/longhorn-manager/32.log.20261117-024107.gz:0644:root:root
/var/log/pods/longhorn-system_longhorn-manager-vtp67_eaa58eff-685b-4575-9807-9819ced3c4a6/longhorn-manager/31.log.20261019-012624.gz:0644:root:root
/var/log/pods/longhorn-system_longhorn-manager-vtp67_eaa58eff-685b-4575-9807-9819ced3c4a6/longhorn-manager/31.log.20261012-012920.gz:0644:root:root
/var/log/pods/longhorn-system_longhorn-manager-vtp67_eaa58eff-685b-4575-9807-9819ced3c4a6/longhorn-manager/32.log.20261124-022739.gz:0644:root:root
/var/log/pods/longhorn-system_longhorn-manager-vtp67_eaa58eff-685b-4575-9807-9819ced3c4a6/longhorn-manager/32.log.20261205-142816.gz:0644:root:root
/var/log/pods/longhorn-system_longhorn-manager-vtp67_eaa58eff-685b-4575-9807-9819ced3c4a6/longhorn-manager/31.log.20261030-032909.gz:0644:root:root
/var/log/pods/scs_scs-gateway-7b969cc8f4-zrfmw_eb9f5548-0d87-408b-a37f-b4fbdb5a3e91/gateway/1.log.20261204-044915.gz:0644:root:root
/var/log/pods/scs_scs-gateway-7b969cc8f4-zrfmw_eb9f5548-0d87-408b-a37f-b4fbdb5a3e91/gateway/1.log.20261210-193222.gz:0644:root:root
/var/log/pods/scs_scs-gateway-7b969cc8f4-zrfmw_eb9f5548-0d87-408b-a37f-b4fbdb5a3e91/gateway/1.log.20261207-120948.gz:0644:root:root
/var/log/landscape/sysinfo.log:0644:landscape:landscape
/var/log/openvswitch/ovsdb-server.log.15.gz:0640:root:adm
/var/log/openvswitch/ovs-vswitchd.log.25.gz:0640:root:adm
/var/log/openvswitch/ovsdb-server.log.30.gz:0640:root:adm
/var/log/openvswitch/ovsdb-server.log.17.gz:0640:root:adm
/var/log/openvswitch/ovsdb-server.log.11.gz:0640:root:adm
/var/log/openvswitch/ovsdb-server.log.28.gz:0640:root:adm
/var/log/openvswitch/ovsdb-server.log.10.gz:0640:root:adm
/var/log/openvswitch/ovs-vswitchd.log.27.gz:0640:root:adm
/var/log/openvswitch/ovsdb-server.log.25.gz:0640:root:adm
/var/log/openvswitch/ovsdb-server.log.7.gz:0640:root:adm
/var/log/openvswitch/ovsdb-server.log.26.gz:0640:root:adm
/var/log/openvswitch/ovsdb-server.log:0640:root:adm
/var/log/openvswitch/ovsdb-server.log.4.gz:0640:root:adm
/var/log/openvswitch/ovs-vswitchd.log.15.gz:0640:root:adm
/var/log/openvswitch/ovs-vswitchd.log.21.gz:0640:root:adm
/var/log/openvswitch/ovs-vswitchd.log.30.gz:0640:root:adm
/var/log/openvswitch/ovs-vswitchd.log.6.gz:0640:root:adm
/var/log/openvswitch/ovsdb-server.log.21.gz:0640:root:adm
/var/log/openvswitch/ovs-vswitchd.log.17.gz:0640:root:adm
/var/log/openvswitch/ovs-vswitchd.log.9.gz:0640:root:adm
/var/log/openvswitch/ovs-vswitchd.log.19.gz:0640:root:adm
/var/log/openvswitch/ovsdb-server.log.8.gz:0640:root:adm
/var/log/openvswitch/ovs-vswitchd.log.29.gz:0640:root:adm
/var/log/openvswitch/ovsdb-server.log.9.gz:0640:root:adm
/var/log/openvswitch/ovsdb-server.log.23.gz:0640:root:adm
/var/log/openvswitch/ovsdb-server.log.14.gz:0640:root:adm
/var/log/openvswitch/ovsdb-server.log.5.gz:0640:root:adm
/var/log/openvswitch/ovs-vswitchd.log.3.gz:0640:root:adm
/var/log/openvswitch/ovsdb-server.log.20.gz:0640:root:adm
/var/log/openvswitch/ovs-vswitchd.log.14.gz:0640:root:adm
/var/log/openvswitch/ovsdb-server.log.27.gz:0640:root:adm
/var/log/openvswitch/ovsdb-server.log.6.gz:0640:root:adm
/var/log/openvswitch/ovs-vswitchd.log.24.gz:0640:root:adm
/var/log/openvswitch/ovs-vswitchd.log.2.gz:0640:root:adm
/var/log/openvswitch/ovsdb-server.log.1.gz:0640:root:adm
/var/log/openvswitch/ovs-vswitchd.log.18.gz:0640:root:adm
/var/log/openvswitch/ovs-vswitchd.log.7.gz:0640:root:adm
/var/log/openvswitch/ovs-vswitchd.log.4.gz:0640:root:adm
/var/log/openvswitch/ovsdb-server.log.18.gz:0640:root:adm
/var/log/openvswitch/ovs-vswitchd.log:0640:root:adm
/var/log/openvswitch/ovs-vswitchd.log.8.gz:0640:root:adm
/var/log/openvswitch/ovs-vswitchd.log.11.gz:0640:root:adm
/var/log/openvswitch/ovs-vswitchd.log.23.gz:0640:root:adm
/var/log/openvswitch/ovsdb-server.log.29.gz:0640:root:adm
/var/log/openvswitch/ovsdb-server.log.3.gz:0640:root:adm
/var/log/openvswitch/ovs-vswitchd.log.20.gz:0640:root:adm
/var/log/openvswitch/ovsdb-server.log.16.gz:0640:root:adm
/var/log/openvswitch/ovs-vswitchd.log.16.gz:0640:root:adm
/var/log/openvswitch/ovsdb-server.log.13.gz:0640:root:adm
/var/log/openvswitch/ovs-vswitchd.log.13.gz:0640:root:adm
/var/log/openvswitch/ovs-vswitchd.log.5.gz:0640:root:adm
/var/log/openvswitch/ovsdb-server.log.12.gz:0640:root:adm
/var/log/openvswitch/ovsdb-server.log.2.gz:0640:root:adm
/var/log/openvswitch/ovs-vswitchd.log.1.gz:0640:root:adm
/var/log/openvswitch/ovsdb-server.log.24.gz:0640:root:adm
/var/log/openvswitch/ovsdb-server.log.22.gz:0640:root:adm
/var/log/openvswitch/ovs-vswitchd.log.26.gz:0640:root:adm
/var/log/openvswitch/ovs-vswitchd.log.28.gz:0640:root:adm
/var/log/openvswitch/ovs-vswitchd.log.12.gz:0640:root:adm
/var/log/openvswitch/ovsdb-server.log.19.gz:0640:root:adm
/var/log/openvswitch/ovs-vswitchd.log.10.gz:0640:root:adm
/var/log/openvswitch/ovs-vswitchd.log.22.gz:0640:root:adm
```

## 6.2.1.1 — Пакеты аудита установлены

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: auditd is installed
- **Шаблоны:**
  - `auditd is installed`
  - `audispd-plugins is installed`

**Команда:**

```bash
dpkg-query -s auditd &>/dev/null && echo "auditd is installed"
dpkg-query -s audispd-plugins &>/dev/null && echo "audispd-plugins is installed"
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 6.2.1.2 — Служба auditd включена и активна

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: (^|[[:space:]])enabled([[:space:]]|$)
- **Шаблоны:**
  - `(^|[[:space:]])enabled([[:space:]]|$)`
  - `(^|[[:space:]])active([[:space:]]|$)`

**Команда:**

```bash
systemctl is-enabled auditd | grep '^enabled'
systemctl is-active auditd | grep '^active'
```

**Вывод (stdout + stderr):**

```text
Failed to get unit file state for auditd.service: No such file or directory
```

## 6.2.1.3 — Аудит процессов до запуска auditd

- **Статус:** FAIL
- **Режим:** empty
- **Код возврата:** 0
- **Причина / правило:** вывод не пустой

**Команда:**

```bash
find /boot -type f -name 'grub.cfg' -exec grep -Ph -- '^\h*linux' {} + | grep -v 'audit=1'
```

**Вывод (stdout + stderr):**

```text
	linux	/boot/vmlinuz-5.15.0-208-generic root=UUID=34b5413d-c0ae-441a-9c8b-8b627ad899c5 ro  
		linux	/boot/vmlinuz-5.15.0-208-generic root=UUID=34b5413d-c0ae-441a-9c8b-8b627ad899c5 ro  
		linux	/boot/vmlinuz-5.15.0-208-generic root=UUID=34b5413d-c0ae-441a-9c8b-8b627ad899c5 ro recovery nomodeset dis_ucode_ldr 
		linux	/boot/vmlinuz-5.15.0-202-generic root=UUID=34b5413d-c0ae-441a-9c8b-8b627ad899c5 ro  
		linux	/boot/vmlinuz-5.15.0-202-generic root=UUID=34b5413d-c0ae-441a-9c8b-8b627ad899c5 ro recovery nomodeset dis_ucode_ldr 
```

## 6.2.1.4 — Задан лимит очереди audit_backlog_limit

- **Статус:** FAIL
- **Режим:** empty
- **Код возврата:** 0
- **Причина / правило:** вывод не пустой

**Команда:**

```bash
find /boot -type f -name 'grub.cfg' -exec grep -Ph -- '^\h*linux' {} + | grep -Pv 'audit_backlog_limit=\d+\b'
```

**Вывод (stdout + stderr):**

```text
	linux	/boot/vmlinuz-5.15.0-208-generic root=UUID=34b5413d-c0ae-441a-9c8b-8b627ad899c5 ro  
		linux	/boot/vmlinuz-5.15.0-208-generic root=UUID=34b5413d-c0ae-441a-9c8b-8b627ad899c5 ro  
		linux	/boot/vmlinuz-5.15.0-208-generic root=UUID=34b5413d-c0ae-441a-9c8b-8b627ad899c5 ro recovery nomodeset dis_ucode_ldr 
		linux	/boot/vmlinuz-5.15.0-202-generic root=UUID=34b5413d-c0ae-441a-9c8b-8b627ad899c5 ro  
		linux	/boot/vmlinuz-5.15.0-202-generic root=UUID=34b5413d-c0ae-441a-9c8b-8b627ad899c5 ro recovery nomodeset dis_ucode_ldr 
```

## 6.2.2.1 — Размер хранилища журналов аудита

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** не найден обязательный шаблон: max_log_file[[:space:]]*=[[:space:]]*[0-9]+
- **Шаблоны:**
  - `max_log_file[[:space:]]*=[[:space:]]*[0-9]+`

**Команда:**

```bash
grep -Po -- '^\h*max_log_file\h*=\h*\d+\b' /etc/audit/auditd.conf
```

**Вывод (stdout + stderr):**

```text
grep: /etc/audit/auditd.conf: No such file or directory
```

## 6.2.2.2 — Автоудаление старых журналов аудита отключено

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** не найден обязательный шаблон: max_log_file_action[[:space:]]*=[[:space:]]*keep_logs
- **Шаблоны:**
  - `max_log_file_action[[:space:]]*=[[:space:]]*keep_logs`

**Команда:**

```bash
grep max_log_file_action /etc/audit/auditd.conf
```

**Вывод (stdout + stderr):**

```text
grep: /etc/audit/auditd.conf: No such file or directory
```

## 6.2.2.3 — Реакция системы на переполнение журналов

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** не найден обязательный шаблон: disk_full_action[[:space:]]*=[[:space:]]*(halt|single)
- **Шаблоны:**
  - `disk_full_action[[:space:]]*=[[:space:]]*(halt|single)`
  - `disk_error_action[[:space:]]*=[[:space:]]*(syslog|single|halt)`

**Команда:**

```bash
grep -Pi -- '^\h*disk_full_action\h*=\h*(halt|single)\b' /etc/audit/auditd.conf
grep -Pi -- '^\h*disk_error_action\h*=\h*(syslog|single|halt)\b' /etc/audit/auditd.conf
```

**Вывод (stdout + stderr):**

```text
grep: /etc/audit/auditd.conf: No such file or directory
grep: /etc/audit/auditd.conf: No such file or directory
```

## 6.2.2.4 — Предупреждение при нехватке места под аудит

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** не найден обязательный шаблон: space_left_action[[:space:]]*=[[:space:]]*(email|exec|single|halt)
- **Шаблоны:**
  - `space_left_action[[:space:]]*=[[:space:]]*(email|exec|single|halt)`
  - `admin_space_left_action[[:space:]]*=[[:space:]]*(single|halt)`

**Команда:**

```bash
grep -Pi -- '^\h*space_left_action\h*=\h*(email|exec|single|halt)\b' /etc/audit/auditd.conf
grep -Pi -- '^\h*admin_space_left_action\h*=\h*(single|halt)\b' /etc/audit/auditd.conf
```

**Вывод (stdout + stderr):**

```text
grep: /etc/audit/auditd.conf: No such file or directory
grep: /etc/audit/auditd.conf: No such file or directory
```

## 6.2.3.1 — Аудит изменений sudoers

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** не найден обязательный шаблон: -w[[:space:]]+/etc/sudoers[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+scope
- **Шаблоны:**
  - `-w[[:space:]]+/etc/sudoers[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+scope`
  - `-w[[:space:]]+/etc/sudoers\.d[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+scope`

**Команда:**

```bash
auditctl -l | grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/sudo'
grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/sudo' /etc/audit/rules.d/*.rules
```

**Вывод (stdout + stderr):**

```text
bash: line 1: auditctl: command not found
```

## 6.2.3.2 — Аудит действий от другого пользователя

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** не найден обязательный шаблон: arch=b64.*euid!=uid.*execve.*user_emulation
- **Шаблоны:**
  - `arch=b64.*euid!=uid.*execve.*user_emulation`
  - `arch=b32.*euid!=uid.*execve.*user_emulation`

**Команда:**

```bash
auditctl -l | grep execve
grep -Ps -- 'execve' /etc/audit/rules.d/*.rules
```

**Вывод (stdout + stderr):**

```text
bash: line 1: auditctl: command not found
```

## 6.2.3.3 — Аудит изменений файла журнала sudo

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** не найден обязательный шаблон: Defaults[[:space:]]+.*logfile[[:space:]]*=
- **Шаблоны:**
  - `Defaults[[:space:]]+.*logfile[[:space:]]*=`
  - `sudo\.log.*-k[[:space:]]+sudo_log_file`

**Команда:**

```bash
grep -rPi '^\h*Defaults\h+.*logfile\h*=' /etc/sudoers*
auditctl -l | grep -Ps -- 'sudo.log'
grep -Ps -- 'sudo.log' /etc/audit/rules.d/*.rules
```

**Вывод (stdout + stderr):**

```text
bash: line 2: auditctl: command not found
```

## 6.2.3.4 — Аудит изменения даты и времени

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** не найден обязательный шаблон: (adjtimex|settimeofday).*time-change
- **Шаблоны:**
  - `(adjtimex|settimeofday).*time-change`
  - `clock_settime.*time-change`
  - `/etc/localtime.*time-change`

**Команда:**

```bash
auditctl -l | grep -Ps -- '(adjtimex|settimeofday|clock_settime)'
auditctl -l | grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/localtime'
grep -Ps -- '(adjtimex|settimeofday|clock_settime)' /etc/audit/rules.d/*.rules
grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/localtime' /etc/audit/rules.d/*.rules
```

**Вывод (stdout + stderr):**

```text
bash: line 1: auditctl: command not found
bash: line 2: auditctl: command not found
```

## 6.2.3.5 — Аудит изменения имени хоста и домена

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** не найден обязательный шаблон: arch=b32.*sethostname.*setdomainname.*system-locale
- **Шаблоны:**
  - `arch=b32.*sethostname.*setdomainname.*system-locale`
  - `arch=b64.*sethostname.*setdomainname.*system-locale`

**Команда:**

```bash
auditctl -l | grep -Ps -- 'sethostname|setdomainname'
grep -Ps -- 'sethostname|setdomainname' /etc/audit/rules.d/*.rules
```

**Вывод (stdout + stderr):**

```text
bash: line 1: auditctl: command not found
```

## 6.2.3.6 — Аудит изменений /etc/issue и /etc/issue.net

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** не найден обязательный шаблон: -w[[:space:]]+/etc/issue[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+system-locale
- **Шаблоны:**
  - `-w[[:space:]]+/etc/issue[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+system-locale`
  - `-w[[:space:]]+/etc/issue\.net[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+system-locale`

**Команда:**

```bash
auditctl -l | grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/issue'
grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/issue' /etc/audit/rules.d/*.rules
```

**Вывод (stdout + stderr):**

```text
bash: line 1: auditctl: command not found
```

## 6.2.3.7 — Аудит изменений /etc/hosts и /etc/hostname

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** не найден обязательный шаблон: -w[[:space:]]+/etc/hosts[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+system-locale
- **Шаблоны:**
  - `-w[[:space:]]+/etc/hosts[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+system-locale`
  - `-w[[:space:]]+/etc/hostname[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+system-locale`

**Команда:**

```bash
auditctl -l | grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/host'
grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/host' /etc/audit/rules.d/*.rules
```

**Вывод (stdout + stderr):**

```text
bash: line 1: auditctl: command not found
```

## 6.2.3.8 — Аудит изменений /etc/network и /etc/networks

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** не найден обязательный шаблон: -w[[:space:]]+/etc/network[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+system-locale
- **Шаблоны:**
  - `-w[[:space:]]+/etc/network[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+system-locale`
  - `-w[[:space:]]+/etc/networks[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+system-locale`

**Команда:**

```bash
auditctl -l | grep -Ps -- '\/etc\/net'
grep -Ps -- '\/etc\/net' /etc/audit/rules.d/*.rules
```

**Вывод (stdout + stderr):**

```text
bash: line 1: auditctl: command not found
```

## 6.2.3.9 — Аудит изменений конфигурации netplan

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** не найден обязательный шаблон: -w[[:space:]]+/etc/netplan[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+system-locale
- **Шаблоны:**
  - `-w[[:space:]]+/etc/netplan[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+system-locale`

**Команда:**

```bash
auditctl -l | grep -Ps -- '\/etc\/netplan'
grep -Ps -- '\/etc\/netplan' /etc/audit/rules.d/*.rules
```

**Вывод (stdout + stderr):**

```text
bash: line 1: auditctl: command not found
```

## 6.2.3.10 — Аудит запуска привилегированных команд

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** не найден обязательный шаблон: OK:
- **Шаблоны:**
  - `OK:`
  - `!Warning:`

**Команда:**

```bash
for P in $(findmnt -n -l -k -it $(awk '/nodev/ { print $2 }' /proc/filesystems | paste -sd,) | grep -Pv 'noexec|nosuid' | awk '{print $1}'); do find "$P" -xdev -perm /6000 -type f; done | while read -r f; do grep -q "$f" /etc/audit/rules.d/*.rules && echo "OK: $f" || echo "Warning: $f not found"; done
for P in $(findmnt -n -l -k -it $(awk '/nodev/ { print $2 }' /proc/filesystems | paste -sd,) | grep -Pv 'noexec|nosuid' | awk '{print $1}'); do find "$P" -xdev -perm /6000 -type f; done | while read -r f; do auditctl -l | grep -q "$f" && echo "OK: $f" || echo "Warning: $f not found in running"; done
```

**Вывод (stdout + stderr):**

```text
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3617/fs/usr/sbin/unix_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3617/fs/usr/bin/gpasswd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3617/fs/usr/bin/chage not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3617/fs/usr/bin/chsh not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3617/fs/usr/bin/newuidmap not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3617/fs/usr/bin/newgidmap not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3617/fs/usr/bin/passwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3617/fs/usr/bin/expiry not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3617/fs/usr/bin/chfn not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3617/fs/usr/bin/newgrp not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3617/fs/usr/bin/su not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6037/fs/usr/sbin/unix_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6037/fs/usr/bin/gpasswd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6037/fs/usr/bin/chage not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6037/fs/usr/bin/chsh not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6037/fs/usr/bin/mount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6037/fs/usr/bin/passwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6037/fs/usr/bin/umount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6037/fs/usr/bin/expiry not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6037/fs/usr/bin/chfn not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6037/fs/usr/bin/newgrp not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6037/fs/usr/bin/su not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4008/fs/usr/sbin/unix_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4008/fs/usr/bin/gpasswd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4008/fs/usr/bin/chage not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4008/fs/usr/bin/chsh not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4008/fs/usr/bin/mount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4008/fs/usr/bin/passwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4008/fs/usr/bin/umount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4008/fs/usr/bin/expiry not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4008/fs/usr/bin/chfn not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4008/fs/usr/bin/newgrp not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4008/fs/usr/bin/su not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9618/fs/package/admin/s6-overlay-helpers-0.1.2.2/command/s6-overlay-suexec not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/643/fs/usr/sbin/pam_extrausers_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/643/fs/usr/sbin/unix_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/643/fs/usr/bin/gpasswd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/643/fs/usr/bin/chage not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/643/fs/usr/bin/chsh not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/643/fs/usr/bin/mount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/643/fs/usr/bin/passwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/643/fs/usr/bin/umount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/643/fs/usr/bin/expiry not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/643/fs/usr/bin/chfn not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/643/fs/usr/bin/newgrp not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/643/fs/usr/bin/su not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7203/fs/usr/sbin/unix_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7203/fs/usr/bin/gpasswd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7203/fs/usr/bin/chage not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7203/fs/usr/bin/chsh not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7203/fs/usr/bin/mount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7203/fs/usr/bin/passwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7203/fs/usr/bin/umount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7203/fs/usr/bin/expiry not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7203/fs/usr/bin/chfn not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7203/fs/usr/bin/newgrp not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7203/fs/usr/bin/su not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7221/fs/usr/sbin/unix_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7221/fs/usr/bin/gpasswd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7221/fs/usr/bin/chage not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7221/fs/usr/bin/chsh not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7221/fs/usr/bin/mount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7221/fs/usr/bin/passwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7221/fs/usr/bin/umount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7221/fs/usr/bin/expiry not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7221/fs/usr/bin/chfn not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7221/fs/usr/bin/newgrp not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7221/fs/usr/bin/su not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/39/fs/sbin/mount.nfs not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/39/fs/usr/lib/dbus-1/dbus-daemon-launch-helper not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9672/fs/usr/bin/ssh-agent not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9672/fs/usr/lib/openssh/ssh-keysign not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9718/fs/usr/bin/gpasswd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9718/fs/usr/bin/chage not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9718/fs/usr/bin/newgrp not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/967/fs/package/admin/s6-overlay-helpers-0.1.0.2/command/s6-overlay-suexec not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7237/fs/usr/bin/ssh-agent not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7237/fs/usr/lib/openssh/ssh-keysign not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7269/fs/usr/sbin/unix_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7269/fs/usr/bin/gpasswd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7269/fs/usr/bin/chage not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7269/fs/usr/bin/chsh not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7269/fs/usr/bin/mount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7269/fs/usr/bin/passwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7269/fs/usr/bin/umount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7269/fs/usr/bin/expiry not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7269/fs/usr/bin/chfn not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7269/fs/usr/bin/newgrp not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7269/fs/usr/bin/su not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2952/fs/usr/sbin/unix_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2952/fs/usr/bin/gpasswd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2952/fs/usr/bin/chage not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2952/fs/usr/bin/chsh not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2952/fs/usr/bin/mount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2952/fs/usr/bin/passwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2952/fs/usr/bin/umount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2952/fs/usr/bin/expiry not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2952/fs/usr/bin/chfn not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2952/fs/usr/bin/newgrp not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2952/fs/usr/bin/su not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5141/fs/bin/ping not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5141/fs/usr/sbin/mtr-packet not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/827/fs/usr/sbin/unix_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/827/fs/usr/bin/gpasswd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/827/fs/usr/bin/chage not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/827/fs/usr/bin/chsh not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/827/fs/usr/bin/newuidmap not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/827/fs/usr/bin/newgidmap not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/827/fs/usr/bin/passwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/827/fs/usr/bin/expiry not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/827/fs/usr/bin/chfn not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/827/fs/usr/bin/newgrp not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/827/fs/usr/bin/su not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3211/fs/usr/bin/ssh-agent not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3211/fs/usr/lib/openssh/ssh-keysign not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/973/fs/usr/libexec/dbus-daemon-launch-helper not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3618/fs/usr/bin/mount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3618/fs/usr/bin/umount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/281/fs/usr/sbin/unix_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/281/fs/usr/bin/gpasswd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/281/fs/usr/bin/chage not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/281/fs/usr/bin/chsh not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/281/fs/usr/bin/newuidmap not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/281/fs/usr/bin/newgidmap not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/281/fs/usr/bin/passwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/281/fs/usr/bin/expiry not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/281/fs/usr/bin/chfn not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/281/fs/usr/bin/newgrp not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/281/fs/usr/bin/su not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4392/fs/usr/sbin/unix_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4392/fs/usr/bin/gpasswd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4392/fs/usr/bin/chage not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4392/fs/usr/bin/chsh not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4392/fs/usr/bin/mount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4392/fs/usr/bin/passwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4392/fs/usr/bin/umount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4392/fs/usr/bin/expiry not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4392/fs/usr/bin/chfn not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4392/fs/usr/bin/newgrp not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4392/fs/usr/bin/su not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5969/fs/usr/bin/mount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5969/fs/usr/bin/umount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2977/fs/usr/bin/sudo not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3566/fs/usr/sbin/unix_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3566/fs/usr/bin/gpasswd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3566/fs/usr/bin/chage not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3566/fs/usr/bin/chsh not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3566/fs/usr/bin/newuidmap not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3566/fs/usr/bin/newgidmap not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3566/fs/usr/bin/passwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3566/fs/usr/bin/expiry not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3566/fs/usr/bin/chfn not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3566/fs/usr/bin/newgrp not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3566/fs/usr/bin/su not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6933/fs/usr/sbin/unix_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6933/fs/usr/bin/gpasswd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6933/fs/usr/bin/chage not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6933/fs/usr/bin/chsh not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6933/fs/usr/bin/mount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6933/fs/usr/bin/passwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6933/fs/usr/bin/umount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6933/fs/usr/bin/expiry not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6933/fs/usr/bin/chfn not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6933/fs/usr/bin/newgrp not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6933/fs/usr/bin/su not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/142/fs/sbin/unix_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/142/fs/bin/mount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/142/fs/bin/umount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/142/fs/bin/su not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/142/fs/usr/bin/gpasswd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/142/fs/usr/bin/chage not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/142/fs/usr/bin/chsh not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/142/fs/usr/bin/passwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/142/fs/usr/bin/expiry not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/142/fs/usr/bin/chfn not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/142/fs/usr/bin/newgrp not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/46/fs/sbin/mount.nfs not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/46/fs/usr/lib/qemu-bridge-helper not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/46/fs/usr/lib/dbus-1/dbus-daemon-launch-helper not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/11459/fs/package/admin/s6-overlay-helpers-0.1.2.2/command/s6-overlay-suexec not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4196/fs/usr/bin/gpasswd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4196/fs/usr/bin/chage not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4196/fs/usr/bin/chsh not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4196/fs/usr/bin/newuidmap not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4196/fs/usr/bin/newgidmap not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4196/fs/usr/bin/expiry not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4196/fs/usr/bin/chfn not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4196/fs/usr/bin/newgrp not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6038/fs/usr/bin/ssh-agent not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6038/fs/usr/lib/openssh/ssh-keysign not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/101/fs/sbin/mount.nfs not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/101/fs/usr/lib/qemu-bridge-helper not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/101/fs/usr/lib/dbus-1/dbus-daemon-launch-helper not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2934/fs/sbin/mount.nfs not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2934/fs/usr/lib/dbus-1/dbus-daemon-launch-helper not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3574/fs/usr/sbin/unix_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3574/fs/usr/bin/gpasswd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3574/fs/usr/bin/chage not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3574/fs/usr/bin/chsh not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3574/fs/usr/bin/newuidmap not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3574/fs/usr/bin/newgidmap not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3574/fs/usr/bin/passwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3574/fs/usr/bin/expiry not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3574/fs/usr/bin/chfn not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3574/fs/usr/bin/newgrp not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3574/fs/usr/bin/su not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7223/fs/usr/bin/ssh-agent not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7223/fs/usr/lib/openssh/ssh-keysign not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7106/fs/usr/sbin/pam_extrausers_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7106/fs/usr/sbin/unix_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7106/fs/usr/bin/gpasswd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7106/fs/usr/bin/chage not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7106/fs/usr/bin/chsh not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7106/fs/usr/bin/mount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7106/fs/usr/bin/passwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7106/fs/usr/bin/umount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7106/fs/usr/bin/expiry not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7106/fs/usr/bin/chfn not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7106/fs/usr/bin/newgrp not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7106/fs/usr/bin/su not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9513/fs/usr/sbin/unix_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9513/fs/usr/bin/gpasswd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9513/fs/usr/bin/chage not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9513/fs/usr/bin/chsh not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9513/fs/usr/bin/mount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9513/fs/usr/bin/passwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9513/fs/usr/bin/umount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9513/fs/usr/bin/expiry not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9513/fs/usr/bin/chfn not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9513/fs/usr/bin/newgrp not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9513/fs/usr/bin/su not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3223/fs/usr/bin/ssh-agent not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3223/fs/usr/lib/openssh/ssh-keysign not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9918/fs/usr/sbin/unix_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9918/fs/usr/bin/gpasswd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9918/fs/usr/bin/chage not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9918/fs/usr/bin/chsh not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9918/fs/usr/bin/mount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9918/fs/usr/bin/passwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9918/fs/usr/bin/umount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9918/fs/usr/bin/expiry not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9918/fs/usr/bin/chfn not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9918/fs/usr/bin/newgrp not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9918/fs/usr/bin/su not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/116/fs/usr/bin/sudo not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5136/fs/usr/sbin/pam_extrausers_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5136/fs/usr/sbin/unix_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5136/fs/usr/bin/gpasswd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5136/fs/usr/bin/chage not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5136/fs/usr/bin/chsh not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5136/fs/usr/bin/mount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5136/fs/usr/bin/passwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5136/fs/usr/bin/umount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5136/fs/usr/bin/expiry not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5136/fs/usr/bin/chfn not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5136/fs/usr/bin/newgrp not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5136/fs/usr/bin/su not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/838/fs/sbin/unix_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/838/fs/bin/mount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/838/fs/bin/umount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/838/fs/bin/su not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/838/fs/usr/bin/gpasswd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/838/fs/usr/bin/chage not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/838/fs/usr/bin/chsh not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/838/fs/usr/bin/passwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/838/fs/usr/bin/expiry not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/838/fs/usr/bin/chfn not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/838/fs/usr/bin/newgrp not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5145/fs/usr/sbin/unix_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3600/fs/usr/bin/sudo not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/845/fs/usr/bin/ssh-agent not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/845/fs/usr/lib/openssh/ssh-keysign not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/845/fs/usr/lib/dbus-1.0/dbus-daemon-launch-helper not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4361/fs/usr/sbin/pam_extrausers_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4361/fs/usr/sbin/unix_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4361/fs/usr/bin/gpasswd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4361/fs/usr/bin/chage not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4361/fs/usr/bin/chsh not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4361/fs/usr/bin/mount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4361/fs/usr/bin/passwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4361/fs/usr/bin/umount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4361/fs/usr/bin/expiry not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4361/fs/usr/bin/chfn not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4361/fs/usr/bin/newgrp not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4361/fs/usr/bin/su not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9614/fs/usr/bin/ssh-agent not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9614/fs/usr/lib/openssh/ssh-keysign not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/12/fs/sbin/unix2_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/12/fs/sbin/unix_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/12/fs/usr/bin/gpasswd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/12/fs/usr/bin/chage not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/12/fs/usr/bin/chsh not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/12/fs/usr/bin/newuidmap not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/12/fs/usr/bin/newgidmap not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/12/fs/usr/bin/mount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/12/fs/usr/bin/passwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/12/fs/usr/bin/write not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/12/fs/usr/bin/umount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/12/fs/usr/bin/expiry not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/12/fs/usr/bin/chfn not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/12/fs/usr/bin/newgrp not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/12/fs/usr/bin/su not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/12/fs/usr/bin/wall not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/12/fs/usr/lib/utempter/utempter not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/280/fs/usr/bin/ksu not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/11461/fs/usr/libexec/dbus-daemon-launch-helper not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/636/fs/sbin/unix2_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/636/fs/sbin/unix_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/636/fs/usr/bin/gpasswd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/636/fs/usr/bin/chage not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/636/fs/usr/bin/chsh not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/636/fs/usr/bin/newuidmap not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/636/fs/usr/bin/newgidmap not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/636/fs/usr/bin/mount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/636/fs/usr/bin/passwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/636/fs/usr/bin/write not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/636/fs/usr/bin/umount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/636/fs/usr/bin/expiry not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/636/fs/usr/bin/chfn not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/636/fs/usr/bin/newgrp not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/636/fs/usr/bin/su not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/636/fs/usr/bin/wall not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/636/fs/usr/lib/utempter/utempter not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9719/fs/usr/bin/gpasswd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9719/fs/usr/bin/chage not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9719/fs/usr/bin/newgrp not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/644/fs/usr/sbin/pam_extrausers_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/644/fs/usr/sbin/unix_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/644/fs/usr/bin/gpasswd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/644/fs/usr/bin/chage not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/644/fs/usr/bin/chsh not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/644/fs/usr/bin/mount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/644/fs/usr/bin/passwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/644/fs/usr/bin/umount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/644/fs/usr/bin/expiry not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/644/fs/usr/bin/chfn not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/644/fs/usr/bin/newgrp not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/644/fs/usr/bin/ssh-agent not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/644/fs/usr/bin/su not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/644/fs/usr/lib/openssh/ssh-keysign not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2967/fs/usr/sbin/unix_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2967/fs/usr/bin/gpasswd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2967/fs/usr/bin/chage not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2967/fs/usr/bin/chsh not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2967/fs/usr/bin/mount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2967/fs/usr/bin/passwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2967/fs/usr/bin/umount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2967/fs/usr/bin/expiry not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2967/fs/usr/bin/chfn not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2967/fs/usr/bin/newgrp not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2967/fs/usr/bin/su not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9745/fs/usr/bin/ksu not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/262/fs/usr/sbin/unix_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/262/fs/usr/bin/gpasswd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/262/fs/usr/bin/chage not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/262/fs/usr/bin/chsh not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/262/fs/usr/bin/mount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/262/fs/usr/bin/passwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/262/fs/usr/bin/umount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/262/fs/usr/bin/expiry not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/262/fs/usr/bin/chfn not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/262/fs/usr/bin/newgrp not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/262/fs/usr/bin/su not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7204/fs/usr/bin/ssh-agent not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7204/fs/usr/lib/openssh/ssh-keysign not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7117/fs/usr/sbin/unix_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7117/fs/usr/bin/gpasswd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7117/fs/usr/bin/chage not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7117/fs/usr/bin/chsh not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7117/fs/usr/bin/mount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7117/fs/usr/bin/passwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7117/fs/usr/bin/umount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7117/fs/usr/bin/expiry not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7117/fs/usr/bin/chfn not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7117/fs/usr/bin/newgrp not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7117/fs/usr/bin/su not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5605/fs/usr/sbin/unix_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5605/fs/usr/bin/gpasswd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5605/fs/usr/bin/chage not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5605/fs/usr/bin/chsh not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5605/fs/usr/bin/mount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5605/fs/usr/bin/passwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5605/fs/usr/bin/umount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5605/fs/usr/bin/expiry not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5605/fs/usr/bin/chfn not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5605/fs/usr/bin/newgrp not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5605/fs/usr/bin/su not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7120/fs/usr/bin/ssh-agent not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7120/fs/usr/lib/openssh/ssh-keysign not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5968/fs/usr/sbin/unix_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5968/fs/usr/bin/gpasswd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5968/fs/usr/bin/chage not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5968/fs/usr/bin/chsh not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5968/fs/usr/bin/newuidmap not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5968/fs/usr/bin/newgidmap not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5968/fs/usr/bin/passwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5968/fs/usr/bin/expiry not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5968/fs/usr/bin/chfn not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5968/fs/usr/bin/newgrp not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5968/fs/usr/bin/su not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/8421/fs/usr/sbin/unix_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/8421/fs/usr/bin/gpasswd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/8421/fs/usr/bin/chage not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/8421/fs/usr/bin/chsh not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/8421/fs/usr/bin/mount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/8421/fs/usr/bin/passwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/8421/fs/usr/bin/umount not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/8421/fs/usr/bin/expiry not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/8421/fs/usr/bin/chfn not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/8421/fs/usr/bin/newgrp not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/8421/fs/usr/bin/su not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4362/fs/usr/bin/sudo not found
Warning: /usr/sbin/pam_extrausers_chkpwd not found
Warning: /usr/sbin/unix_chkpwd not found
Warning: /usr/sbin/mount.nfs not found
Warning: /usr/sbin/mount.cifs not found
Warning: /usr/bin/crontab not found
Warning: /usr/bin/gpasswd not found
Warning: /usr/bin/chage not found
Warning: /usr/bin/fusermount3 not found
Warning: /usr/bin/chsh not found
Warning: /usr/bin/sudo not found
Warning: /usr/bin/mount not found
Warning: /usr/bin/passwd not found
Warning: /usr/bin/umount not found
Warning: /usr/bin/expiry not found
Warning: /usr/bin/chfn not found
Warning: /usr/bin/newgrp not found
Warning: /usr/bin/pkexec not found
Warning: /usr/bin/ssh-agent not found
Warning: /usr/bin/su not found
Warning: /usr/lib/openssh/ssh-keysign not found
Warning: /usr/lib/x86_64-linux-gnu/utempter/utempter not found
Warning: /usr/lib/dbus-1.0/dbus-daemon-launch-helper not found
Warning: /usr/libexec/polkit-agent-helper-1 not found
Warning: /snap/core20/2922/usr/bin/chage not found
Warning: /snap/core20/2922/usr/bin/chfn not found
Warning: /snap/core20/2922/usr/bin/chsh not found
Warning: /snap/core20/2922/usr/bin/expiry not found
Warning: /snap/core20/2922/usr/bin/gpasswd not found
Warning: /snap/core20/2922/usr/bin/mount not found
Warning: /snap/core20/2922/usr/bin/newgrp not found
Warning: /snap/core20/2922/usr/bin/passwd not found
Warning: /snap/core20/2922/usr/bin/ssh-agent not found
Warning: /snap/core20/2922/usr/bin/su not found
Warning: /snap/core20/2922/usr/bin/sudo not found
Warning: /snap/core20/2922/usr/bin/umount not found
Warning: /snap/core20/2922/usr/lib/dbus-1.0/dbus-daemon-launch-helper not found
Warning: /snap/core20/2922/usr/lib/openssh/ssh-keysign not found
Warning: /snap/core20/2922/usr/sbin/pam_extrausers_chkpwd not found
Warning: /snap/core20/2922/usr/sbin/unix_chkpwd not found
Warning: /snap/core20/3015/usr/bin/chage not found
Warning: /snap/core20/3015/usr/bin/chfn not found
Warning: /snap/core20/3015/usr/bin/chsh not found
Warning: /snap/core20/3015/usr/bin/expiry not found
Warning: /snap/core20/3015/usr/bin/gpasswd not found
Warning: /snap/core20/3015/usr/bin/mount not found
Warning: /snap/core20/3015/usr/bin/newgrp not found
Warning: /snap/core20/3015/usr/bin/passwd not found
Warning: /snap/core20/3015/usr/bin/ssh-agent not found
Warning: /snap/core20/3015/usr/bin/su not found
Warning: /snap/core20/3015/usr/bin/sudo not found
Warning: /snap/core20/3015/usr/bin/umount not found
Warning: /snap/core20/3015/usr/lib/dbus-1.0/dbus-daemon-launch-helper not found
Warning: /snap/core20/3015/usr/lib/openssh/ssh-keysign not found
Warning: /snap/core20/3015/usr/sbin/pam_extrausers_chkpwd not found
Warning: /snap/core20/3015/usr/sbin/unix_chkpwd not found
Warning: /snap/core22/3129/usr/bin/chage not found
Warning: /snap/core22/3129/usr/bin/chfn not found
Warning: /snap/core22/3129/usr/bin/chsh not found
Warning: /snap/core22/3129/usr/bin/expiry not found
Warning: /snap/core22/3129/usr/bin/gpasswd not found
Warning: /snap/core22/3129/usr/bin/mount not found
Warning: /snap/core22/3129/usr/bin/newgrp not found
Warning: /snap/core22/3129/usr/bin/passwd not found
Warning: /snap/core22/3129/usr/bin/ssh-agent not found
Warning: /snap/core22/3129/usr/bin/su not found
Warning: /snap/core22/3129/usr/bin/sudo not found
Warning: /snap/core22/3129/usr/bin/umount not found
Warning: /snap/core22/3129/usr/lib/dbus-1.0/dbus-daemon-launch-helper not found
Warning: /snap/core22/3129/usr/lib/openssh/ssh-keysign not found
Warning: /snap/core22/3129/usr/libexec/polkit-agent-helper-1 not found
Warning: /snap/core22/3129/usr/sbin/pam_extrausers_chkpwd not found
Warning: /snap/core22/3129/usr/sbin/unix_chkpwd not found
Warning: /snap/core22/3177/usr/bin/chage not found
Warning: /snap/core22/3177/usr/bin/chfn not found
Warning: /snap/core22/3177/usr/bin/chsh not found
Warning: /snap/core22/3177/usr/bin/expiry not found
Warning: /snap/core22/3177/usr/bin/gpasswd not found
Warning: /snap/core22/3177/usr/bin/mount not found
Warning: /snap/core22/3177/usr/bin/newgrp not found
Warning: /snap/core22/3177/usr/bin/passwd not found
Warning: /snap/core22/3177/usr/bin/ssh-agent not found
Warning: /snap/core22/3177/usr/bin/su not found
Warning: /snap/core22/3177/usr/bin/sudo not found
Warning: /snap/core22/3177/usr/bin/umount not found
Warning: /snap/core22/3177/usr/lib/dbus-1.0/dbus-daemon-launch-helper not found
Warning: /snap/core22/3177/usr/lib/openssh/ssh-keysign not found
Warning: /snap/core22/3177/usr/libexec/polkit-agent-helper-1 not found
Warning: /snap/core22/3177/usr/sbin/pam_extrausers_chkpwd not found
Warning: /snap/core22/3177/usr/sbin/unix_chkpwd not found
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3617/fs/usr/sbin/unix_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3617/fs/usr/bin/gpasswd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3617/fs/usr/bin/chage not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3617/fs/usr/bin/chsh not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3617/fs/usr/bin/newuidmap not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3617/fs/usr/bin/newgidmap not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3617/fs/usr/bin/passwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3617/fs/usr/bin/expiry not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3617/fs/usr/bin/chfn not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3617/fs/usr/bin/newgrp not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3617/fs/usr/bin/su not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6037/fs/usr/sbin/unix_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6037/fs/usr/bin/gpasswd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6037/fs/usr/bin/chage not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6037/fs/usr/bin/chsh not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6037/fs/usr/bin/mount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6037/fs/usr/bin/passwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6037/fs/usr/bin/umount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6037/fs/usr/bin/expiry not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6037/fs/usr/bin/chfn not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6037/fs/usr/bin/newgrp not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6037/fs/usr/bin/su not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4008/fs/usr/sbin/unix_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4008/fs/usr/bin/gpasswd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4008/fs/usr/bin/chage not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4008/fs/usr/bin/chsh not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4008/fs/usr/bin/mount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4008/fs/usr/bin/passwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4008/fs/usr/bin/umount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4008/fs/usr/bin/expiry not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4008/fs/usr/bin/chfn not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4008/fs/usr/bin/newgrp not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4008/fs/usr/bin/su not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9618/fs/package/admin/s6-overlay-helpers-0.1.2.2/command/s6-overlay-suexec not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/643/fs/usr/sbin/pam_extrausers_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/643/fs/usr/sbin/unix_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/643/fs/usr/bin/gpasswd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/643/fs/usr/bin/chage not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/643/fs/usr/bin/chsh not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/643/fs/usr/bin/mount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/643/fs/usr/bin/passwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/643/fs/usr/bin/umount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/643/fs/usr/bin/expiry not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/643/fs/usr/bin/chfn not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/643/fs/usr/bin/newgrp not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/643/fs/usr/bin/su not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7203/fs/usr/sbin/unix_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7203/fs/usr/bin/gpasswd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7203/fs/usr/bin/chage not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7203/fs/usr/bin/chsh not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7203/fs/usr/bin/mount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7203/fs/usr/bin/passwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7203/fs/usr/bin/umount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7203/fs/usr/bin/expiry not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7203/fs/usr/bin/chfn not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7203/fs/usr/bin/newgrp not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7203/fs/usr/bin/su not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7221/fs/usr/sbin/unix_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7221/fs/usr/bin/gpasswd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7221/fs/usr/bin/chage not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7221/fs/usr/bin/chsh not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7221/fs/usr/bin/mount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7221/fs/usr/bin/passwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7221/fs/usr/bin/umount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7221/fs/usr/bin/expiry not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7221/fs/usr/bin/chfn not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7221/fs/usr/bin/newgrp not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7221/fs/usr/bin/su not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/39/fs/sbin/mount.nfs not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/39/fs/usr/lib/dbus-1/dbus-daemon-launch-helper not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9672/fs/usr/bin/ssh-agent not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9672/fs/usr/lib/openssh/ssh-keysign not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9718/fs/usr/bin/gpasswd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9718/fs/usr/bin/chage not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9718/fs/usr/bin/newgrp not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/967/fs/package/admin/s6-overlay-helpers-0.1.0.2/command/s6-overlay-suexec not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7237/fs/usr/bin/ssh-agent not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7237/fs/usr/lib/openssh/ssh-keysign not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7269/fs/usr/sbin/unix_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7269/fs/usr/bin/gpasswd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7269/fs/usr/bin/chage not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7269/fs/usr/bin/chsh not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7269/fs/usr/bin/mount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7269/fs/usr/bin/passwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7269/fs/usr/bin/umount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7269/fs/usr/bin/expiry not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7269/fs/usr/bin/chfn not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7269/fs/usr/bin/newgrp not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7269/fs/usr/bin/su not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2952/fs/usr/sbin/unix_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2952/fs/usr/bin/gpasswd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2952/fs/usr/bin/chage not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2952/fs/usr/bin/chsh not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2952/fs/usr/bin/mount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2952/fs/usr/bin/passwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2952/fs/usr/bin/umount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2952/fs/usr/bin/expiry not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2952/fs/usr/bin/chfn not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2952/fs/usr/bin/newgrp not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2952/fs/usr/bin/su not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5141/fs/bin/ping not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5141/fs/usr/sbin/mtr-packet not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/827/fs/usr/sbin/unix_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/827/fs/usr/bin/gpasswd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/827/fs/usr/bin/chage not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/827/fs/usr/bin/chsh not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/827/fs/usr/bin/newuidmap not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/827/fs/usr/bin/newgidmap not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/827/fs/usr/bin/passwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/827/fs/usr/bin/expiry not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/827/fs/usr/bin/chfn not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/827/fs/usr/bin/newgrp not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/827/fs/usr/bin/su not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3211/fs/usr/bin/ssh-agent not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3211/fs/usr/lib/openssh/ssh-keysign not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/973/fs/usr/libexec/dbus-daemon-launch-helper not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3618/fs/usr/bin/mount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3618/fs/usr/bin/umount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/281/fs/usr/sbin/unix_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/281/fs/usr/bin/gpasswd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/281/fs/usr/bin/chage not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/281/fs/usr/bin/chsh not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/281/fs/usr/bin/newuidmap not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/281/fs/usr/bin/newgidmap not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/281/fs/usr/bin/passwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/281/fs/usr/bin/expiry not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/281/fs/usr/bin/chfn not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/281/fs/usr/bin/newgrp not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/281/fs/usr/bin/su not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4392/fs/usr/sbin/unix_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4392/fs/usr/bin/gpasswd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4392/fs/usr/bin/chage not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4392/fs/usr/bin/chsh not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4392/fs/usr/bin/mount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4392/fs/usr/bin/passwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4392/fs/usr/bin/umount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4392/fs/usr/bin/expiry not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4392/fs/usr/bin/chfn not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4392/fs/usr/bin/newgrp not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4392/fs/usr/bin/su not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5969/fs/usr/bin/mount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5969/fs/usr/bin/umount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2977/fs/usr/bin/sudo not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3566/fs/usr/sbin/unix_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3566/fs/usr/bin/gpasswd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3566/fs/usr/bin/chage not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3566/fs/usr/bin/chsh not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3566/fs/usr/bin/newuidmap not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3566/fs/usr/bin/newgidmap not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3566/fs/usr/bin/passwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3566/fs/usr/bin/expiry not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3566/fs/usr/bin/chfn not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3566/fs/usr/bin/newgrp not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3566/fs/usr/bin/su not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6933/fs/usr/sbin/unix_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6933/fs/usr/bin/gpasswd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6933/fs/usr/bin/chage not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6933/fs/usr/bin/chsh not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6933/fs/usr/bin/mount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6933/fs/usr/bin/passwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6933/fs/usr/bin/umount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6933/fs/usr/bin/expiry not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6933/fs/usr/bin/chfn not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6933/fs/usr/bin/newgrp not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6933/fs/usr/bin/su not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/142/fs/sbin/unix_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/142/fs/bin/mount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/142/fs/bin/umount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/142/fs/bin/su not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/142/fs/usr/bin/gpasswd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/142/fs/usr/bin/chage not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/142/fs/usr/bin/chsh not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/142/fs/usr/bin/passwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/142/fs/usr/bin/expiry not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/142/fs/usr/bin/chfn not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/142/fs/usr/bin/newgrp not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/46/fs/sbin/mount.nfs not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/46/fs/usr/lib/qemu-bridge-helper not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/46/fs/usr/lib/dbus-1/dbus-daemon-launch-helper not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/11459/fs/package/admin/s6-overlay-helpers-0.1.2.2/command/s6-overlay-suexec not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4196/fs/usr/bin/gpasswd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4196/fs/usr/bin/chage not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4196/fs/usr/bin/chsh not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4196/fs/usr/bin/newuidmap not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4196/fs/usr/bin/newgidmap not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4196/fs/usr/bin/expiry not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4196/fs/usr/bin/chfn not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4196/fs/usr/bin/newgrp not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6038/fs/usr/bin/ssh-agent not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/6038/fs/usr/lib/openssh/ssh-keysign not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/101/fs/sbin/mount.nfs not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/101/fs/usr/lib/qemu-bridge-helper not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/101/fs/usr/lib/dbus-1/dbus-daemon-launch-helper not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2934/fs/sbin/mount.nfs not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2934/fs/usr/lib/dbus-1/dbus-daemon-launch-helper not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3574/fs/usr/sbin/unix_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3574/fs/usr/bin/gpasswd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3574/fs/usr/bin/chage not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3574/fs/usr/bin/chsh not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3574/fs/usr/bin/newuidmap not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3574/fs/usr/bin/newgidmap not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3574/fs/usr/bin/passwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3574/fs/usr/bin/expiry not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3574/fs/usr/bin/chfn not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3574/fs/usr/bin/newgrp not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3574/fs/usr/bin/su not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7223/fs/usr/bin/ssh-agent not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7223/fs/usr/lib/openssh/ssh-keysign not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7106/fs/usr/sbin/pam_extrausers_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7106/fs/usr/sbin/unix_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7106/fs/usr/bin/gpasswd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7106/fs/usr/bin/chage not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7106/fs/usr/bin/chsh not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7106/fs/usr/bin/mount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7106/fs/usr/bin/passwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7106/fs/usr/bin/umount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7106/fs/usr/bin/expiry not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7106/fs/usr/bin/chfn not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7106/fs/usr/bin/newgrp not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7106/fs/usr/bin/su not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9513/fs/usr/sbin/unix_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9513/fs/usr/bin/gpasswd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9513/fs/usr/bin/chage not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9513/fs/usr/bin/chsh not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9513/fs/usr/bin/mount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9513/fs/usr/bin/passwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9513/fs/usr/bin/umount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9513/fs/usr/bin/expiry not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9513/fs/usr/bin/chfn not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9513/fs/usr/bin/newgrp not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9513/fs/usr/bin/su not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3223/fs/usr/bin/ssh-agent not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3223/fs/usr/lib/openssh/ssh-keysign not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9918/fs/usr/sbin/unix_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9918/fs/usr/bin/gpasswd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9918/fs/usr/bin/chage not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9918/fs/usr/bin/chsh not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9918/fs/usr/bin/mount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9918/fs/usr/bin/passwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9918/fs/usr/bin/umount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9918/fs/usr/bin/expiry not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9918/fs/usr/bin/chfn not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9918/fs/usr/bin/newgrp not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9918/fs/usr/bin/su not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/116/fs/usr/bin/sudo not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5136/fs/usr/sbin/pam_extrausers_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5136/fs/usr/sbin/unix_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5136/fs/usr/bin/gpasswd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5136/fs/usr/bin/chage not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5136/fs/usr/bin/chsh not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5136/fs/usr/bin/mount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5136/fs/usr/bin/passwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5136/fs/usr/bin/umount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5136/fs/usr/bin/expiry not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5136/fs/usr/bin/chfn not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5136/fs/usr/bin/newgrp not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5136/fs/usr/bin/su not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/838/fs/sbin/unix_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/838/fs/bin/mount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/838/fs/bin/umount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/838/fs/bin/su not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/838/fs/usr/bin/gpasswd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/838/fs/usr/bin/chage not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/838/fs/usr/bin/chsh not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/838/fs/usr/bin/passwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/838/fs/usr/bin/expiry not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/838/fs/usr/bin/chfn not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/838/fs/usr/bin/newgrp not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5145/fs/usr/sbin/unix_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/3600/fs/usr/bin/sudo not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/845/fs/usr/bin/ssh-agent not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/845/fs/usr/lib/openssh/ssh-keysign not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/845/fs/usr/lib/dbus-1.0/dbus-daemon-launch-helper not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4361/fs/usr/sbin/pam_extrausers_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4361/fs/usr/sbin/unix_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4361/fs/usr/bin/gpasswd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4361/fs/usr/bin/chage not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4361/fs/usr/bin/chsh not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4361/fs/usr/bin/mount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4361/fs/usr/bin/passwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4361/fs/usr/bin/umount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4361/fs/usr/bin/expiry not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4361/fs/usr/bin/chfn not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4361/fs/usr/bin/newgrp not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4361/fs/usr/bin/su not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9614/fs/usr/bin/ssh-agent not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9614/fs/usr/lib/openssh/ssh-keysign not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/12/fs/sbin/unix2_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/12/fs/sbin/unix_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/12/fs/usr/bin/gpasswd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/12/fs/usr/bin/chage not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/12/fs/usr/bin/chsh not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/12/fs/usr/bin/newuidmap not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/12/fs/usr/bin/newgidmap not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/12/fs/usr/bin/mount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/12/fs/usr/bin/passwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/12/fs/usr/bin/write not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/12/fs/usr/bin/umount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/12/fs/usr/bin/expiry not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/12/fs/usr/bin/chfn not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/12/fs/usr/bin/newgrp not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/12/fs/usr/bin/su not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/12/fs/usr/bin/wall not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/12/fs/usr/lib/utempter/utempter not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/280/fs/usr/bin/ksu not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/11461/fs/usr/libexec/dbus-daemon-launch-helper not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/636/fs/sbin/unix2_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/636/fs/sbin/unix_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/636/fs/usr/bin/gpasswd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/636/fs/usr/bin/chage not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/636/fs/usr/bin/chsh not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/636/fs/usr/bin/newuidmap not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/636/fs/usr/bin/newgidmap not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/636/fs/usr/bin/mount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/636/fs/usr/bin/passwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/636/fs/usr/bin/write not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/636/fs/usr/bin/umount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/636/fs/usr/bin/expiry not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/636/fs/usr/bin/chfn not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/636/fs/usr/bin/newgrp not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/636/fs/usr/bin/su not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/636/fs/usr/bin/wall not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/636/fs/usr/lib/utempter/utempter not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9719/fs/usr/bin/gpasswd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9719/fs/usr/bin/chage not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9719/fs/usr/bin/newgrp not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/644/fs/usr/sbin/pam_extrausers_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/644/fs/usr/sbin/unix_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/644/fs/usr/bin/gpasswd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/644/fs/usr/bin/chage not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/644/fs/usr/bin/chsh not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/644/fs/usr/bin/mount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/644/fs/usr/bin/passwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/644/fs/usr/bin/umount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/644/fs/usr/bin/expiry not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/644/fs/usr/bin/chfn not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/644/fs/usr/bin/newgrp not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/644/fs/usr/bin/ssh-agent not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/644/fs/usr/bin/su not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/644/fs/usr/lib/openssh/ssh-keysign not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2967/fs/usr/sbin/unix_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2967/fs/usr/bin/gpasswd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2967/fs/usr/bin/chage not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2967/fs/usr/bin/chsh not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2967/fs/usr/bin/mount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2967/fs/usr/bin/passwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2967/fs/usr/bin/umount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2967/fs/usr/bin/expiry not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2967/fs/usr/bin/chfn not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2967/fs/usr/bin/newgrp not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/2967/fs/usr/bin/su not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/9745/fs/usr/bin/ksu not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/262/fs/usr/sbin/unix_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/262/fs/usr/bin/gpasswd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/262/fs/usr/bin/chage not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/262/fs/usr/bin/chsh not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/262/fs/usr/bin/mount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/262/fs/usr/bin/passwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/262/fs/usr/bin/umount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/262/fs/usr/bin/expiry not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/262/fs/usr/bin/chfn not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/262/fs/usr/bin/newgrp not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/262/fs/usr/bin/su not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7204/fs/usr/bin/ssh-agent not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7204/fs/usr/lib/openssh/ssh-keysign not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7117/fs/usr/sbin/unix_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7117/fs/usr/bin/gpasswd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7117/fs/usr/bin/chage not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7117/fs/usr/bin/chsh not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7117/fs/usr/bin/mount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7117/fs/usr/bin/passwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7117/fs/usr/bin/umount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7117/fs/usr/bin/expiry not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7117/fs/usr/bin/chfn not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7117/fs/usr/bin/newgrp not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7117/fs/usr/bin/su not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5605/fs/usr/sbin/unix_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5605/fs/usr/bin/gpasswd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5605/fs/usr/bin/chage not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5605/fs/usr/bin/chsh not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5605/fs/usr/bin/mount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5605/fs/usr/bin/passwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5605/fs/usr/bin/umount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5605/fs/usr/bin/expiry not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5605/fs/usr/bin/chfn not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5605/fs/usr/bin/newgrp not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5605/fs/usr/bin/su not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7120/fs/usr/bin/ssh-agent not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/7120/fs/usr/lib/openssh/ssh-keysign not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5968/fs/usr/sbin/unix_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5968/fs/usr/bin/gpasswd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5968/fs/usr/bin/chage not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5968/fs/usr/bin/chsh not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5968/fs/usr/bin/newuidmap not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5968/fs/usr/bin/newgidmap not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5968/fs/usr/bin/passwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5968/fs/usr/bin/expiry not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5968/fs/usr/bin/chfn not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5968/fs/usr/bin/newgrp not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/5968/fs/usr/bin/su not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/8421/fs/usr/sbin/unix_chkpwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/8421/fs/usr/bin/gpasswd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/8421/fs/usr/bin/chage not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/8421/fs/usr/bin/chsh not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/8421/fs/usr/bin/mount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/8421/fs/usr/bin/passwd not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/8421/fs/usr/bin/umount not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/8421/fs/usr/bin/expiry not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/8421/fs/usr/bin/chfn not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/8421/fs/usr/bin/newgrp not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/8421/fs/usr/bin/su not found in running
Warning: /var/lib/rancher/k3s/agent/containerd/io.containerd.snapshotter.v1.overlayfs/snapshots/4362/fs/usr/bin/sudo not found in running
Warning: /usr/sbin/pam_extrausers_chkpwd not found in running
Warning: /usr/sbin/unix_chkpwd not found in running
Warning: /usr/sbin/mount.nfs not found in running
Warning: /usr/sbin/mount.cifs not found in running
Warning: /usr/bin/crontab not found in running
Warning: /usr/bin/gpasswd not found in running
Warning: /usr/bin/chage not found in running
Warning: /usr/bin/fusermount3 not found in running
Warning: /usr/bin/chsh not found in running
Warning: /usr/bin/sudo not found in running
Warning: /usr/bin/mount not found in running
Warning: /usr/bin/passwd not found in running
Warning: /usr/bin/umount not found in running
Warning: /usr/bin/expiry not found in running
Warning: /usr/bin/chfn not found in running
Warning: /usr/bin/newgrp not found in running
Warning: /usr/bin/pkexec not found in running
Warning: /usr/bin/ssh-agent not found in running
Warning: /usr/bin/su not found in running
Warning: /usr/lib/openssh/ssh-keysign not found in running
Warning: /usr/lib/x86_64-linux-gnu/utempter/utempter not found in running
Warning: /usr/lib/dbus-1.0/dbus-daemon-launch-helper not found in running
Warning: /usr/libexec/polkit-agent-helper-1 not found in running
Warning: /snap/core20/2922/usr/bin/chage not found in running
Warning: /snap/core20/2922/usr/bin/chfn not found in running
Warning: /snap/core20/2922/usr/bin/chsh not found in running
Warning: /snap/core20/2922/usr/bin/expiry not found in running
Warning: /snap/core20/2922/usr/bin/gpasswd not found in running
Warning: /snap/core20/2922/usr/bin/mount not found in running
Warning: /snap/core20/2922/usr/bin/newgrp not found in running
Warning: /snap/core20/2922/usr/bin/passwd not found in running
Warning: /snap/core20/2922/usr/bin/ssh-agent not found in running
Warning: /snap/core20/2922/usr/bin/su not found in running
Warning: /snap/core20/2922/usr/bin/sudo not found in running
Warning: /snap/core20/2922/usr/bin/umount not found in running
Warning: /snap/core20/2922/usr/lib/dbus-1.0/dbus-daemon-launch-helper not found in running
Warning: /snap/core20/2922/usr/lib/openssh/ssh-keysign not found in running
Warning: /snap/core20/2922/usr/sbin/pam_extrausers_chkpwd not found in running
Warning: /snap/core20/2922/usr/sbin/unix_chkpwd not found in running
Warning: /snap/core20/3015/usr/bin/chage not found in running
Warning: /snap/core20/3015/usr/bin/chfn not found in running
Warning: /snap/core20/3015/usr/bin/chsh not found in running
Warning: /snap/core20/3015/usr/bin/expiry not found in running
Warning: /snap/core20/3015/usr/bin/gpasswd not found in running
Warning: /snap/core20/3015/usr/bin/mount not found in running
Warning: /snap/core20/3015/usr/bin/newgrp not found in running
Warning: /snap/core20/3015/usr/bin/passwd not found in running
Warning: /snap/core20/3015/usr/bin/ssh-agent not found in running
Warning: /snap/core20/3015/usr/bin/su not found in running
Warning: /snap/core20/3015/usr/bin/sudo not found in running
Warning: /snap/core20/3015/usr/bin/umount not found in running
Warning: /snap/core20/3015/usr/lib/dbus-1.0/dbus-daemon-launch-helper not found in running
Warning: /snap/core20/3015/usr/lib/openssh/ssh-keysign not found in running
Warning: /snap/core20/3015/usr/sbin/pam_extrausers_chkpwd not found in running
Warning: /snap/core20/3015/usr/sbin/unix_chkpwd not found in running
Warning: /snap/core22/3129/usr/bin/chage not found in running
Warning: /snap/core22/3129/usr/bin/chfn not found in running
Warning: /snap/core22/3129/usr/bin/chsh not found in running
Warning: /snap/core22/3129/usr/bin/expiry not found in running
Warning: /snap/core22/3129/usr/bin/gpasswd not found in running
Warning: /snap/core22/3129/usr/bin/mount not found in running
Warning: /snap/core22/3129/usr/bin/newgrp not found in running
Warning: /snap/core22/3129/usr/bin/passwd not found in running
Warning: /snap/core22/3129/usr/bin/ssh-agent not found in running
Warning: /snap/core22/3129/usr/bin/su not found in running
Warning: /snap/core22/3129/usr/bin/sudo not found in running
Warning: /snap/core22/3129/usr/bin/umount not found in running
Warning: /snap/core22/3129/usr/lib/dbus-1.0/dbus-daemon-launch-helper not found in running
Warning: /snap/core22/3129/usr/lib/openssh/ssh-keysign not found in running
Warning: /snap/core22/3129/usr/libexec/polkit-agent-helper-1 not found in running
Warning: /snap/core22/3129/usr/sbin/pam_extrausers_chkpwd not found in running
Warning: /snap/core22/3129/usr/sbin/unix_chkpwd not found in running
Warning: /snap/core22/3177/usr/bin/chage not found in running
Warning: /snap/core22/3177/usr/bin/chfn not found in running
Warning: /snap/core22/3177/usr/bin/chsh not found in running
Warning: /snap/core22/3177/usr/bin/expiry not found in running
Warning: /snap/core22/3177/usr/bin/gpasswd not found in running
Warning: /snap/core22/3177/usr/bin/mount not found in running
Warning: /snap/core22/3177/usr/bin/newgrp not found in running
Warning: /snap/core22/3177/usr/bin/passwd not found in running
Warning: /snap/core22/3177/usr/bin/ssh-agent not found in running
Warning: /snap/core22/3177/usr/bin/su not found in running
Warning: /snap/core22/3177/usr/bin/sudo not found in running
Warning: /snap/core22/3177/usr/bin/umount not found in running
Warning: /snap/core22/3177/usr/lib/dbus-1.0/dbus-daemon-launch-helper not found in running
Warning: /snap/core22/3177/usr/lib/openssh/ssh-keysign not found in running
Warning: /snap/core22/3177/usr/libexec/polkit-agent-helper-1 not found in running
Warning: /snap/core22/3177/usr/sbin/pam_extrausers_chkpwd not found in running
Warning: /snap/core22/3177/usr/sbin/unix_chkpwd not found in running
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
grep: /etc/audit/rules.d/*.rules: No such file or directory
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
bash: line 2: auditctl: command not found
```

## 6.2.3.11 — Аудит изменений группы /etc/group

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** не найден обязательный шаблон: -w[[:space:]]+/etc/group[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+identity
- **Шаблоны:**
  - `-w[[:space:]]+/etc/group[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+identity`

**Команда:**

```bash
auditctl -l | grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/group'
grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/group' /etc/audit/rules.d/*.rules
```

**Вывод (stdout + stderr):**

```text
bash: line 1: auditctl: command not found
```

## 6.2.3.12 — Аудит изменений /etc/passwd

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** не найден обязательный шаблон: -w[[:space:]]+/etc/passwd[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+identity
- **Шаблоны:**
  - `-w[[:space:]]+/etc/passwd[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+identity`

**Команда:**

```bash
auditctl -l | grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/passwd'
grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/passwd' /etc/audit/rules.d/*.rules
```

**Вывод (stdout + stderr):**

```text
bash: line 1: auditctl: command not found
```

## 6.2.3.13 — Аудит изменений /etc/shadow и /etc/gshadow

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** не найден обязательный шаблон: -w[[:space:]]+/etc/shadow[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+identity
- **Шаблоны:**
  - `-w[[:space:]]+/etc/shadow[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+identity`
  - `-w[[:space:]]+/etc/gshadow[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+identity`

**Команда:**

```bash
auditctl -l | grep -Ps -- '^\h*[^#\n\r]+\h*shadow'
grep -Ps -- 'shadow' /etc/audit/rules.d/*.rules
```

**Вывод (stdout + stderr):**

```text
bash: line 1: auditctl: command not found
```

## 6.2.3.14 — Аудит изменений /etc/security/opasswd

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** не найден обязательный шаблон: -w[[:space:]]+/etc/security/opasswd[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+identity
- **Шаблоны:**
  - `-w[[:space:]]+/etc/security/opasswd[[:space:]]+-p[[:space:]]+wa[[:space:]]+-k[[:space:]]+identity`

**Команда:**

```bash
auditctl -l | grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/security\/opasswd'
grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/security\/opasswd' /etc/audit/rules.d/*.rules
```

**Вывод (stdout + stderr):**

```text
bash: line 1: auditctl: command not found
```

## 6.2.3.15 — Аудит изменений nsswitch.conf

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** не найден обязательный шаблон: -w /etc/nsswitch\.conf[[:space:]]+-p wa[[:space:]]+-k identity[[:space:]]+/etc/audit/rules\.d/
- **Шаблоны:**
  - `-w /etc/nsswitch\.conf[[:space:]]+-p wa[[:space:]]+-k identity[[:space:]]+/etc/audit/rules\.d/`
  - `audit/rules\.d/[^[:space:]]*:.*-w /etc/nsswitch\.conf[[:space:]]+-p wa[[:space:]]+-k identity`

**Команда:**

```bash
auditctl -l | grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/nsswitch.conf'
grep -Ps -- 'nsswitch.conf' /etc/audit/rules.d/*.rules
```

**Вывод (stdout + stderr):**

```text
bash: line 1: auditctl: command not found
```

## 6.2.3.16 — Аудит изменений pam.conf и pam.d

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** не найден обязательный шаблон: -w /etc/pam\.conf[[:space:]]+-p wa[[:space:]]+-k identity
- **Шаблоны:**
  - `-w /etc/pam\.conf[[:space:]]+-p wa[[:space:]]+-k identity`
  - `-w /etc/pam\.d[[:space:]]+-p wa[[:space:]]+-k identity`

**Команда:**

```bash
auditctl -l | grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/pam'
grep -Ps -- '^\h*[^#\n\r]+\h*\/etc\/pam' /etc/audit/rules.d/*.rules
```

**Вывод (stdout + stderr):**

```text
bash: line 1: auditctl: command not found
```

## 6.2.3.17 — Аудит неудачных попыток доступа к файлам

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: always,exit.*creat.*exit=-EACCES.*(key=access|-k[[:space:]]+access)
- **Шаблоны:**
  - `always,exit.*creat.*exit=-EACCES.*(key=access|-k[[:space:]]+access)`
  - `always,exit.*creat.*exit=-EPERM.*(key=access|-k[[:space:]]+access)`

**Команда:**

```bash
grep -Ps -- '^ *-a *always,exit.*-S.*(creat|open).*(exit=-EACCES|exit=-EPERM).*key= *access' /etc/audit/rules.d/*.rules
auditctl -l | grep -Ps -- '^ *-a *always,exit.*-S.*(creat|open).*(exit=-EACCES|exit=-EPERM).*key=access'
```

**Вывод (stdout + stderr):**

```text
bash: line 2: auditctl: command not found
```

## 6.2.3.18 — Аудит изменения прав и атрибутов файлов

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: arch=b64.*(chmod|chown|setxattr|removexattr).*auid>=.*perm_mod
- **Шаблоны:**
  - `arch=b64.*(chmod|chown|setxattr|removexattr).*auid>=.*perm_mod`
  - `arch=b32.*(chmod|chown|setxattr|removexattr).*auid>=.*perm_mod`

**Команда:**

```bash
grep -Ps -- '^ *-a *always,exit.*(chmod|chown|setxattr|removexattr).*auid>=.*key= *perm_mod' /etc/audit/rules.d/*.rules
auditctl -l | grep -Ps -- '^ *-a *always,exit.*(chmod|chown|setxattr|removexattr).*auid>=.*key=perm_mod'
```

**Вывод (stdout + stderr):**

```text
bash: line 2: auditctl: command not found
```

## 6.2.3.19 — Аудит монтирования файловых систем

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: arch=b64.*-S[[:space:]]+mount.*auid>=.*(key=mounts|-k[[:space:]]+mounts)
- **Шаблоны:**
  - `arch=b64.*-S[[:space:]]+mount.*auid>=.*(key=mounts|-k[[:space:]]+mounts)`
  - `arch=b32.*-S[[:space:]]+mount.*auid>=.*(key=mounts|-k[[:space:]]+mounts)`

**Команда:**

```bash
grep -Ps -- '^ *-a *always,exit.*-S *mount.*auid>=.*key= *mounts' /etc/audit/rules.d/*.rules
auditctl -l | grep -Ps -- '^ *-a *always,exit.*-S *mount.*auid>=.*key=mounts'
```

**Вывод (stdout + stderr):**

```text
bash: line 2: auditctl: command not found
```

## 6.2.3.20 — Аудит запуска и завершения сессий

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** не найден обязательный шаблон: -w /var/run/utmp[[:space:]]+-p wa[[:space:]]+-k session
- **Шаблоны:**
  - `-w /var/run/utmp[[:space:]]+-p wa[[:space:]]+-k session`
  - `-w /var/log/wtmp[[:space:]]+-p wa[[:space:]]+-k session`
  - `-w /var/log/btmp[[:space:]]+-p wa[[:space:]]+-k session`

**Команда:**

```bash
auditctl -l | grep -Ps -- '(\/var\/run\/utmp|\/var\/log\/wtmp|\/var\/log\/btmp)'
grep -Ps -- '(\/var\/run\/utmp|\/var\/log\/wtmp|\/var\/log\/btmp)' /etc/audit/rules.d/*.rules
```

**Вывод (stdout + stderr):**

```text
bash: line 1: auditctl: command not found
```

## 6.2.3.21 — Аудит входов и выходов из системы

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** не найден обязательный шаблон: -w /var/log/lastlog[[:space:]]+-p wa[[:space:]]+-k logins
- **Шаблоны:**
  - `-w /var/log/lastlog[[:space:]]+-p wa[[:space:]]+-k logins`
  - `-w /var/run/faillock[[:space:]]+-p wa[[:space:]]+-k logins`

**Команда:**

```bash
auditctl -l | grep -Ps -- '(lastlog|faillock)'
grep -Ps -- '(lastlog|faillock)' /etc/audit/rules.d/*.rules
```

**Вывод (stdout + stderr):**

```text
bash: line 1: auditctl: command not found
```

## 6.2.3.22 — Аудит удаления файлов пользователями

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: arch=b64.*unlink.*rename.*auid>=.*(key=delete|-k[[:space:]]+delete)
- **Шаблоны:**
  - `arch=b64.*unlink.*rename.*auid>=.*(key=delete|-k[[:space:]]+delete)`
  - `arch=b32.*unlink.*rename.*auid>=.*(key=delete|-k[[:space:]]+delete)`

**Команда:**

```bash
grep -Ps -- '^ *-a *always,exit.*-S.*(unlink|rename).*auid>=.*key= *delete' /etc/audit/rules.d/*.rules
auditctl -l | grep -Ps -- '^ *-a *always,exit.*-S.*(unlink|rename).*auid>=.*key=delete'
```

**Вывод (stdout + stderr):**

```text
bash: line 2: auditctl: command not found
```

## 6.2.3.23 — Аудит изменений конфигурации AppArmor

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** не найден обязательный шаблон: -w /etc/apparmor/[[:space:]]+-p wa[[:space:]]+-k MAC-policy
- **Шаблоны:**
  - `-w /etc/apparmor/[[:space:]]+-p wa[[:space:]]+-k MAC-policy`
  - `-w /etc/apparmor\.d/[[:space:]]+-p wa[[:space:]]+-k MAC-policy`

**Команда:**

```bash
auditctl -l | grep -Ps -- 'apparmor'
grep -Ps -- 'apparmor' /etc/audit/rules.d/*.rules
```

**Вывод (stdout + stderr):**

```text
bash: line 1: auditctl: command not found
```

## 6.2.3.24 — Аудит использования команды chcon

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: path=/usr/bin/chcon.*auid>=.*auid!=unset.*perm_chng
- **Шаблоны:**
  - `path=/usr/bin/chcon.*auid>=.*auid!=unset.*perm_chng`
  - `rules\.d/[^[:space:]]*:.*path=/usr/bin/chcon.*perm_chng`

**Команда:**

```bash
grep -Ps -- '^ *-a *always,exit.*path=\/usr\/bin\/chcon.*perm=x.*key= *perm_chng' /etc/audit/rules.d/*.rules
auditctl -l | grep -Ps -- 'path=\/usr\/bin\/chcon.*perm=x.*key=perm_chng'
```

**Вывод (stdout + stderr):**

```text
bash: line 2: auditctl: command not found
```

## 6.2.3.25 — Аудит использования команды setfacl

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: path=/usr/bin/setfacl.*auid>=.*auid!=unset.*perm_chng
- **Шаблоны:**
  - `path=/usr/bin/setfacl.*auid>=.*auid!=unset.*perm_chng`
  - `rules\.d/[^[:space:]]*:.*path=/usr/bin/setfacl.*perm_chng`

**Команда:**

```bash
grep -Ps -- '^ *-a *always,exit.*path=\/usr\/bin\/setfacl.*perm=x.*key= *perm_chng' /etc/audit/rules.d/*.rules
auditctl -l | grep -Ps -- 'path=\/usr\/bin\/setfacl.*perm=x.*key=perm_chng'
```

**Вывод (stdout + stderr):**

```text
bash: line 2: auditctl: command not found
```

## 6.2.3.26 — Аудит использования команды chacl

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: path=/usr/bin/chacl.*auid>=.*auid!=unset.*perm_chng
- **Шаблоны:**
  - `path=/usr/bin/chacl.*auid>=.*auid!=unset.*perm_chng`
  - `rules\.d/[^[:space:]]*:.*path=/usr/bin/chacl.*perm_chng`

**Команда:**

```bash
grep -Ps -- '^ *-a *always,exit.*path=\/usr\/bin\/chacl.*perm=x.*key= *perm_chng' /etc/audit/rules.d/*.rules
auditctl -l | grep -Ps -- 'path=\/usr\/bin\/chacl.*perm=x.*key=perm_chng'
```

**Вывод (stdout + stderr):**

```text
bash: line 2: auditctl: command not found
```

## 6.2.3.27 — Аудит использования команды usermod

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: path=/usr/sbin/usermod.*auid>=.*auid!=unset.*(key=usermod|-k[[:space:]]+usermod)
- **Шаблоны:**
  - `path=/usr/sbin/usermod.*auid>=.*auid!=unset.*(key=usermod|-k[[:space:]]+usermod)`
  - `rules\.d/[^[:space:]]*:.*path=/usr/sbin/usermod.*perm=x.*(key=usermod|-k[[:space:]]+usermod)`

**Команда:**

```bash
grep -Ps -- '^ *-a *always,exit.*path=\/usr\/sbin\/usermod.*perm=x.*key= *usermod' /etc/audit/rules.d/*.rules
auditctl -l | grep -Ps -- 'path=\/usr\/sbin\/usermod.*perm=x.*key=usermod'
```

**Вывод (stdout + stderr):**

```text
bash: line 2: auditctl: command not found
```

## 6.2.3.28 — Аудит загрузки и выгрузки модулей ядра

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** не найден обязательный шаблон: always,exit.*init_module.*finit_module.*delete_module.*create_module.*query_module.*kernel_modules
- **Шаблоны:**
  - `always,exit.*init_module.*finit_module.*delete_module.*create_module.*query_module.*kernel_modules`
  - `path=/usr/bin/kmod.*perm=x.*kernel_modules`
  - `OK:[[:space:]]+/usr/sbin/`
  - `!Issue:`

**Команда:**

```bash
grep -Ps -- '^ *-a *always,exit.*-S.*(init_module|finit_module|delete_module|create_module|query_module).*key= *kernel_modules' /etc/audit/rules.d/*.rules
grep -Ps -- '^ *-a *always,exit.*path=\/usr\/bin\/kmod.*perm=x.*key= *kernel_modules' /etc/audit/rules.d/*.rules
auditctl -l | grep -Ps -- '(init_module|finit_module|delete_module|create_module|query_module).*key=kernel_modules'
auditctl -l | grep -Ps -- 'path=\/usr\/bin\/kmod.*key=kernel_modules'
for f in /usr/sbin/lsmod /usr/sbin/rmmod /usr/sbin/insmod /usr/sbin/modinfo /usr/sbin/modprobe /usr/sbin/depmod; do [ "$(readlink -f "$f")" = "$(readlink -f /bin/kmod)" ] && echo "OK: $f" || echo "Issue: $f"; done
```

**Вывод (stdout + stderr):**

```text
OK: /usr/sbin/lsmod
OK: /usr/sbin/rmmod
OK: /usr/sbin/insmod
OK: /usr/sbin/modinfo
OK: /usr/sbin/modprobe
OK: /usr/sbin/depmod
bash: line 3: auditctl: command not found
bash: line 4: auditctl: command not found
```

## 6.2.3.29 — Неизменяемость конфигурации аудита

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** не найден обязательный шаблон: ^-e[[:space:]]+2$
- **Шаблоны:**
  - `^-e[[:space:]]+2$`

**Команда:**

```bash
grep -Ph -- '^\h*-e\h+2\b' /etc/audit/rules.d/*.rules | tail -1
```

**Вывод (stdout + stderr):**

```text
grep: /etc/audit/rules.d/*.rules: No such file or directory
```

## 6.2.3.30 — Совпадение активных и дисковых правил аудита

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 127
- **Причина / правило:** не найден обязательный шаблон: augenrules:[[:space:]]+No change
- **Шаблоны:**
  - `augenrules:[[:space:]]+No change`

**Команда:**

```bash
augenrules --check
```

**Вывод (stdout + stderr):**

```text
bash: line 1: augenrules: command not found
```

## 6.2.4.1 — Права на каталог журналов auditd

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** не найден обязательный шаблон: (^|[[:space:]])0?[0-7][0145]0([[:space:]]|$)
- **Шаблоны:**
  - `(^|[[:space:]])0?[0-7][0145]0([[:space:]]|$)`

**Команда:**

```bash
l_audit_log_directory="$(dirname "$(awk -F= '/^\s*log_file\s*/{print $2}' /etc/audit/auditd.conf | xargs)")"
stat -Lc '%#a' "$l_audit_log_directory"
```

**Вывод (stdout + stderr):**

```text
0755
awk: fatal: cannot open file `/etc/audit/auditd.conf' for reading: No such file or directory
```

## 6.2.4.2 — Права на файлы журналов auditd

- **Статус:** FAIL
- **Режим:** empty
- **Код возврата:** 0
- **Причина / правило:** вывод не пустой

**Команда:**

```bash
l_audit_log_directory="$(dirname "$(awk -F= '/^\s*log_file\s*/{print $2}' /etc/audit/auditd.conf | xargs)")"
find "$l_audit_log_directory" -maxdepth 1 -type f -perm /0137 -print
```

**Вывод (stdout + stderr):**

```text
awk: fatal: cannot open file `/etc/audit/auditd.conf' for reading: No such file or directory
```

## 6.2.4.3 — Владелец файлов журналов auditd

- **Статус:** FAIL
- **Режим:** empty
- **Код возврата:** 0
- **Причина / правило:** вывод не пустой

**Команда:**

```bash
l_audit_log_directory="$(dirname "$(awk -F= '/^\s*log_file\s*/{print $2}' /etc/audit/auditd.conf | xargs)")"
find "$l_audit_log_directory" -maxdepth 1 -type f ! -user root -print
```

**Вывод (stdout + stderr):**

```text
awk: fatal: cannot open file `/etc/audit/auditd.conf' for reading: No such file or directory
```

## 6.2.4.4 — Группа файлов журналов auditd

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** не найден обязательный шаблон: (^|[[:space:]])log_group[[:space:]]*=[[:space:]]*(adm|root)([[:space:]]|$)
- **Шаблоны:**
  - `(^|[[:space:]])log_group[[:space:]]*=[[:space:]]*(adm|root)([[:space:]]|$)`
  - `!(^|[[:space:]])-[rwxstST-]{9}[[:space:]]+[0-9]+`

**Команда:**

```bash
grep -Piws '^\h*log_group\h*=\h*\H+\b' /etc/audit/auditd.conf
l_fpath="$(dirname "$(awk -F "=" '/^\s*log_file/ {print $2}' /etc/audit/auditd.conf | xargs)")"
find -L "$l_fpath" -maxdepth 1 -not -path "$l_fpath"/lost+found -type f \( ! -group root -a ! -group adm \) -exec ls -l {} +
```

**Вывод (stdout + stderr):**

```text
awk: fatal: cannot open file `/etc/audit/auditd.conf' for reading: No such file or directory
```

## 6.2.4.5 — Права на конфигурацию auditd

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: (^|[[:space:]])0[0-7][0145]0([[:space:]]|$)
- **Шаблоны:**
  - `(^|[[:space:]])0[0-7][0145]0([[:space:]]|$)`
  - `!(^|[[:space:]])0[0-7]([2367][0-7]|[0145][1-7])`

**Команда:**

```bash
find /etc/audit/ -type f \( -name '*.conf' -o -name '*.rules' \) -exec stat -Lc '%#a %n' {} +
```

**Вывод (stdout + stderr):**

```text
find: '/etc/audit/': No such file or directory
```

## 6.2.4.6 — Владелец файлов конфигурации auditd

- **Статус:** FAIL
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод не пустой

**Команда:**

```bash
find /etc/audit/ -type f \( -name '*.conf' -o -name '*.rules' \) ! -user root
```

**Вывод (stdout + stderr):**

```text
find: '/etc/audit/': No such file or directory
```

## 6.2.4.7 — Группа файлов конфигурации auditd

- **Статус:** FAIL
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод не пустой

**Команда:**

```bash
find /etc/audit/ -type f \( -name '*.conf' -o -name '*.rules' \) ! -group root
```

**Вывод (stdout + stderr):**

```text
find: '/etc/audit/': No such file or directory
```

## 6.2.4.8 — Права на утилиты аудита

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: (^|[[:space:]])0[0-7][0145][0145]([[:space:]]|$)
- **Шаблоны:**
  - `(^|[[:space:]])0[0-7][0145][0145]([[:space:]]|$)`
  - `!(^|[[:space:]])0[0-7]([2367][0-7]|[0145][2367])`

**Команда:**

```bash
stat -Lc '%#a %n' /sbin/auditctl /sbin/aureport /sbin/ausearch /sbin/autrace /sbin/auditd /sbin/augenrules
```

**Вывод (stdout + stderr):**

```text
stat: cannot statx '/sbin/auditctl': No such file or directory
stat: cannot statx '/sbin/aureport': No such file or directory
stat: cannot statx '/sbin/ausearch': No such file or directory
stat: cannot statx '/sbin/autrace': No such file or directory
stat: cannot statx '/sbin/auditd': No such file or directory
stat: cannot statx '/sbin/augenrules': No such file or directory
```

## 6.2.4.9 — Владелец утилит аудита

- **Статус:** FAIL
- **Режим:** empty
- **Код возврата:** 0
- **Причина / правило:** вывод не пустой

**Команда:**

```bash
stat -Lc '%n %U' /sbin/auditctl /sbin/aureport /sbin/ausearch /sbin/autrace /sbin/auditd /sbin/augenrules | awk '$2 != "root" {print}'
```

**Вывод (stdout + stderr):**

```text
stat: cannot statx '/sbin/auditctl': No such file or directory
stat: cannot statx '/sbin/aureport': No such file or directory
stat: cannot statx '/sbin/ausearch': No such file or directory
stat: cannot statx '/sbin/autrace': No such file or directory
stat: cannot statx '/sbin/auditd': No such file or directory
stat: cannot statx '/sbin/augenrules': No such file or directory
```

## 6.2.4.10 — Группа утилит аудита

- **Статус:** FAIL
- **Режим:** empty
- **Код возврата:** 0
- **Причина / правило:** вывод не пустой

**Команда:**

```bash
stat -Lc '%n %G' /sbin/auditctl /sbin/aureport /sbin/ausearch /sbin/autrace /sbin/auditd /sbin/augenrules | awk '$2 != "root" {print}'
```

**Вывод (stdout + stderr):**

```text
stat: cannot statx '/sbin/auditctl': No such file or directory
stat: cannot statx '/sbin/aureport': No such file or directory
stat: cannot statx '/sbin/ausearch': No such file or directory
stat: cannot statx '/sbin/autrace': No such file or directory
stat: cannot statx '/sbin/auditd': No such file or directory
stat: cannot statx '/sbin/augenrules': No such file or directory
```

## 6.3.1 — Установка AIDE и aide-common

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: (^|[[:space:]])aide is installed([[:space:]]|$)
- **Шаблоны:**
  - `(^|[[:space:]])aide is installed([[:space:]]|$)`
  - `aide-common is installed`

**Команда:**

```bash
dpkg-query -s aide &>/dev/null && echo "aide is installed"
dpkg-query -s aide-common &>/dev/null && echo "aide-common is installed"
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 6.3.2 — Ежедневная проверка целостности AIDE

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 3
- **Причина / правило:** не найден обязательный шаблон: dailyaidecheck\.timer[[:space:]]+enabled
- **Шаблоны:**
  - `dailyaidecheck\.timer[[:space:]]+enabled`
  - `dailyaidecheck\.service[[:space:]]+(static|enabled)`
  - `(^|[[:space:]])active([[:space:]]|$)`

**Команда:**

```bash
systemctl list-unit-files | awk '$1~/^dailyaidecheck\.(timer|service)$/{print $1 "\t" $2}'
systemctl is-active dailyaidecheck.timer
```

**Вывод (stdout + stderr):**

```text
inactive
```

## 6.3.3 — Контроль целостности утилит аудита в AIDE

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 127
- **Причина / правило:** не найден обязательный шаблон: /sbin/(auditctl|auditd|ausearch|aureport|autrace|augenrules) includes:
- **Шаблоны:**
  - `/sbin/(auditctl|auditd|ausearch|aureport|autrace|augenrules) includes:`
  - `p i n u g s b acl xattrs sha512`
  - `!Missing`

**Команда:**

```bash
whereis aide
find -L /etc -type f -name 'aide.conf'
for f in auditctl auditd ausearch aureport autrace augenrules; do aide --config /etc/aide/aide.conf -p f:/sbin/$f; done
```

**Вывод (stdout + stderr):**

```text
aide:
bash: line 3: aide: command not found
bash: line 3: aide: command not found
bash: line 3: aide: command not found
bash: line 3: aide: command not found
bash: line 3: aide: command not found
bash: line 3: aide: command not found
```

