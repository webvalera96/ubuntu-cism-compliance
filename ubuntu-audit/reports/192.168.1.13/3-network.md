# Отчёт проверки: 3 Network

- **Таблица:** 3 — 3 Network
- **Сформирован:** 2026-12-15 12:57:00 MSK
- **Хост:** `k3sw3` (Linux-5.15.0-202-generic-x86_64-with-glibc2.35)
- **Проверок:** 35
- **PASS:** 4 · **FAIL:** 31 · **REVIEW:** 0

> [!info] Обозначения
> **PASS** — проверка выполнена и условия выполнены. **FAIL** — условие не выполнено или найден запрещающий шаблон. **REVIEW** — команда выполнена, но нужна ручная оценка (организационная политика, `manual`-правило, таймаут или неоднозначный вывод). В любом случае в отчёте сохранён сырой вывод команды.

## Сводка

| ID | Проверка | Статус | Код | Правило / причина |
| --- | --- | --- | --- | --- |
| 3.1.1 | Определить статус IPv6 в системе | PASS | 0 | все условия выполнены |
| 3.1.2 | Отсутствие активных Wi-Fi интерфейсов | PASS | 0 | вывод пустой |
| 3.1.3 | Отключение Bluetooth и пакета bluez | PASS | 1 | вывод пустой |
| 3.2.1 | Запрет загрузки модуля atm | FAIL | 1 | не найден обязательный шаблон: blacklist[[:space:]]+atm([[:space:]]\|$) |
| 3.2.2 | Запрет загрузки модуля can | FAIL | 1 | не найден обязательный шаблон: blacklist[[:space:]]+can([[:space:]]\|$) |
| 3.2.3 | Запрет загрузки модуля dccp | FAIL | 1 | не найден обязательный шаблон: blacklist[[:space:]]+dccp([[:space:]]\|$) |
| 3.2.4 | Запрет загрузки модуля rds | FAIL | 1 | не найден обязательный шаблон: blacklist[[:space:]]+rds([[:space:]]\|$) |
| 3.2.5 | Запрет загрузки модуля sctp | FAIL | 1 | не найден обязательный шаблон: blacklist[[:space:]]+sctp([[:space:]]\|$) |
| 3.2.6 | Запрет загрузки модуля tipc | FAIL | 1 | не найден обязательный шаблон: blacklist[[:space:]]+tipc([[:space:]]\|$) |
| 3.3.1.1 | Запрет IPv4-маршрутизации между интерфейсами | FAIL | 1 | не найден обязательный шаблон: ^net\.ipv4\.ip_forward[[:space:]]*=[[:space:]]*0([^0-9]\|$).*net\.ipv4\.ip_forward[[:space:]]*=[[:space:]]*0([^0-9]\|$) |
| 3.3.1.2 | Запрет forwarding для всех IPv4-интерфейсов | FAIL | 1 | не найден обязательный шаблон: ^net\.ipv4\.conf\.all\.forwarding[[:space:]]*=[[:space:]]*0([^0-9]\|$).*net\.ipv4\.conf\.all\.forwarding[[:space:]]*=[[:space:]]*0([^0-9]\|$) |
| 3.3.1.3 | Запрет forwarding для новых IPv4-интерфейсов | FAIL | 1 | не найден обязательный шаблон: ^net\.ipv4\.conf\.default\.forwarding[[:space:]]*=[[:space:]]*0([^0-9]\|$).*net\.ipv4\.conf\.default\.forwarding[[:space:]]*=[[:space:]]*0([^0-9]\|$) |
| 3.3.1.4 | Запрет отправки ICMP redirect со всех интерфейсов | FAIL | 1 | не найден обязательный шаблон: ^net\.ipv4\.conf\.all\.send_redirects[[:space:]]*=[[:space:]]*0([^0-9]\|$).*net\.ipv4\.conf\.all\.send_redirects[[:space:]]*=[[:space:]]*0([^0-9]\|$) |
| 3.3.1.5 | Запрет отправки ICMP redirect с новых интерфейсов | FAIL | 1 | не найден обязательный шаблон: ^net\.ipv4\.conf\.default\.send_redirects[[:space:]]*=[[:space:]]*0([^0-9]\|$).*net\.ipv4\.conf\.default\.send_redirects[[:space:]]*=[[:space:]]*0([^0-9]\|$) |
| 3.3.1.6 | Игнорирование некорректных ICMP-ответов | FAIL | 1 | не найден обязательный шаблон: ^net\.ipv4\.icmp_ignore_bogus_error_responses[[:space:]]*=[[:space:]]*1([^0-9]\|$).*net\.ipv4\.icmp_ignore_bogus_error_responses[[:space:]]*=[[:space:]]*1([^0-9]\|$) |
| 3.3.1.7 | Игнорирование широковещательных ICMP echo-запросов | FAIL | 1 | не найден обязательный шаблон: ^net\.ipv4\.icmp_echo_ignore_broadcasts[[:space:]]*=[[:space:]]*1([^0-9]\|$).*net\.ipv4\.icmp_echo_ignore_broadcasts[[:space:]]*=[[:space:]]*1([^0-9]\|$) |
| 3.3.1.8 | Запрет приёма ICMP redirect на всех интерфейсах | FAIL | 1 | не найден обязательный шаблон: ^net\.ipv4\.conf\.all\.accept_redirects[[:space:]]*=[[:space:]]*0([^0-9]\|$).*net\.ipv4\.conf\.all\.accept_redirects[[:space:]]*=[[:space:]]*0([^0-9]\|$) |
| 3.3.1.9 | Запрет приёма ICMP redirect на новых интерфейсах | FAIL | 1 | не найден обязательный шаблон: ^net\.ipv4\.conf\.default\.accept_redirects[[:space:]]*=[[:space:]]*0([^0-9]\|$).*net\.ipv4\.conf\.default\.accept_redirects[[:space:]]*=[[:space:]]*0([^0-9]\|$) |
| 3.3.1.10 | Запрет доверенных ICMP redirect на всех интерфейсах | FAIL | 1 | не найден обязательный шаблон: ^net\.ipv4\.conf\.all\.secure_redirects[[:space:]]*=[[:space:]]*0([^0-9]\|$).*net\.ipv4\.conf\.all\.secure_redirects[[:space:]]*=[[:space:]]*0([^0-9]\|$) |
| 3.3.1.11 | Запрет доверенных ICMP redirect на новых интерфейсах | FAIL | 1 | не найден обязательный шаблон: ^net\.ipv4\.conf\.default\.secure_redirects[[:space:]]*=[[:space:]]*0([^0-9]\|$).*net\.ipv4\.conf\.default\.secure_redirects[[:space:]]*=[[:space:]]*0([^0-9]\|$) |
| 3.3.1.12 | Включение обратной фильтрации маршрута на всех интерфейсах | FAIL | 0 | не найден обязательный шаблон: ^net\.ipv4\.conf\.all\.rp_filter[[:space:]]*=[[:space:]]*1([^0-9]\|$).*net\.ipv4\.conf\.all\.rp_filter[[:space:]]*=[[:space:]]*1([^0-9]\|$) |
| 3.3.1.13 | Включение обратной фильтрации маршрута для новых интерфейсов | FAIL | 0 | не найден обязательный шаблон: ^net\.ipv4\.conf\.default\.rp_filter[[:space:]]*=[[:space:]]*1([^0-9]\|$).*net\.ipv4\.conf\.default\.rp_filter[[:space:]]*=[[:space:]]*1([^0-9]\|$) |
| 3.3.1.14 | Запрет маршрутизации от источника на всех интерфейсах | FAIL | 1 | не найден обязательный шаблон: ^net\.ipv4\.conf\.all\.accept_source_route[[:space:]]*=[[:space:]]*0([^0-9]\|$).*net\.ipv4\.conf\.all\.accept_source_route[[:space:]]*=[[:space:]]*0([^0-9]\|$) |
| 3.3.1.15 | Запрет маршрутизации от источника для новых интерфейсов | PASS | 0 | все условия выполнены |
| 3.3.1.16 | Журналирование martian-пакетов на всех интерфейсах | FAIL | 1 | не найден обязательный шаблон: ^net\.ipv4\.conf\.all\.log_martians[[:space:]]*=[[:space:]]*1([^0-9]\|$).*net\.ipv4\.conf\.all\.log_martians[[:space:]]*=[[:space:]]*1([^0-9]\|$) |
| 3.3.1.17 | Журналирование martian-пакетов для новых интерфейсов | FAIL | 1 | не найден обязательный шаблон: ^net\.ipv4\.conf\.default\.log_martians[[:space:]]*=[[:space:]]*1([^0-9]\|$).*net\.ipv4\.conf\.default\.log_martians[[:space:]]*=[[:space:]]*1([^0-9]\|$) |
| 3.3.1.18 | Включение SYN cookies против SYN-флуда | FAIL | 1 | не найден обязательный шаблон: ^net\.ipv4\.tcp_syncookies[[:space:]]*=[[:space:]]*1([^0-9]\|$).*net\.ipv4\.tcp_syncookies[[:space:]]*=[[:space:]]*1([^0-9]\|$) |
| 3.3.2.1 | Проверить IPv6 forwarding для всех интерфейсов | FAIL | 1 | не найден обязательный шаблон: net\.ipv6\.conf\.all\.forwarding[[:space:]]*=[[:space:]]*0[[:space:]]+net\.ipv6\.conf\.all\.forwarding[[:space:]]*=[[:space:]]*0 |
| 3.3.2.2 | Проверить IPv6 forwarding по умолчанию | FAIL | 1 | не найден обязательный шаблон: net\.ipv6\.conf\.default\.forwarding[[:space:]]*=[[:space:]]*0[[:space:]]+net\.ipv6\.conf\.default\.forwarding[[:space:]]*=[[:space:]]*0 |
| 3.3.2.3 | Проверить приём IPv6 redirect-сообщений на всех интерфейсах | FAIL | 1 | не найден обязательный шаблон: net\.ipv6\.conf\.all\.accept_redirects[[:space:]]*=[[:space:]]*0[[:space:]]+net\.ipv6\.conf\.all\.accept_redirects[[:space:]]*=[[:space:]]*0 |
| 3.3.2.4 | Проверить приём IPv6 redirect-сообщений по умолчанию | FAIL | 1 | не найден обязательный шаблон: net\.ipv6\.conf\.default\.accept_redirects[[:space:]]*=[[:space:]]*0[[:space:]]+net\.ipv6\.conf\.default\.accept_redirects[[:space:]]*=[[:space:]]*0 |
| 3.3.2.5 | Проверить source routing IPv6 на всех интерфейсах | FAIL | 1 | не найден обязательный шаблон: net\.ipv6\.conf\.all\.accept_source_route[[:space:]]*=[[:space:]]*0[[:space:]]+net\.ipv6\.conf\.all\.accept_source_route[[:space:]]*=[[:space:]]*0 |
| 3.3.2.6 | Проверить source routing IPv6 по умолчанию | FAIL | 1 | не найден обязательный шаблон: net\.ipv6\.conf\.default\.accept_source_route[[:space:]]*=[[:space:]]*0[[:space:]]+net\.ipv6\.conf\.default\.accept_source_route[[:space:]]*=[[:space:]]*0 |
| 3.3.2.7 | Проверить приём IPv6 router advertisements на всех интерфейсах | FAIL | 1 | не найден обязательный шаблон: net\.ipv6\.conf\.all\.accept_ra[[:space:]]*=[[:space:]]*0[[:space:]]+net\.ipv6\.conf\.all\.accept_ra[[:space:]]*=[[:space:]]*0 |
| 3.3.2.8 | Проверить приём IPv6 router advertisements по умолчанию | FAIL | 1 | не найден обязательный шаблон: net\.ipv6\.conf\.default\.accept_ra[[:space:]]*=[[:space:]]*0[[:space:]]+net\.ipv6\.conf\.default\.accept_ra[[:space:]]*=[[:space:]]*0 |

## 3.1.1 — Определить статус IPv6 в системе

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `net\.ipv6\.conf\.all\.disable_ipv6[[:space:]]*=[[:space:]]*0([[:space:]]|$)`
  - `net\.ipv6\.conf\.default\.disable_ipv6[[:space:]]*=[[:space:]]*0([[:space:]]|$)`

**Команда:**

```bash
grep -P '^\h*0\b' /sys/module/ipv6/parameters/disable
sysctl net.ipv6.conf.all.disable_ipv6 net.ipv6.conf.default.disable_ipv6
```

**Вывод (stdout + stderr):**

```text
0
net.ipv6.conf.all.disable_ipv6 = 0
net.ipv6.conf.default.disable_ipv6 = 0
```

## 3.1.2 — Отсутствие активных Wi-Fi интерфейсов

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 0
- **Причина / правило:** вывод пустой

**Команда:**

```bash
find /sys/class/net/*/ -type d -name wireless
l_dname=$(find /sys/class/net/*/ -type d -name wireless -exec dirname {} \; | xargs -r -I{} readlink -f {}/device/driver/module | xargs -r -n1 basename | sort -u)
for m in $l_dname; do echo "module $m"; lsmod | grep "$m"; modprobe -n -v "$m"; modprobe --showconfig | grep -P "^\h*blacklist\h+$m\b"; done
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 3.1.3 — Отключение Bluetooth и пакета bluez

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
dpkg-query -s bluez &>/dev/null && echo "bluez is installed"
systemctl is-enabled bluetooth.service 2>/dev/null | grep 'enabled'
systemctl is-active bluetooth.service 2>/dev/null | grep '^active'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 3.2.1 — Запрет загрузки модуля atm

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: blacklist[[:space:]]+atm([[:space:]]|$)
- **Шаблоны:**
  - `!atm[[:space:]]+[0-9]+[[:space:]]+[0-9]+`
  - `blacklist[[:space:]]+atm([[:space:]]|$)`
  - `install[[:space:]]+atm[[:space:]]+/bin/(false|true)`

**Команда:**

```bash
ls -d /usr/lib/modules/*/kernel/net/atm /lib/modules/*/kernel/net/atm 2>/dev/null
lsmod | grep -w atm
modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+atm\b'
```

**Вывод (stdout + stderr):**

```text
/lib/modules/5.15.0-202-generic/kernel/net/atm
/lib/modules/5.15.0-208-generic/kernel/net/atm
/usr/lib/modules/5.15.0-202-generic/kernel/net/atm
/usr/lib/modules/5.15.0-208-generic/kernel/net/atm
```

## 3.2.2 — Запрет загрузки модуля can

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: blacklist[[:space:]]+can([[:space:]]|$)
- **Шаблоны:**
  - `!can[[:space:]]+[0-9]+[[:space:]]+[0-9]+`
  - `blacklist[[:space:]]+can([[:space:]]|$)`
  - `install[[:space:]]+can[[:space:]]+/bin/(false|true)`

**Команда:**

```bash
ls -d /usr/lib/modules/*/kernel/net/can /lib/modules/*/kernel/net/can 2>/dev/null
lsmod | grep -w can
modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+can\b'
```

**Вывод (stdout + stderr):**

```text
/lib/modules/5.15.0-202-generic/kernel/net/can
/lib/modules/5.15.0-208-generic/kernel/net/can
/usr/lib/modules/5.15.0-202-generic/kernel/net/can
/usr/lib/modules/5.15.0-208-generic/kernel/net/can
```

## 3.2.3 — Запрет загрузки модуля dccp

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: blacklist[[:space:]]+dccp([[:space:]]|$)
- **Шаблоны:**
  - `!dccp[[:space:]]+[0-9]+[[:space:]]+[0-9]+`
  - `blacklist[[:space:]]+dccp([[:space:]]|$)`
  - `install[[:space:]]+dccp[[:space:]]+/bin/(false|true)`

**Команда:**

```bash
ls -d /usr/lib/modules/*/kernel/net/dccp /lib/modules/*/kernel/net/dccp 2>/dev/null
lsmod | grep -w dccp
modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+dccp\b'
```

**Вывод (stdout + stderr):**

```text
/lib/modules/5.15.0-202-generic/kernel/net/dccp
/lib/modules/5.15.0-208-generic/kernel/net/dccp
/usr/lib/modules/5.15.0-202-generic/kernel/net/dccp
/usr/lib/modules/5.15.0-208-generic/kernel/net/dccp
```

## 3.2.4 — Запрет загрузки модуля rds

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: blacklist[[:space:]]+rds([[:space:]]|$)
- **Шаблоны:**
  - `!rds[[:space:]]+[0-9]+[[:space:]]+[0-9]+`
  - `blacklist[[:space:]]+rds([[:space:]]|$)`
  - `install[[:space:]]+rds[[:space:]]+/bin/(false|true)`

**Команда:**

```bash
ls -d /usr/lib/modules/*/kernel/net/rds /lib/modules/*/kernel/net/rds 2>/dev/null
lsmod | grep -w rds
modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+rds\b'
```

**Вывод (stdout + stderr):**

```text
/lib/modules/5.15.0-202-generic/kernel/net/rds
/lib/modules/5.15.0-208-generic/kernel/net/rds
/usr/lib/modules/5.15.0-202-generic/kernel/net/rds
/usr/lib/modules/5.15.0-208-generic/kernel/net/rds
```

## 3.2.5 — Запрет загрузки модуля sctp

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: blacklist[[:space:]]+sctp([[:space:]]|$)
- **Шаблоны:**
  - `!sctp[[:space:]]+[0-9]+[[:space:]]+[0-9]+`
  - `blacklist[[:space:]]+sctp([[:space:]]|$)`
  - `install[[:space:]]+sctp[[:space:]]+/bin/(false|true)`

**Команда:**

```bash
ls -d /usr/lib/modules/*/kernel/net/sctp /lib/modules/*/kernel/net/sctp 2>/dev/null
lsmod | grep -w sctp
modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+sctp\b'
```

**Вывод (stdout + stderr):**

```text
/lib/modules/5.15.0-202-generic/kernel/net/sctp
/lib/modules/5.15.0-208-generic/kernel/net/sctp
/usr/lib/modules/5.15.0-202-generic/kernel/net/sctp
/usr/lib/modules/5.15.0-208-generic/kernel/net/sctp
```

## 3.2.6 — Запрет загрузки модуля tipc

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: blacklist[[:space:]]+tipc([[:space:]]|$)
- **Шаблоны:**
  - `!tipc[[:space:]]+[0-9]+[[:space:]]+[0-9]+`
  - `blacklist[[:space:]]+tipc([[:space:]]|$)`
  - `install[[:space:]]+tipc[[:space:]]+/bin/(false|true)`

**Команда:**

```bash
ls -d /usr/lib/modules/*/kernel/net/tipc /lib/modules/*/kernel/net/tipc 2>/dev/null
lsmod | grep -w tipc
modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+tipc\b'
```

**Вывод (stdout + stderr):**

```text
/lib/modules/5.15.0-202-generic/kernel/net/tipc
/lib/modules/5.15.0-208-generic/kernel/net/tipc
/usr/lib/modules/5.15.0-202-generic/kernel/net/tipc
/usr/lib/modules/5.15.0-208-generic/kernel/net/tipc
```

## 3.3.1.1 — Запрет IPv4-маршрутизации между интерфейсами

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: ^net\.ipv4\.ip_forward[[:space:]]*=[[:space:]]*0([^0-9]|$).*net\.ipv4\.ip_forward[[:space:]]*=[[:space:]]*0([^0-9]|$)
- **Шаблоны:**
  - `^net\.ipv4\.ip_forward[[:space:]]*=[[:space:]]*0([^0-9]|$).*net\.ipv4\.ip_forward[[:space:]]*=[[:space:]]*0([^0-9]|$)`

**Команда:**

```bash
sysctl net.ipv4.ip_forward
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.ip_forward[[:space:]]*='
```

**Вывод (stdout + stderr):**

```text
net.ipv4.ip_forward = 1
```

## 3.3.1.2 — Запрет forwarding для всех IPv4-интерфейсов

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: ^net\.ipv4\.conf\.all\.forwarding[[:space:]]*=[[:space:]]*0([^0-9]|$).*net\.ipv4\.conf\.all\.forwarding[[:space:]]*=[[:space:]]*0([^0-9]|$)
- **Шаблоны:**
  - `^net\.ipv4\.conf\.all\.forwarding[[:space:]]*=[[:space:]]*0([^0-9]|$).*net\.ipv4\.conf\.all\.forwarding[[:space:]]*=[[:space:]]*0([^0-9]|$)`

**Команда:**

```bash
sysctl net.ipv4.conf.all.forwarding
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.conf\.all\.forwarding[[:space:]]*='
```

**Вывод (stdout + stderr):**

```text
net.ipv4.conf.all.forwarding = 1
```

## 3.3.1.3 — Запрет forwarding для новых IPv4-интерфейсов

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: ^net\.ipv4\.conf\.default\.forwarding[[:space:]]*=[[:space:]]*0([^0-9]|$).*net\.ipv4\.conf\.default\.forwarding[[:space:]]*=[[:space:]]*0([^0-9]|$)
- **Шаблоны:**
  - `^net\.ipv4\.conf\.default\.forwarding[[:space:]]*=[[:space:]]*0([^0-9]|$).*net\.ipv4\.conf\.default\.forwarding[[:space:]]*=[[:space:]]*0([^0-9]|$)`

**Команда:**

```bash
sysctl net.ipv4.conf.default.forwarding
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.conf\.default\.forwarding[[:space:]]*='
```

**Вывод (stdout + stderr):**

```text
net.ipv4.conf.default.forwarding = 1
```

## 3.3.1.4 — Запрет отправки ICMP redirect со всех интерфейсов

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: ^net\.ipv4\.conf\.all\.send_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$).*net\.ipv4\.conf\.all\.send_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$)
- **Шаблоны:**
  - `^net\.ipv4\.conf\.all\.send_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$).*net\.ipv4\.conf\.all\.send_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$)`

**Команда:**

```bash
sysctl net.ipv4.conf.all.send_redirects
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.conf\.all\.send_redirects[[:space:]]*='
```

**Вывод (stdout + stderr):**

```text
net.ipv4.conf.all.send_redirects = 1
```

## 3.3.1.5 — Запрет отправки ICMP redirect с новых интерфейсов

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: ^net\.ipv4\.conf\.default\.send_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$).*net\.ipv4\.conf\.default\.send_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$)
- **Шаблоны:**
  - `^net\.ipv4\.conf\.default\.send_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$).*net\.ipv4\.conf\.default\.send_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$)`

**Команда:**

```bash
sysctl net.ipv4.conf.default.send_redirects
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.conf\.default\.send_redirects[[:space:]]*='
```

**Вывод (stdout + stderr):**

```text
net.ipv4.conf.default.send_redirects = 1
```

## 3.3.1.6 — Игнорирование некорректных ICMP-ответов

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: ^net\.ipv4\.icmp_ignore_bogus_error_responses[[:space:]]*=[[:space:]]*1([^0-9]|$).*net\.ipv4\.icmp_ignore_bogus_error_responses[[:space:]]*=[[:space:]]*1([^0-9]|$)
- **Шаблоны:**
  - `^net\.ipv4\.icmp_ignore_bogus_error_responses[[:space:]]*=[[:space:]]*1([^0-9]|$).*net\.ipv4\.icmp_ignore_bogus_error_responses[[:space:]]*=[[:space:]]*1([^0-9]|$)`

**Команда:**

```bash
sysctl net.ipv4.icmp_ignore_bogus_error_responses
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.icmp_ignore_bogus_error_responses[[:space:]]*='
```

**Вывод (stdout + stderr):**

```text
net.ipv4.icmp_ignore_bogus_error_responses = 1
```

## 3.3.1.7 — Игнорирование широковещательных ICMP echo-запросов

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: ^net\.ipv4\.icmp_echo_ignore_broadcasts[[:space:]]*=[[:space:]]*1([^0-9]|$).*net\.ipv4\.icmp_echo_ignore_broadcasts[[:space:]]*=[[:space:]]*1([^0-9]|$)
- **Шаблоны:**
  - `^net\.ipv4\.icmp_echo_ignore_broadcasts[[:space:]]*=[[:space:]]*1([^0-9]|$).*net\.ipv4\.icmp_echo_ignore_broadcasts[[:space:]]*=[[:space:]]*1([^0-9]|$)`

**Команда:**

```bash
sysctl net.ipv4.icmp_echo_ignore_broadcasts
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.icmp_echo_ignore_broadcasts[[:space:]]*='
```

**Вывод (stdout + stderr):**

```text
net.ipv4.icmp_echo_ignore_broadcasts = 1
```

## 3.3.1.8 — Запрет приёма ICMP redirect на всех интерфейсах

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: ^net\.ipv4\.conf\.all\.accept_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$).*net\.ipv4\.conf\.all\.accept_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$)
- **Шаблоны:**
  - `^net\.ipv4\.conf\.all\.accept_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$).*net\.ipv4\.conf\.all\.accept_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$)`

**Команда:**

```bash
sysctl net.ipv4.conf.all.accept_redirects
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.conf\.all\.accept_redirects[[:space:]]*='
```

**Вывод (stdout + stderr):**

```text
net.ipv4.conf.all.accept_redirects = 0
```

## 3.3.1.9 — Запрет приёма ICMP redirect на новых интерфейсах

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: ^net\.ipv4\.conf\.default\.accept_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$).*net\.ipv4\.conf\.default\.accept_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$)
- **Шаблоны:**
  - `^net\.ipv4\.conf\.default\.accept_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$).*net\.ipv4\.conf\.default\.accept_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$)`

**Команда:**

```bash
sysctl net.ipv4.conf.default.accept_redirects
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.conf\.default\.accept_redirects[[:space:]]*='
```

**Вывод (stdout + stderr):**

```text
net.ipv4.conf.default.accept_redirects = 1
```

## 3.3.1.10 — Запрет доверенных ICMP redirect на всех интерфейсах

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: ^net\.ipv4\.conf\.all\.secure_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$).*net\.ipv4\.conf\.all\.secure_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$)
- **Шаблоны:**
  - `^net\.ipv4\.conf\.all\.secure_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$).*net\.ipv4\.conf\.all\.secure_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$)`

**Команда:**

```bash
sysctl net.ipv4.conf.all.secure_redirects
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.conf\.all\.secure_redirects[[:space:]]*='
```

**Вывод (stdout + stderr):**

```text
net.ipv4.conf.all.secure_redirects = 1
```

## 3.3.1.11 — Запрет доверенных ICMP redirect на новых интерфейсах

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: ^net\.ipv4\.conf\.default\.secure_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$).*net\.ipv4\.conf\.default\.secure_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$)
- **Шаблоны:**
  - `^net\.ipv4\.conf\.default\.secure_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$).*net\.ipv4\.conf\.default\.secure_redirects[[:space:]]*=[[:space:]]*0([^0-9]|$)`

**Команда:**

```bash
sysctl net.ipv4.conf.default.secure_redirects
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.conf\.default\.secure_redirects[[:space:]]*='
```

**Вывод (stdout + stderr):**

```text
net.ipv4.conf.default.secure_redirects = 1
```

## 3.3.1.12 — Включение обратной фильтрации маршрута на всех интерфейсах

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** не найден обязательный шаблон: ^net\.ipv4\.conf\.all\.rp_filter[[:space:]]*=[[:space:]]*1([^0-9]|$).*net\.ipv4\.conf\.all\.rp_filter[[:space:]]*=[[:space:]]*1([^0-9]|$)
- **Шаблоны:**
  - `^net\.ipv4\.conf\.all\.rp_filter[[:space:]]*=[[:space:]]*1([^0-9]|$).*net\.ipv4\.conf\.all\.rp_filter[[:space:]]*=[[:space:]]*1([^0-9]|$)`

**Команда:**

```bash
sysctl net.ipv4.conf.all.rp_filter
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.conf\.all\.rp_filter[[:space:]]*='
```

**Вывод (stdout + stderr):**

```text
net.ipv4.conf.all.rp_filter = 2
net.ipv4.conf.all.rp_filter=2
```

## 3.3.1.13 — Включение обратной фильтрации маршрута для новых интерфейсов

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** не найден обязательный шаблон: ^net\.ipv4\.conf\.default\.rp_filter[[:space:]]*=[[:space:]]*1([^0-9]|$).*net\.ipv4\.conf\.default\.rp_filter[[:space:]]*=[[:space:]]*1([^0-9]|$)
- **Шаблоны:**
  - `^net\.ipv4\.conf\.default\.rp_filter[[:space:]]*=[[:space:]]*1([^0-9]|$).*net\.ipv4\.conf\.default\.rp_filter[[:space:]]*=[[:space:]]*1([^0-9]|$)`

**Команда:**

```bash
sysctl net.ipv4.conf.default.rp_filter
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.conf\.default\.rp_filter[[:space:]]*='
```

**Вывод (stdout + stderr):**

```text
net.ipv4.conf.default.rp_filter = 2
net.ipv4.conf.default.rp_filter=2
net.ipv4.conf.default.rp_filter = 2
```

## 3.3.1.14 — Запрет маршрутизации от источника на всех интерфейсах

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: ^net\.ipv4\.conf\.all\.accept_source_route[[:space:]]*=[[:space:]]*0([^0-9]|$).*net\.ipv4\.conf\.all\.accept_source_route[[:space:]]*=[[:space:]]*0([^0-9]|$)
- **Шаблоны:**
  - `^net\.ipv4\.conf\.all\.accept_source_route[[:space:]]*=[[:space:]]*0([^0-9]|$).*net\.ipv4\.conf\.all\.accept_source_route[[:space:]]*=[[:space:]]*0([^0-9]|$)`

**Команда:**

```bash
sysctl net.ipv4.conf.all.accept_source_route
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.conf\.all\.accept_source_route[[:space:]]*='
```

**Вывод (stdout + stderr):**

```text
net.ipv4.conf.all.accept_source_route = 0
```

## 3.3.1.15 — Запрет маршрутизации от источника для новых интерфейсов

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `^net\.ipv4\.conf\.default\.accept_source_route[[:space:]]*=[[:space:]]*0([^0-9]|$).*net\.ipv4\.conf\.default\.accept_source_route[[:space:]]*=[[:space:]]*0([^0-9]|$)`

**Команда:**

```bash
sysctl net.ipv4.conf.default.accept_source_route
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.conf\.default\.accept_source_route[[:space:]]*='
```

**Вывод (stdout + stderr):**

```text
net.ipv4.conf.default.accept_source_route = 0
net.ipv4.conf.default.accept_source_route = 0
```

## 3.3.1.16 — Журналирование martian-пакетов на всех интерфейсах

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: ^net\.ipv4\.conf\.all\.log_martians[[:space:]]*=[[:space:]]*1([^0-9]|$).*net\.ipv4\.conf\.all\.log_martians[[:space:]]*=[[:space:]]*1([^0-9]|$)
- **Шаблоны:**
  - `^net\.ipv4\.conf\.all\.log_martians[[:space:]]*=[[:space:]]*1([^0-9]|$).*net\.ipv4\.conf\.all\.log_martians[[:space:]]*=[[:space:]]*1([^0-9]|$)`

**Команда:**

```bash
sysctl net.ipv4.conf.all.log_martians
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.conf\.all\.log_martians[[:space:]]*='
```

**Вывод (stdout + stderr):**

```text
net.ipv4.conf.all.log_martians = 0
```

## 3.3.1.17 — Журналирование martian-пакетов для новых интерфейсов

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: ^net\.ipv4\.conf\.default\.log_martians[[:space:]]*=[[:space:]]*1([^0-9]|$).*net\.ipv4\.conf\.default\.log_martians[[:space:]]*=[[:space:]]*1([^0-9]|$)
- **Шаблоны:**
  - `^net\.ipv4\.conf\.default\.log_martians[[:space:]]*=[[:space:]]*1([^0-9]|$).*net\.ipv4\.conf\.default\.log_martians[[:space:]]*=[[:space:]]*1([^0-9]|$)`

**Команда:**

```bash
sysctl net.ipv4.conf.default.log_martians
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.conf\.default\.log_martians[[:space:]]*='
```

**Вывод (stdout + stderr):**

```text
net.ipv4.conf.default.log_martians = 0
```

## 3.3.1.18 — Включение SYN cookies против SYN-флуда

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: ^net\.ipv4\.tcp_syncookies[[:space:]]*=[[:space:]]*1([^0-9]|$).*net\.ipv4\.tcp_syncookies[[:space:]]*=[[:space:]]*1([^0-9]|$)
- **Шаблоны:**
  - `^net\.ipv4\.tcp_syncookies[[:space:]]*=[[:space:]]*1([^0-9]|$).*net\.ipv4\.tcp_syncookies[[:space:]]*=[[:space:]]*1([^0-9]|$)`

**Команда:**

```bash
sysctl net.ipv4.tcp_syncookies
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv4\.tcp_syncookies[[:space:]]*='
```

**Вывод (stdout + stderr):**

```text
net.ipv4.tcp_syncookies = 1
```

## 3.3.2.1 — Проверить IPv6 forwarding для всех интерфейсов

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: net\.ipv6\.conf\.all\.forwarding[[:space:]]*=[[:space:]]*0[[:space:]]+net\.ipv6\.conf\.all\.forwarding[[:space:]]*=[[:space:]]*0
- **Шаблоны:**
  - `net\.ipv6\.conf\.all\.forwarding[[:space:]]*=[[:space:]]*0[[:space:]]+net\.ipv6\.conf\.all\.forwarding[[:space:]]*=[[:space:]]*0`
  - `!net\.ipv6\.conf\.all\.forwarding[[:space:]]*=[[:space:]]*[1-9]`

**Команда:**

```bash
sysctl net.ipv6.conf.all.forwarding
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv6\.conf\.all\.forwarding[[:space:]]*='
```

**Вывод (stdout + stderr):**

```text
net.ipv6.conf.all.forwarding = 0
```

## 3.3.2.2 — Проверить IPv6 forwarding по умолчанию

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: net\.ipv6\.conf\.default\.forwarding[[:space:]]*=[[:space:]]*0[[:space:]]+net\.ipv6\.conf\.default\.forwarding[[:space:]]*=[[:space:]]*0
- **Шаблоны:**
  - `net\.ipv6\.conf\.default\.forwarding[[:space:]]*=[[:space:]]*0[[:space:]]+net\.ipv6\.conf\.default\.forwarding[[:space:]]*=[[:space:]]*0`
  - `!net\.ipv6\.conf\.default\.forwarding[[:space:]]*=[[:space:]]*[1-9]`

**Команда:**

```bash
sysctl net.ipv6.conf.default.forwarding
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv6\.conf\.default\.forwarding[[:space:]]*='
```

**Вывод (stdout + stderr):**

```text
net.ipv6.conf.default.forwarding = 0
```

## 3.3.2.3 — Проверить приём IPv6 redirect-сообщений на всех интерфейсах

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: net\.ipv6\.conf\.all\.accept_redirects[[:space:]]*=[[:space:]]*0[[:space:]]+net\.ipv6\.conf\.all\.accept_redirects[[:space:]]*=[[:space:]]*0
- **Шаблоны:**
  - `net\.ipv6\.conf\.all\.accept_redirects[[:space:]]*=[[:space:]]*0[[:space:]]+net\.ipv6\.conf\.all\.accept_redirects[[:space:]]*=[[:space:]]*0`
  - `!net\.ipv6\.conf\.all\.accept_redirects[[:space:]]*=[[:space:]]*[1-9]`

**Команда:**

```bash
sysctl net.ipv6.conf.all.accept_redirects
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv6\.conf\.all\.accept_redirects[[:space:]]*='
```

**Вывод (stdout + stderr):**

```text
net.ipv6.conf.all.accept_redirects = 1
```

## 3.3.2.4 — Проверить приём IPv6 redirect-сообщений по умолчанию

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: net\.ipv6\.conf\.default\.accept_redirects[[:space:]]*=[[:space:]]*0[[:space:]]+net\.ipv6\.conf\.default\.accept_redirects[[:space:]]*=[[:space:]]*0
- **Шаблоны:**
  - `net\.ipv6\.conf\.default\.accept_redirects[[:space:]]*=[[:space:]]*0[[:space:]]+net\.ipv6\.conf\.default\.accept_redirects[[:space:]]*=[[:space:]]*0`
  - `!net\.ipv6\.conf\.default\.accept_redirects[[:space:]]*=[[:space:]]*[1-9]`

**Команда:**

```bash
sysctl net.ipv6.conf.default.accept_redirects
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv6\.conf\.default\.accept_redirects[[:space:]]*='
```

**Вывод (stdout + stderr):**

```text
net.ipv6.conf.default.accept_redirects = 1
```

## 3.3.2.5 — Проверить source routing IPv6 на всех интерфейсах

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: net\.ipv6\.conf\.all\.accept_source_route[[:space:]]*=[[:space:]]*0[[:space:]]+net\.ipv6\.conf\.all\.accept_source_route[[:space:]]*=[[:space:]]*0
- **Шаблоны:**
  - `net\.ipv6\.conf\.all\.accept_source_route[[:space:]]*=[[:space:]]*0[[:space:]]+net\.ipv6\.conf\.all\.accept_source_route[[:space:]]*=[[:space:]]*0`
  - `!net\.ipv6\.conf\.all\.accept_source_route[[:space:]]*=[[:space:]]*[1-9]`

**Команда:**

```bash
sysctl net.ipv6.conf.all.accept_source_route
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv6\.conf\.all\.accept_source_route[[:space:]]*='
```

**Вывод (stdout + stderr):**

```text
net.ipv6.conf.all.accept_source_route = 0
```

## 3.3.2.6 — Проверить source routing IPv6 по умолчанию

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: net\.ipv6\.conf\.default\.accept_source_route[[:space:]]*=[[:space:]]*0[[:space:]]+net\.ipv6\.conf\.default\.accept_source_route[[:space:]]*=[[:space:]]*0
- **Шаблоны:**
  - `net\.ipv6\.conf\.default\.accept_source_route[[:space:]]*=[[:space:]]*0[[:space:]]+net\.ipv6\.conf\.default\.accept_source_route[[:space:]]*=[[:space:]]*0`
  - `!net\.ipv6\.conf\.default\.accept_source_route[[:space:]]*=[[:space:]]*[1-9]`

**Команда:**

```bash
sysctl net.ipv6.conf.default.accept_source_route
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv6\.conf\.default\.accept_source_route[[:space:]]*='
```

**Вывод (stdout + stderr):**

```text
net.ipv6.conf.default.accept_source_route = 0
```

## 3.3.2.7 — Проверить приём IPv6 router advertisements на всех интерфейсах

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: net\.ipv6\.conf\.all\.accept_ra[[:space:]]*=[[:space:]]*0[[:space:]]+net\.ipv6\.conf\.all\.accept_ra[[:space:]]*=[[:space:]]*0
- **Шаблоны:**
  - `net\.ipv6\.conf\.all\.accept_ra[[:space:]]*=[[:space:]]*0[[:space:]]+net\.ipv6\.conf\.all\.accept_ra[[:space:]]*=[[:space:]]*0`
  - `!net\.ipv6\.conf\.all\.accept_ra[[:space:]]*=[[:space:]]*[1-9]`

**Команда:**

```bash
sysctl net.ipv6.conf.all.accept_ra
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv6\.conf\.all\.accept_ra[[:space:]]*='
```

**Вывод (stdout + stderr):**

```text
net.ipv6.conf.all.accept_ra = 1
```

## 3.3.2.8 — Проверить приём IPv6 router advertisements по умолчанию

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: net\.ipv6\.conf\.default\.accept_ra[[:space:]]*=[[:space:]]*0[[:space:]]+net\.ipv6\.conf\.default\.accept_ra[[:space:]]*=[[:space:]]*0
- **Шаблоны:**
  - `net\.ipv6\.conf\.default\.accept_ra[[:space:]]*=[[:space:]]*0[[:space:]]+net\.ipv6\.conf\.default\.accept_ra[[:space:]]*=[[:space:]]*0`
  - `!net\.ipv6\.conf\.default\.accept_ra[[:space:]]*=[[:space:]]*[1-9]`

**Команда:**

```bash
sysctl net.ipv6.conf.default.accept_ra
systemd-analyze cat-config sysctl.d | grep -E '^[[:space:]]*net\.ipv6\.conf\.default\.accept_ra[[:space:]]*='
```

**Вывод (stdout + stderr):**

```text
net.ipv6.conf.default.accept_ra = 1
```

