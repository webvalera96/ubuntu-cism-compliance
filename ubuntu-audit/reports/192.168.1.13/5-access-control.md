# Отчёт проверки: 5 Access Control

- **Таблица:** 5 — 5 Access Control
- **Сформирован:** 2026-12-15 12:57:38 MSK
- **Хост:** `k3sw3` (Linux-5.15.0-202-generic-x86_64-with-glibc2.35)
- **Проверок:** 74
- **PASS:** 34 · **FAIL:** 39 · **REVIEW:** 1

> [!info] Обозначения
> **PASS** — проверка выполнена и условия выполнены. **FAIL** — условие не выполнено или найден запрещающий шаблон. **REVIEW** — команда выполнена, но нужна ручная оценка (организационная политика, `manual`-правило, таймаут или неоднозначный вывод). В любом случае в отчёте сохранён сырой вывод команды.

## Сводка

| ID | Проверка | Статус | Код | Правило / причина |
| --- | --- | --- | --- | --- |
| 5.1.1 | Права на конфиг SSH и drop-in файлы | FAIL | 0 | не найден обязательный шаблон: File:[[:space:]]+"/etc/ssh/sshd_config"[[:space:]]+Mode:[[:space:]]+"0[0-6]00"[[:space:]]+Owner:[[:space:]]+"root"[[:space:]]+Group:[[:space:]]+"root" |
| 5.1.2 | Права на приватные ключи хоста SSH | PASS | 0 | все условия выполнены |
| 5.1.3 | Права на публичные ключи хоста SSH | PASS | 0 | все условия выполнены |
| 5.1.4 | Ограничение доступа к SSH по пользователям | FAIL | 1 | не найден обязательный шаблон: (allowusers\|allowgroups\|denyusers\|denygroups)[[:space:]]+[^[:space:]]+ |
| 5.1.5 | Настройка баннера SSH и его содержимое | REVIEW | 1 | требуется ручная проверка по описанию/политике организации |
| 5.1.6 | Отсутствие слабых шифров SSH | FAIL | 0 | вывод не пустой |
| 5.1.7 | Таймауты неактивных SSH-соединений | FAIL | 0 | не найден обязательный шаблон: clientaliveinterval[[:space:]]+[1-9][0-9]*([[:space:]]\|$) |
| 5.1.8 | Отключение SSH-форвардинга | FAIL | 0 | не найден обязательный шаблон: disableforwarding[[:space:]]+yes([[:space:]]\|$) |
| 5.1.9 | Отключение GSSAPI-аутентификации SSH | PASS | 0 | все условия выполнены |
| 5.1.10 | Отключение HostbasedAuthentication в SSH | PASS | 0 | все условия выполнены |
| 5.1.11 | Игнорирование .rhosts в SSH | PASS | 0 | все условия выполнены |
| 5.1.12 | Отсутствие слабых алгоритмов обмена ключами | PASS | 1 | вывод пустой |
| 5.1.13 | Время ожидания входа LoginGraceTime | FAIL | 0 | не найден обязательный шаблон: logingracetime[[:space:]]+([1-9]\|[1-5][0-9]\|60)([[:space:]]\|$) |
| 5.1.14 | Уровень логирования SSH LogLevel | PASS | 0 | все условия выполнены |
| 5.1.15 | Отсутствие слабых MAC-алгоритмов SSH | FAIL | 0 | вывод не пустой |
| 5.1.16 | Лимит попыток аутентификации MaxAuthTries | FAIL | 0 | не найден обязательный шаблон: maxauthtries[[:space:]]+[1-4]([[:space:]]\|$) |
| 5.1.17 | Лимит одновременных подключений MaxStartups | FAIL | 0 | вывод не пустой |
| 5.1.18 | Лимит сессий на соединение MaxSessions | PASS | 2 | все условия выполнены |
| 5.1.19 | Запрет входа с пустым паролем | PASS | 0 | все условия выполнены |
| 5.1.20 | Запрет прямого входа root по SSH | FAIL | 0 | не найден обязательный шаблон: permitrootlogin[[:space:]]+no([[:space:]]\|$) |
| 5.1.21 | Отключение PermitUserEnvironment в SSH | PASS | 0 | все условия выполнены |
| 5.1.22 | Включение UsePAM в SSH | PASS | 0 | все условия выполнены |
| 5.1.23 | Постквантовые алгоритмы обмена ключами SSH | PASS | 0 | все условия выполнены |
| 5.1.24 | Привязка ListenAddress к сетевым интерфейсам | FAIL | 0 | не найден обязательный шаблон: listenaddress[[:space:]]+(10\.[0-9]+\.[0-9]+\.[0-9]+\|192\.168\.[0-9]+\.[0-9]+\|172\.(1[6-9]\|2[0-9]\|3[01])\.[0-9]+\.[0-9]+) |
| 5.2.1 | Установлен sudo или sudo-ldap | PASS | 1 | все условия выполнены |
| 5.2.2 | sudo требует псевдотерминал (use_pty) | PASS | 1 | все условия выполнены |
| 5.2.3 | Настроен отдельный лог sudo | FAIL | 2 | не найден обязательный шаблон: Defaults[[:space:]].*logfile[[:space:]]*= |
| 5.2.4 | Пароль обязателен при повышении привилегий | PASS | 1 | вывод пустой |
| 5.2.5 | Повторная аутентификация не отключена глобально | PASS | 1 | вывод пустой |
| 5.2.6 | Настроен тайм-аут sudo timestamp_timeout | PASS | 0 | все условия выполнены |
| 5.2.7 | Доступ к команде su ограничен | FAIL | 1 | не найден обязательный шаблон: pam_wheel\.so[[:space:]].*use_uid |
| 5.3.1.1 | Установлена актуальная версия libpam-runtime | PASS | 1 | все условия выполнены |
| 5.3.1.2 | Установлена актуальная версия libpam-modules | PASS | 1 | все условия выполнены |
| 5.3.1.3 | Установлена актуальная версия libpam-pwquality | FAIL | 1 | не найден обязательный шаблон: libpam-pwquality is installed |
| 5.3.1.4 | Установлена актуальная версия cracklib-runtime | FAIL | 1 | не найден обязательный шаблон: cracklib-runtime is installed |
| 5.3.2.1 | Модуль pam_unix включён в стек PAM | PASS | 0 | все условия выполнены |
| 5.3.2.2 | Модуль pam_faillock включён | FAIL | 1 | не найден обязательный шаблон: common-auth:.*pam_faillock\.so |
| 5.3.2.3 | Модуль pam_pwquality включён | FAIL | 1 | не найден обязательный шаблон: common-password:.*pam_pwquality\.so |
| 5.3.2.4 | Модуль pam_pwhistory включён | FAIL | 1 | не найден обязательный шаблон: common-password:.*pam_pwhistory\.so |
| 5.3.3.1.1 | Настроено число попыток до блокировки | FAIL | 1 | не найден обязательный шаблон: deny[[:space:]]*=[[:space:]]*[1-5]([^0-9]\|$) |
| 5.3.3.1.2 | Настроено время разблокировки после блокировки | FAIL | 1 | не найден обязательный шаблон: unlock_time[[:space:]]*=[[:space:]]*(0\|9[0-9][0-9]\|[1-9][0-9]{3,})([^0-9]\|$) |
| 5.3.3.1.3 | Блокировка по неудачным попыткам включает root | FAIL | 1 | не найден обязательный шаблон: (even_deny_root\|root_unlock_time[[:space:]]*=[[:space:]]*([6-9][0-9]\|[1-9][0-9]{2,})([^0-9]\|$)) |
| 5.3.3.2.1 | Настроено число изменённых символов difok | FAIL | 1 | не найден обязательный шаблон: difok[[:space:]]*=[[:space:]]*([2-9]\|[1-9][0-9]+)([^0-9]\|$) |
| 5.3.3.2.2 | Настроена минимальная длина пароля minlen | FAIL | 1 | не найден обязательный шаблон: minlen[[:space:]]*=[[:space:]]*(1[4-9]\|[2-9][0-9]\|[1-9][0-9]{2,})([^0-9]\|$) |
| 5.3.3.2.3 | Настроена сложность пароля | FAIL | 1 | не найден обязательный шаблон: (minclass\|[dulo]credit)[[:space:]]*= |
| 5.3.3.2.4 | Ограничен повтор одинаковых символов maxrepeat | FAIL | 1 | не найден обязательный шаблон: maxrepeat[[:space:]]*=[[:space:]]*[1-3]([^0-9]\|$) |
| 5.3.3.2.5 | Ограничены последовательные символы maxsequence | FAIL | 1 | не найден обязательный шаблон: maxsequence[[:space:]]*=[[:space:]]*[1-3]([^0-9]\|$) |
| 5.3.3.2.6 | Включена проверка пароля по словарю | PASS | 1 | вывод пустой |
| 5.3.3.2.7 | Проверка качества паролей применяется принудительно | PASS | 1 | вывод пустой |
| 5.3.3.2.8 | Качество пароля проверяется и для root | FAIL | 2 | не найден обязательный шаблон: enforce_for_root |
| 5.3.3.3.1 | Настроен размер истории паролей remember | FAIL | 2 | не найден обязательный шаблон: remember[[:space:]]*=[[:space:]]*(2[4-9]\|[3-9][0-9]\|[1-9][0-9]{2,})([^0-9]\|$) |
| 5.3.3.3.2 | История паролей применяется и к root | FAIL | 2 | не найден обязательный шаблон: enforce_for_root |
| 5.3.3.3.3 | pam_pwhistory использует use_authtok | FAIL | 2 | не найден обязательный шаблон: use_authtok |
| 5.3.3.4.1 | pam_unix не разрешает пустой пароль (nullok) | FAIL | 0 | вывод не пустой |
| 5.3.3.4.2 | pam_unix не использует remember | PASS | 1 | вывод пустой |
| 5.3.3.4.3 | pam_unix использует сильный алгоритм хеширования | PASS | 0 | все условия выполнены |
| 5.3.3.4.4 | pam_unix использует use_authtok | FAIL | 1 | не найден обязательный шаблон: pam_unix\.so.*use_authtok |
| 5.4.1.1 | Максимальный срок действия пароля | FAIL | 0 | не найден обязательный шаблон: PASS_MAX_DAYS[[:space:]]+([1-9][0-9]?\|[1-2][0-9]{2}\|3[0-5][0-9]\|36[0-5])([^0-9]\|$) |
| 5.4.1.2 | Минимальный срок между сменой пароля | FAIL | 0 | не найден обязательный шаблон: PASS_MIN_DAYS[[:space:]]+[1-9][0-9]*([^0-9]\|$) |
| 5.4.1.3 | Срок предупреждения об истечении пароля | PASS | 0 | все условия выполнены |
| 5.4.1.4 | Алгоритм хеширования паролей | PASS | 0 | все условия выполнены |
| 5.4.1.5 | Блокировка неактивных учётных записей | FAIL | 0 | не найден обязательный шаблон: INACTIVE=([0-9]\|[1-3][0-9]\|4[0-5])([^0-9]\|$) |
| 5.4.1.6 | Дата последней смены пароля в прошлом | PASS | 0 | вывод пустой |
| 5.4.2.1 | Только root имеет UID 0 | PASS | 0 | все условия выполнены |
| 5.4.2.2 | Только root имеет первичный GID 0 | PASS | 0 | все условия выполнены |
| 5.4.2.3 | Только группа root имеет GID 0 | PASS | 0 | все условия выполнены |
| 5.4.2.4 | Пароль или блокировка root | PASS | 0 | все условия выполнены |
| 5.4.2.5 | Целостность PATH пользователя root | PASS | 0 | в выводе команды обнаружен PASS |
| 5.4.2.6 | Umask пользователя root | PASS | 1 | вывод пустой |
| 5.4.2.7 | Системные учётные записи без оболочки входа | FAIL | 0 | вывод не пустой |
| 5.4.2.8 | Блокировка учётных записей без оболочки | FAIL | 0 | вывод не пустой |
| 5.4.3.1 | Отсутствие nologin в списке оболочек | PASS | 1 | вывод пустой |
| 5.4.3.2 | Тайм-аут бездействия оболочки TMOUT | FAIL | 0 | в выводе команды обнаружен FAIL |
| 5.4.3.3 | Системный umask по умолчанию | FAIL | 0 | не найден обязательный шаблон: /etc/profile\.d/[^[:space:]]+:umask[[:space:]]+([0-7]?[2367]7)([^0-9]\|$) |

## 5.1.1 — Права на конфиг SSH и drop-in файлы

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** не найден обязательный шаблон: File:[[:space:]]+"/etc/ssh/sshd_config"[[:space:]]+Mode:[[:space:]]+"0[0-6]00"[[:space:]]+Owner:[[:space:]]+"root"[[:space:]]+Group:[[:space:]]+"root"
- **Шаблоны:**
  - `File:[[:space:]]+"/etc/ssh/sshd_config"[[:space:]]+Mode:[[:space:]]+"0[0-6]00"[[:space:]]+Owner:[[:space:]]+"root"[[:space:]]+Group:[[:space:]]+"root"`
  - `!Mode:[[:space:]]+"(0[0-7][1-7][0-7]|0[0-7][0-7][1-7]|[1-7][0-7]{3}|07[0-7]{2})"`
  - `!Owner:[[:space:]]+"([^r]|r[^o]|ro[^o]|roo[^t]|root[^"])`
  - `!Group:[[:space:]]+"([^r]|r[^o]|ro[^o]|roo[^t]|root[^"])`

**Команда:**

```bash
stat -Lc 'File: "%n" Mode: "%#a"  Owner: "%U" Group: "%G"' /etc/ssh/sshd_config
find /etc/ssh/sshd_config.d/ -xdev -mount -type f -name '*.conf' \( -perm /077 -o ! -user root -o ! -group root \) -exec stat -Lc 'File: "%n" Mode: "%#a"  Owner: "%U" Group: "%G"' {} +
```

**Вывод (stdout + stderr):**

```text
File: "/etc/ssh/sshd_config" Mode: "0644"  Owner: "root" Group: "root"
```

## 5.1.2 — Права на приватные ключи хоста SSH

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `File:[[:space:]]+"[^"]+"[[:space:]]+Mode:[[:space:]]+"0[0-6]00"[[:space:]]+Owner:[[:space:]]+"root"[[:space:]]+Group:[[:space:]]+"root"`
  - `!Mode:[[:space:]]+"(0[0-7][1-7][0-7]|0[0-7][0-7][1-7]|[1-7][0-7]{3}|07[0-7]{2})"`
  - `!Owner:[[:space:]]+"([^r]|r[^o]|ro[^o]|roo[^t]|root[^"])`
  - `!Group:[[:space:]]+"([^r]|r[^o]|ro[^o]|roo[^t]|root[^"])`

**Команда:**

```bash
l_sshd_cmd="$(readlink -e /usr/sbin/sshd || readlink -e /sbin/sshd)"
l_keygen="$(readlink -e /usr/bin/ssh-keygen || readlink -e /bin/ssh-keygen)"
l_sshd_config="$(readlink -e /etc/ssh/sshd_config)"
l_sshd_args=(-T)
grep -qiE '^\s*Match\s+(User|Group|Host|LocalAddress|LocalPort|Address)' "$l_sshd_config" 2>/dev/null && l_sshd_args+=(-C "user=root,host=localhost,addr=127.0.0.1")
mapfile -t l_hostkeys < <("$l_sshd_cmd" "${l_sshd_args[@]}" 2>/dev/null | awk '$1=="hostkey"{print $2}')
for l_file in "${l_hostkeys[@]}"; do "$l_keygen" -lf "$l_file" &>/dev/null && stat -Lc 'File: "%n" Mode: "%#a" Owner: "%U" Group: "%G"' "$l_file"; done
```

**Вывод (stdout + stderr):**

```text
File: "/etc/ssh/ssh_host_rsa_key" Mode: "0600" Owner: "root" Group: "root"
File: "/etc/ssh/ssh_host_ecdsa_key" Mode: "0600" Owner: "root" Group: "root"
File: "/etc/ssh/ssh_host_ed25519_key" Mode: "0600" Owner: "root" Group: "root"
```

## 5.1.3 — Права на публичные ключи хоста SSH

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `File:[[:space:]]+"[^"]+\.pub"[[:space:]]+Mode:[[:space:]]+"0[0-6][0-4][0-4]"[[:space:]]+Owner:[[:space:]]+"root"[[:space:]]+Group:[[:space:]]+"root"`
  - `!Mode:[[:space:]]+"(0[0-7][5-7][0-7]|0[0-7][0-7][5-7]|[1-7][0-7]{3}|07[0-7]{2})"`
  - `!Owner:[[:space:]]+"([^r]|r[^o]|ro[^o]|roo[^t]|root[^"])`
  - `!Group:[[:space:]]+"([^r]|r[^o]|ro[^o]|roo[^t]|root[^"])`

**Команда:**

```bash
l_sshd_cmd="$(readlink -e /usr/sbin/sshd || readlink -e /sbin/sshd)"
l_keygen="$(readlink -e /usr/bin/ssh-keygen || readlink -e /bin/ssh-keygen)"
l_sshd_config="$(readlink -e /etc/ssh/sshd_config)"
l_sshd_args=(-T)
grep -qiE '^\s*Match\s+(User|Group|Host|LocalAddress|LocalPort|Address)' "$l_sshd_config" 2>/dev/null && l_sshd_args+=(-C "user=root,host=localhost,addr=127.0.0.1")
mapfile -t l_hostkeys < <("$l_sshd_cmd" "${l_sshd_args[@]}" 2>/dev/null | awk '$1=="hostkey" {print $2".pub"}' 2>/dev/null)
for l_file in "${l_hostkeys[@]}"; do "$l_keygen" -lf "$l_file" &>/dev/null && stat -Lc 'File: "%n" Mode: "%#a" Owner: "%U" Group: "%G"' "$l_file"; done
```

**Вывод (stdout + stderr):**

```text
File: "/etc/ssh/ssh_host_rsa_key.pub" Mode: "0644" Owner: "root" Group: "root"
File: "/etc/ssh/ssh_host_ecdsa_key.pub" Mode: "0644" Owner: "root" Group: "root"
File: "/etc/ssh/ssh_host_ed25519_key.pub" Mode: "0644" Owner: "root" Group: "root"
```

## 5.1.4 — Ограничение доступа к SSH по пользователям

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: (allowusers|allowgroups|denyusers|denygroups)[[:space:]]+[^[:space:]]+
- **Шаблоны:**
  - `(allowusers|allowgroups|denyusers|denygroups)[[:space:]]+[^[:space:]]+`

**Команда:**

```bash
sshd -T | grep -Pi -- '^\h*(allow|deny)(users|groups)\h+\H+'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 5.1.5 — Настройка баннера SSH и его содержимое

- **Статус:** REVIEW
- **Режим:** manual
- **Код возврата:** 1
- **Причина / правило:** требуется ручная проверка по описанию/политике организации

**Команда:**

```bash
sshd -T | grep -Pi -- '^banner\h+\/\H+'
[ -e "$(sshd -T | awk '$1 == "banner" {print $2}')" ] && cat "$(sshd -T | awk '$1 == "banner" {print $2}')"
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 5.1.6 — Отсутствие слабых шифров SSH

- **Статус:** FAIL
- **Режим:** empty
- **Код возврата:** 0
- **Причина / правило:** вывод не пустой

**Команда:**

```bash
sshd -T | grep -Pi -- '^ciphers\h+\"?([^#\n\r]+,)?((3des|blowfish|cast128|aes(128|192|256))-cbc|arcfour(128|256)?|rijndael-cbc@lysator\.liu\.se)\b'
sshd -T 2>&1 | awk '($1=="ciphers" && $2~/chacha20-poly1305@openssh\.com/){print}'
```

**Вывод (stdout + stderr):**

```text
ciphers chacha20-poly1305@openssh.com,aes128-ctr,aes192-ctr,aes256-ctr,aes128-gcm@openssh.com,aes256-gcm@openssh.com
```

## 5.1.7 — Таймауты неактивных SSH-соединений

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** не найден обязательный шаблон: clientaliveinterval[[:space:]]+[1-9][0-9]*([[:space:]]|$)
- **Шаблоны:**
  - `clientaliveinterval[[:space:]]+[1-9][0-9]*([[:space:]]|$)`
  - `clientalivecountmax[[:space:]]+[1-9][0-9]*([[:space:]]|$)`

**Команда:**

```bash
sshd -T | grep -Pi -- '(clientaliveinterval|clientalivecountmax)'
```

**Вывод (stdout + stderr):**

```text
clientaliveinterval 0
clientalivecountmax 3
```

## 5.1.8 — Отключение SSH-форвардинга

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** не найден обязательный шаблон: disableforwarding[[:space:]]+yes([[:space:]]|$)
- **Шаблоны:**
  - `disableforwarding[[:space:]]+yes([[:space:]]|$)`

**Команда:**

```bash
sshd -T | grep disableforwarding
```

**Вывод (stdout + stderr):**

```text
disableforwarding no
```

## 5.1.9 — Отключение GSSAPI-аутентификации SSH

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `gssapiauthentication[[:space:]]+no([[:space:]]|$)`

**Команда:**

```bash
sshd -T | grep gssapiauthentication
```

**Вывод (stdout + stderr):**

```text
gssapiauthentication no
```

## 5.1.10 — Отключение HostbasedAuthentication в SSH

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `hostbasedauthentication[[:space:]]+no([[:space:]]|$)`

**Команда:**

```bash
sshd -T | grep hostbasedauthentication
```

**Вывод (stdout + stderr):**

```text
hostbasedauthentication no
```

## 5.1.11 — Игнорирование .rhosts в SSH

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `ignorerhosts[[:space:]]+yes([[:space:]]|$)`

**Команда:**

```bash
sshd -T | grep ignorerhosts
```

**Вывод (stdout + stderr):**

```text
ignorerhosts yes
```

## 5.1.12 — Отсутствие слабых алгоритмов обмена ключами

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
sshd -T | grep -Pi -- 'kexalgorithms\h+([^#\n\r]+,)?(diffie-hellman-group1-sha1|diffie-hellman-group14-sha1|diffie-hellman-group-exchange-sha1)\b'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 5.1.13 — Время ожидания входа LoginGraceTime

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** не найден обязательный шаблон: logingracetime[[:space:]]+([1-9]|[1-5][0-9]|60)([[:space:]]|$)
- **Шаблоны:**
  - `logingracetime[[:space:]]+([1-9]|[1-5][0-9]|60)([[:space:]]|$)`

**Команда:**

```bash
sshd -T | grep logingracetime
```

**Вывод (stdout + stderr):**

```text
logingracetime 120
```

## 5.1.14 — Уровень логирования SSH LogLevel

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `loglevel[[:space:]]+(verbose|info)([[:space:]]|$)`

**Команда:**

```bash
sshd -T | grep loglevel
```

**Вывод (stdout + stderr):**

```text
loglevel INFO
```

## 5.1.15 — Отсутствие слабых MAC-алгоритмов SSH

- **Статус:** FAIL
- **Режим:** empty
- **Код возврата:** 0
- **Причина / правило:** вывод не пустой

**Команда:**

```bash
sshd -T | grep -Pi -- 'macs\h+([^#\n\r]+,)?(hmac-md5|hmac-md5-96|hmac-ripemd160|hmac-sha1-96|umac-64@openssh\.com|hmac-md5-etm@openssh\.com|hmac-md5-96-etm@openssh\.com|hmac-ripemd160-etm@openssh\.com|hmac-sha1-96-etm@openssh\.com|umac-64-etm@openssh\.com|umac-128-etm@openssh\.com)\b'
```

**Вывод (stdout + stderr):**

```text
macs umac-64-etm@openssh.com,umac-128-etm@openssh.com,hmac-sha2-256-etm@openssh.com,hmac-sha2-512-etm@openssh.com,hmac-sha1-etm@openssh.com,umac-64@openssh.com,umac-128@openssh.com,hmac-sha2-256,hmac-sha2-512,hmac-sha1
```

## 5.1.16 — Лимит попыток аутентификации MaxAuthTries

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** не найден обязательный шаблон: maxauthtries[[:space:]]+[1-4]([[:space:]]|$)
- **Шаблоны:**
  - `maxauthtries[[:space:]]+[1-4]([[:space:]]|$)`

**Команда:**

```bash
sshd -T | grep maxauthtries
```

**Вывод (stdout + stderr):**

```text
maxauthtries 6
```

## 5.1.17 — Лимит одновременных подключений MaxStartups

- **Статус:** FAIL
- **Режим:** empty
- **Код возврата:** 0
- **Причина / правило:** вывод не пустой

**Команда:**

```bash
sshd -T | awk '$1 ~ /^\s*maxstartups/{split($2, a, ":");{if(a[1] > 10 || a[2] > 30 || a[3] > 60) print $0}}'
```

**Вывод (stdout + stderr):**

```text
maxstartups 10:30:100
```

## 5.1.18 — Лимит сессий на соединение MaxSessions

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `maxsessions[[:space:]]+([1-9]|10)([[:space:]]|$)`
  - `!maxsessions[[:space:]]+(1[1-9]|[2-9][0-9]|[1-9][0-9][0-9]+)`

**Команда:**

```bash
sshd -T | grep maxsessions
grep -Psi -- '^\h*MaxSessions\h+\"?(1[1-9]|[2-9][0-9]|[1-9][0-9][0-9]+)\b' /etc/ssh/sshd_config /etc/ssh/sshd_config.d/*.conf
```

**Вывод (stdout + stderr):**

```text
maxsessions 10
```

## 5.1.19 — Запрет входа с пустым паролем

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `permitemptypasswords[[:space:]]+no([[:space:]]|$)`

**Команда:**

```bash
sshd -T | grep permitemptypasswords
```

**Вывод (stdout + stderr):**

```text
permitemptypasswords no
```

## 5.1.20 — Запрет прямого входа root по SSH

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** не найден обязательный шаблон: permitrootlogin[[:space:]]+no([[:space:]]|$)
- **Шаблоны:**
  - `permitrootlogin[[:space:]]+no([[:space:]]|$)`

**Команда:**

```bash
sshd -T | grep permitrootlogin
```

**Вывод (stdout + stderr):**

```text
permitrootlogin without-password
```

## 5.1.21 — Отключение PermitUserEnvironment в SSH

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `permituserenvironment[[:space:]]+no([[:space:]]|$)`

**Команда:**

```bash
sshd -T | grep permituserenvironment
```

**Вывод (stdout + stderr):**

```text
permituserenvironment no
```

## 5.1.22 — Включение UsePAM в SSH

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `usepam[[:space:]]+yes([[:space:]]|$)`

**Команда:**

```bash
sshd -T | grep usepam
```

**Вывод (stdout + stderr):**

```text
usepam yes
```

## 5.1.23 — Постквантовые алгоритмы обмена ключами SSH

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `sntrup761x25519-sha512`
  - `(mlkem768x25519-sha256|(^|[[:space:]])([1-8]\.[0-9]+|9\.[0-8])([[:space:]]|$))`

**Команда:**

```bash
"$(readlink -e /usr/sbin/sshd || readlink -e /sbin/sshd)" -V 2>&1 | grep -Psio 'openssh_\d+\.\d+' | awk -F'_' '{print $2}'
"$(readlink -e /usr/sbin/sshd || readlink -e /sbin/sshd)" -T | awk '($1=="kexalgorithms" && $2~/sntrup761x25519-sha512/) {print $2}'
"$(readlink -e /usr/sbin/sshd || readlink -e /sbin/sshd)" -T | awk '($1=="kexalgorithms" && $2~/mlkem768x25519-sha256/) {print $2}'
```

**Вывод (stdout + stderr):**

```text
8.9
curve25519-sha256,curve25519-sha256@libssh.org,ecdh-sha2-nistp256,ecdh-sha2-nistp384,ecdh-sha2-nistp521,sntrup761x25519-sha512@openssh.com,diffie-hellman-group-exchange-sha256,diffie-hellman-group16-sha512,diffie-hellman-group18-sha512,diffie-hellman-group14-sha256
```

## 5.1.24 — Привязка ListenAddress к сетевым интерфейсам

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** не найден обязательный шаблон: listenaddress[[:space:]]+(10\.[0-9]+\.[0-9]+\.[0-9]+|192\.168\.[0-9]+\.[0-9]+|172\.(1[6-9]|2[0-9]|3[01])\.[0-9]+\.[0-9]+)
- **Шаблоны:**
  - `listenaddress[[:space:]]+(10\.[0-9]+\.[0-9]+\.[0-9]+|192\.168\.[0-9]+\.[0-9]+|172\.(1[6-9]|2[0-9]|3[01])\.[0-9]+\.[0-9]+)`
  - `!listenaddress[[:space:]]+0\.0\.0\.0`
  - `!listenaddress[[:space:]]+\[::\]`

**Команда:**

```bash
sshd -T | grep listenaddress
```

**Вывод (stdout + stderr):**

```text
listenaddress [::]:22
listenaddress 0.0.0.0:22
```

## 5.2.1 — Установлен sudo или sudo-ldap

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `sudo(-ldap)? is installed`

**Команда:**

```bash
dpkg-query -s sudo &>/dev/null && echo "sudo is installed"
dpkg-query -s sudo-ldap &>/dev/null && echo "sudo-ldap is installed"
```

**Вывод (stdout + stderr):**

```text
sudo is installed
```

## 5.2.2 — sudo требует псевдотерминал (use_pty)

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `Defaults[[:space:]]+([^[:space:]]+,[[:space:]]*)*use_pty([^[:alnum:]_]|$)`
  - `!!use_pty`

**Команда:**

```bash
grep -rPi -- '^\h*Defaults\h+([^#\n\r]+,\h*)?use_pty\b' /etc/sudoers*
grep -rPi -- '^\h*Defaults\h+([^#\n\r]+,\h*)?!use_pty\b' /etc/sudoers*
```

**Вывод (stdout + stderr):**

```text
/etc/sudoers:Defaults	use_pty
```

## 5.2.3 — Настроен отдельный лог sudo

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** не найден обязательный шаблон: Defaults[[:space:]].*logfile[[:space:]]*=
- **Шаблоны:**
  - `Defaults[[:space:]].*logfile[[:space:]]*=`

**Команда:**

```bash
grep -rPsi -- '^\h*Defaults\h+([^#]+,\h*)?logfile\h*=\h*(\"|\')?\H+(\"|\')?(,\h*\H+\h*)*\h*(#.*)?$' /etc/sudoers*
```

**Вывод (stdout + stderr):**

```text
bash: -c: line 1: syntax error near unexpected token `)'
bash: -c: line 1: `grep -rPsi -- '^\h*Defaults\h+([^#]+,\h*)?logfile\h*=\h*(\"|\')?\H+(\"|\')?(,\h*\H+\h*)*\h*(#.*)?$' /etc/sudoers*'
```

## 5.2.4 — Пароль обязателен при повышении привилегий

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
grep -r "^[^#].*NOPASSWD" /etc/sudoers*
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 5.2.5 — Повторная аутентификация не отключена глобально

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
grep -r '^[^#].*\!authenticate' /etc/sudoers*
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 5.2.6 — Настроен тайм-аут sudo timestamp_timeout

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `Authentication timestamp timeout:[[:space:]]+(0|[1-9]|1[0-5])\.[0-9]+[[:space:]]+minutes`
  - `!Authentication timestamp timeout:[[:space:]]+-`

**Команда:**

```bash
grep -roP "timestamp_timeout=\K[0-9]*" /etc/sudoers*
sudo -V | grep -Psi -- 'timestamp\h+timeout\b'
```

**Вывод (stdout + stderr):**

```text
Authentication timestamp timeout: 15.0 minutes
```

## 5.2.7 — Доступ к команде su ограничен

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: pam_wheel\.so[[:space:]].*use_uid
- **Шаблоны:**
  - `pam_wheel\.so[[:space:]].*use_uid`
  - `group=[^[:space:]]+`
  - `[^[:space:]:]+:x:[0-9]+:([[:space:]]|$)`
  - `![^[:space:]:]+:x:[0-9]+:[^[:space:]]`

**Команда:**

```bash
grep -Pi '^\h*auth\h+(?:required|requisite)\h+pam_wheel\.so\h+(?:[^#\n\r]+\h+)?((?!\2)(use_uid\b|group=\H+\b))\h+(?:[^#\n\r]+\h+)?((?!\1)(use_uid\b|group=\H+\b))(\h+.*)?$' /etc/pam.d/su
grep <group_name> /etc/group
```

**Вывод (stdout + stderr):**

```text
bash: line 2: group_name: No such file or directory
```

## 5.3.1.1 — Установлена актуальная версия libpam-runtime

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `libpam-runtime is installed`
  - `!libpam-runtime/.*upgradable`

**Команда:**

```bash
dpkg-query -s libpam-runtime &>/dev/null && echo "libpam-runtime is installed"
apt list --upgradable 2>&1 | grep -P '^libpam-runtime\b'
```

**Вывод (stdout + stderr):**

```text
libpam-runtime is installed
```

## 5.3.1.2 — Установлена актуальная версия libpam-modules

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `libpam-modules is installed`
  - `!libpam-modules/.*upgradable`

**Команда:**

```bash
dpkg-query -s libpam-modules &>/dev/null && echo "libpam-modules is installed"
apt list --upgradable 2>&1 | grep -P '^libpam-modules\b'
```

**Вывод (stdout + stderr):**

```text
libpam-modules is installed
```

## 5.3.1.3 — Установлена актуальная версия libpam-pwquality

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: libpam-pwquality is installed
- **Шаблоны:**
  - `libpam-pwquality is installed`
  - `!libpam-pwquality/.*upgradable`

**Команда:**

```bash
dpkg-query -s libpam-pwquality &>/dev/null && echo "libpam-pwquality is installed"
apt list --upgradable 2>&1 | grep -P '^libpam-pwquality\b'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 5.3.1.4 — Установлена актуальная версия cracklib-runtime

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: cracklib-runtime is installed
- **Шаблоны:**
  - `cracklib-runtime is installed`
  - `!cracklib-runtime/.*upgradable`

**Команда:**

```bash
dpkg-query -s cracklib-runtime &>/dev/null && echo "cracklib-runtime is installed"
apt list --upgradable 2>&1 | grep -P '^cracklib-runtime\b'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 5.3.2.1 — Модуль pam_unix включён в стек PAM

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `common-account:.*pam_unix\.so`
  - `common-auth:.*pam_unix\.so`
  - `common-password:.*pam_unix\.so`

**Команда:**

```bash
grep -PH -- '\bpam_unix\.so\b' /etc/pam.d/common-{account,auth,password,session,session-noninteractive}
```

**Вывод (stdout + stderr):**

```text
/etc/pam.d/common-account:account	[success=1 new_authtok_reqd=done default=ignore]	pam_unix.so 
/etc/pam.d/common-auth:auth	[success=1 default=ignore]	pam_unix.so nullok
/etc/pam.d/common-password:password	[success=1 default=ignore]	pam_unix.so obscure yescrypt
/etc/pam.d/common-session:session	required	pam_unix.so 
/etc/pam.d/common-session-noninteractive:session	required	pam_unix.so 
```

## 5.3.2.2 — Модуль pam_faillock включён

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: common-auth:.*pam_faillock\.so
- **Шаблоны:**
  - `common-auth:.*pam_faillock\.so`
  - `common-account:.*pam_faillock\.so`

**Команда:**

```bash
grep -P -- '\bpam_faillock\.so\b' /etc/pam.d/common-{auth,account}
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 5.3.2.3 — Модуль pam_pwquality включён

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: common-password:.*pam_pwquality\.so
- **Шаблоны:**
  - `common-password:.*pam_pwquality\.so`

**Команда:**

```bash
grep -P -- '\bpam_pwquality\.so\b' /etc/pam.d/common-password
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 5.3.2.4 — Модуль pam_pwhistory включён

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: common-password:.*pam_pwhistory\.so
- **Шаблоны:**
  - `common-password:.*pam_pwhistory\.so`

**Команда:**

```bash
grep -P -- '\bpam_pwhistory\.so\b' /etc/pam.d/common-password
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 5.3.3.1.1 — Настроено число попыток до блокировки

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: deny[[:space:]]*=[[:space:]]*[1-5]([^0-9]|$)
- **Шаблоны:**
  - `deny[[:space:]]*=[[:space:]]*[1-5]([^0-9]|$)`
  - `!common-auth:.*deny[[:space:]]*=[[:space:]]*(0|[6-9]|[1-9][0-9]+)([^0-9]|$)`

**Команда:**

```bash
grep -Pi -- '^\h*deny\h*=\h*[1-5]\b' /etc/security/faillock.conf
grep -Pi -- '^\h*auth\h+(requisite|required|sufficient)\h+pam_faillock\.so\h+([^#\n\r]+\h+)?deny\h*=\h*(0|[6-9]|[1-9][0-9]+)\b' /etc/pam.d/common-auth
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 5.3.3.1.2 — Настроено время разблокировки после блокировки

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: unlock_time[[:space:]]*=[[:space:]]*(0|9[0-9][0-9]|[1-9][0-9]{3,})([^0-9]|$)
- **Шаблоны:**
  - `unlock_time[[:space:]]*=[[:space:]]*(0|9[0-9][0-9]|[1-9][0-9]{3,})([^0-9]|$)`
  - `!common-auth:.*unlock_time[[:space:]]*=[[:space:]]*([1-9]|[1-9][0-9]|[1-8][0-9][0-9])([^0-9]|$)`

**Команда:**

```bash
grep -Pi -- '^\h*unlock_time\h*=\h*(0|9[0-9][0-9]|[1-9][0-9]{3,})\b' /etc/security/faillock.conf
grep -Pi -- '^\h*auth\h+(requisite|required|sufficient)\h+pam_faillock\.so\h+([^#\n\r]+\h+)?unlock_time\h*=\h*([1-9]|[1-9][0-9]|[1-8][0-9][0-9])\b' /etc/pam.d/common-auth
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 5.3.3.1.3 — Блокировка по неудачным попыткам включает root

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: (even_deny_root|root_unlock_time[[:space:]]*=[[:space:]]*([6-9][0-9]|[1-9][0-9]{2,})([^0-9]|$))
- **Шаблоны:**
  - `(even_deny_root|root_unlock_time[[:space:]]*=[[:space:]]*([6-9][0-9]|[1-9][0-9]{2,})([^0-9]|$))`
  - `!root_unlock_time[[:space:]]*=[[:space:]]*([1-9]|[1-5][0-9])([^0-9]|$)`

**Команда:**

```bash
grep -Pi -- '^\h*(even_deny_root|root_unlock_time\h*=\h*\d+)\b' /etc/security/faillock.conf
grep -Pi -- '^\h*root_unlock_time\h*=\h*([1-9]|[1-5][0-9])\b' /etc/security/faillock.conf
grep -Pi -- '^\h*auth\h+([^#\n\r]+\h+)pam_faillock\.so\h+([^#\n\r]+\h+)?root_unlock_time\h*=\h*([1-9]|[1-5][0-9])\b' /etc/pam.d/common-auth
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 5.3.3.2.1 — Настроено число изменённых символов difok

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: difok[[:space:]]*=[[:space:]]*([2-9]|[1-9][0-9]+)([^0-9]|$)
- **Шаблоны:**
  - `difok[[:space:]]*=[[:space:]]*([2-9]|[1-9][0-9]+)([^0-9]|$)`
  - `!common-password:.*difok[[:space:]]*=[[:space:]]*[0-1]([^0-9]|$)`

**Команда:**

```bash
grep -Psi -- '^\h*difok\h*=\h*([2-9]|[1-9][0-9]+)\b' /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf
grep -Psi -- '^\h*password\h+(requisite|required|sufficient)\h+pam_pwquality\.so\h+([^#\n\r]+\h+)?difok\h*=\h*([0-1])\b' /etc/pam.d/common-password
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 5.3.3.2.2 — Настроена минимальная длина пароля minlen

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: minlen[[:space:]]*=[[:space:]]*(1[4-9]|[2-9][0-9]|[1-9][0-9]{2,})([^0-9]|$)
- **Шаблоны:**
  - `minlen[[:space:]]*=[[:space:]]*(1[4-9]|[2-9][0-9]|[1-9][0-9]{2,})([^0-9]|$)`
  - `!common-password:.*minlen[[:space:]]*=[[:space:]]*([0-9]|1[0-3])([^0-9]|$)`

**Команда:**

```bash
grep -Psi -- '^\h*minlen\h*=\h*(1[4-9]|[2-9][0-9]|[1-9][0-9]{2,})\b' /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf
grep -Psi -- '^\h*password\h+(requisite|required|sufficient)\h+pam_pwquality\.so\h+([^#\n\r]+\h+)?minlen\h*=\h*([0-9]|1[0-3])\b' /etc/pam.d/common-password
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 5.3.3.2.3 — Настроена сложность пароля

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: (minclass|[dulo]credit)[[:space:]]*=
- **Шаблоны:**
  - `(minclass|[dulo]credit)[[:space:]]*=`
  - `!common-password:.*(minclass|[dulo]credit)[[:space:]]*=`

**Команда:**

```bash
grep -Psi -- '^\h*(minclass|[dulo]credit)\b' /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf
grep -Psi -- '^\h*password\h+(requisite|required|sufficient)\h+pam_pwquality\.so\h+([^#\n\r]+\h+)?(minclass=\d*|[dulo]credit=-?\d*)\b' /etc/pam.d/common-password
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 5.3.3.2.4 — Ограничен повтор одинаковых символов maxrepeat

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: maxrepeat[[:space:]]*=[[:space:]]*[1-3]([^0-9]|$)
- **Шаблоны:**
  - `maxrepeat[[:space:]]*=[[:space:]]*[1-3]([^0-9]|$)`
  - `!common-password:.*maxrepeat[[:space:]]*=[[:space:]]*(0|[4-9]|[1-9][0-9]+)([^0-9]|$)`

**Команда:**

```bash
grep -Psi -- '^\h*maxrepeat\h*=\h*[1-3]\b' /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf
grep -Psi -- '^\h*password\h+(requisite|required|sufficient)\h+pam_pwquality\.so\h+([^#\n\r]+\h+)?maxrepeat\h*=\h*(0|[4-9]|[1-9][0-9]+)\b' /etc/pam.d/common-password
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 5.3.3.2.5 — Ограничены последовательные символы maxsequence

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: maxsequence[[:space:]]*=[[:space:]]*[1-3]([^0-9]|$)
- **Шаблоны:**
  - `maxsequence[[:space:]]*=[[:space:]]*[1-3]([^0-9]|$)`
  - `!common-password:.*maxsequence[[:space:]]*=[[:space:]]*(0|[4-9]|[1-9][0-9]+)([^0-9]|$)`

**Команда:**

```bash
grep -Psi -- '^\h*maxsequence\h*=\h*[1-3]\b' /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf
grep -Psi -- '^\h*password\h+(requisite|required|sufficient)\h+pam_pwquality\.so\h+([^#\n\r]+\h+)?maxsequence\h*=\h*(0|[4-9]|[1-9][0-9]+)\b' /etc/pam.d/common-password
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 5.3.3.2.6 — Включена проверка пароля по словарю

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
grep -Psi -- '^\h*dictcheck\h*=\h*0\b' /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf
grep -Psi -- '^\h*password\h+(requisite|required|sufficient)\h+pam_pwquality\.so\h+([^#\n\r]+\h+)?dictcheck\h*=\h*0\b' /etc/pam.d/common-password
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 5.3.3.2.7 — Проверка качества паролей применяется принудительно

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
grep -PHsi -- '^\h*enforcing\h*=\h*0\b' /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf
grep -PHsi -- '^\h*password\h+[^#\n\r]+\h+pam_pwquality\.so\h+([^#\n\r]+\h+)?enforcing=0\b' /etc/pam.d/common-password
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 5.3.3.2.8 — Качество пароля проверяется и для root

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** не найден обязательный шаблон: enforce_for_root
- **Шаблоны:**
  - `enforce_for_root`

**Команда:**

```bash
grep -Psi -- '^\h*enforce_for_root\b' /etc/security/pwquality.conf /etc/security/pwquality.conf.d/*.conf
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 5.3.3.3.1 — Настроен размер истории паролей remember

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** не найден обязательный шаблон: remember[[:space:]]*=[[:space:]]*(2[4-9]|[3-9][0-9]|[1-9][0-9]{2,})([^0-9]|$)
- **Шаблоны:**
  - `remember[[:space:]]*=[[:space:]]*(2[4-9]|[3-9][0-9]|[1-9][0-9]{2,})([^0-9]|$)`

**Команда:**

```bash
grep -Psi -- '^\h*password\h+[^#\n\r]+\h+pam_pwhistory\.so\h+([^#\n\r]+\h+)?remember=\d+\b' /etc/pam.d/common-password
grep -Pi -- '^\h*remember\h*=\h*(2[4-9]|[3-9][0-9]|[1-9][0-9]{2,})\b' /etc/security/pwhistory.conf
```

**Вывод (stdout + stderr):**

```text
grep: /etc/security/pwhistory.conf: No such file or directory
```

## 5.3.3.3.2 — История паролей применяется и к root

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** не найден обязательный шаблон: enforce_for_root
- **Шаблоны:**
  - `enforce_for_root`

**Команда:**

```bash
grep -Psi -- '^\h*password\h+[^#\n\r]+\h+pam_pwhistory\.so\h+([^#\n\r]+\h+)?enforce_for_root\b' /etc/pam.d/common-password
grep -Pi -- '^\h*enforce_for_root\b' /etc/security/pwhistory.conf
```

**Вывод (stdout + stderr):**

```text
grep: /etc/security/pwhistory.conf: No such file or directory
```

## 5.3.3.3.3 — pam_pwhistory использует use_authtok

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** не найден обязательный шаблон: use_authtok
- **Шаблоны:**
  - `use_authtok`

**Команда:**

```bash
grep -Psi -- '^\h*password\h+[^#\n\r]+\h+pam_pwhistory\.so\h+([^#\n\r]+\h+)?use_authtok\b' /etc/pam.d/common-password
grep -Pi -- '^\h*use_authtok\b' /etc/security/pwhistory.conf
```

**Вывод (stdout + stderr):**

```text
grep: /etc/security/pwhistory.conf: No such file or directory
```

## 5.3.3.4.1 — pam_unix не разрешает пустой пароль (nullok)

- **Статус:** FAIL
- **Режим:** empty
- **Код возврата:** 0
- **Причина / правило:** вывод не пустой

**Команда:**

```bash
grep -PHs -- '^\h*[^#\n\r]+\h+pam_unix\.so\h+([^#\n\r]+\h+)?nullok\b' /etc/pam.d/common-{password,auth,account,session,session-noninteractive}
```

**Вывод (stdout + stderr):**

```text
/etc/pam.d/common-auth:auth	[success=1 default=ignore]	pam_unix.so nullok
```

## 5.3.3.4.2 — pam_unix не использует remember

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
grep -PHs -- '^\h*[^#\n\r]+\h+pam_unix\.so\h+([^#\n\r]+\h+)?remember=\d+\b' /etc/pam.d/common-{password,auth,account,session,session-noninteractive}
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 5.3.3.4.3 — pam_unix использует сильный алгоритм хеширования

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `common-password:.*pam_unix\.so.*(sha512|yescrypt)`

**Команда:**

```bash
grep -PH -- '^\h*password\h+([^#\n\r]+)\h+pam_unix\.so\h+([^#\n\r]+\h+)?(sha512|yescrypt)\b' /etc/pam.d/common-password
```

**Вывод (stdout + stderr):**

```text
/etc/pam.d/common-password:password	[success=1 default=ignore]	pam_unix.so obscure yescrypt
```

## 5.3.3.4.4 — pam_unix использует use_authtok

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: pam_unix\.so.*use_authtok
- **Шаблоны:**
  - `pam_unix\.so.*use_authtok`

**Команда:**

```bash
grep -PH -- '^\h*password\h+([^#\n\r]+)\h+pam_unix\.so\h+([^#\n\r]+\h+)?use_authtok\b' /etc/pam.d/common-password
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 5.4.1.1 — Максимальный срок действия пароля

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** не найден обязательный шаблон: PASS_MAX_DAYS[[:space:]]+([1-9][0-9]?|[1-2][0-9]{2}|3[0-5][0-9]|36[0-5])([^0-9]|$)
- **Шаблоны:**
  - `PASS_MAX_DAYS[[:space:]]+([1-9][0-9]?|[1-2][0-9]{2}|3[0-5][0-9]|36[0-5])([^0-9]|$)`
  - `!User:`

**Команда:**

```bash
grep -Pi -- '^\h*PASS_MAX_DAYS\h+\d+\b' /etc/login.defs
awk -F: '($2~/^\$.+\$/) {if($5 > 365 || $5 < 1)print "User: " $1 " PASS_MAX_DAYS: " $5}' /etc/shadow
```

**Вывод (stdout + stderr):**

```text
PASS_MAX_DAYS	99999
User: ubuntu PASS_MAX_DAYS: 99999
```

## 5.4.1.2 — Минимальный срок между сменой пароля

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** не найден обязательный шаблон: PASS_MIN_DAYS[[:space:]]+[1-9][0-9]*([^0-9]|$)
- **Шаблоны:**
  - `PASS_MIN_DAYS[[:space:]]+[1-9][0-9]*([^0-9]|$)`
  - `!User:`

**Команда:**

```bash
grep -Pi -- '^\h*PASS_MIN_DAYS\h+\d+\b' /etc/login.defs
awk -F: '($2~/^\$.+\$/) {if($4 < 1)print "User: " $1 " PASS_MIN_DAYS: " $4}' /etc/shadow
```

**Вывод (stdout + stderr):**

```text
PASS_MIN_DAYS	0
User: ubuntu PASS_MIN_DAYS: 0
```

## 5.4.1.3 — Срок предупреждения об истечении пароля

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `PASS_WARN_AGE[[:space:]]+([7-9]|[1-9][0-9]+)([^0-9]|$)`
  - `!User:`

**Команда:**

```bash
grep -Pi -- '^\h*PASS_WARN_AGE\h+\d+\b' /etc/login.defs
awk -F: '($2~/^\$.+\$/) {if($6 < 7)print "User: " $1 " PASS_WARN_AGE: " $6}' /etc/shadow
```

**Вывод (stdout + stderr):**

```text
PASS_WARN_AGE	7
```

## 5.4.1.4 — Алгоритм хеширования паролей

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `ENCRYPT_METHOD[[:space:]]+(SHA512|YESCRYPT)([^A-Za-z0-9]|$)`

**Команда:**

```bash
grep -Pi -- '^\h*ENCRYPT_METHOD\h+(SHA512|YESCRYPT)\b' /etc/login.defs
```

**Вывод (stdout + stderr):**

```text
ENCRYPT_METHOD SHA512
```

## 5.4.1.5 — Блокировка неактивных учётных записей

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** не найден обязательный шаблон: INACTIVE=([0-9]|[1-3][0-9]|4[0-5])([^0-9]|$)
- **Шаблоны:**
  - `INACTIVE=([0-9]|[1-3][0-9]|4[0-5])([^0-9]|$)`
  - `!User:`

**Команда:**

```bash
useradd -D | grep INACTIVE
awk -F: '($2~/^\$.+\$/) {if($7 > 45 || $7 < 0)print "User: " $1 " INACTIVE: " $7 "Days"}' /etc/shadow
```

**Вывод (stdout + stderr):**

```text
INACTIVE=-1
User: ubuntu INACTIVE: Days
```

## 5.4.1.6 — Дата последней смены пароля в прошлом

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 0
- **Причина / правило:** вывод пустой

**Команда:**

```bash
while IFS= read -r l_user; do l_change=$(date -u -d "$(chage --list $l_user | grep '^Last password change' | cut -d: -f2 | grep -v 'never$')" +%s); if [[ "$l_change" -gt "$(date +%s)" ]]; then echo "User: \"$l_user\" last password change was \"$(chage --list $l_user | grep '^Last password change' | cut -d: -f2)\""; fi; done < <(awk -F: '$2~/^\$.+\$/{print $1}' /etc/shadow)
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 5.4.2.1 — Только root имеет UID 0

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `^root$`

**Команда:**

```bash
awk -F: '($3 == 0) { print $1 }' /etc/passwd
```

**Вывод (stdout + stderr):**

```text
root
```

## 5.4.2.2 — Только root имеет первичный GID 0

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `^root:0$`

**Команда:**

```bash
awk -F: '($1 !~ /^(sync|shutdown|halt|operator)/ && $4=="0") {print $1":"$4}' /etc/passwd
```

**Вывод (stdout + stderr):**

```text
root:0
```

## 5.4.2.3 — Только группа root имеет GID 0

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `^root:0$`

**Команда:**

```bash
awk -F: '$3=="0"{print $1":"$3}' /etc/group
```

**Вывод (stdout + stderr):**

```text
root:0
```

## 5.4.2.4 — Пароль или блокировка root

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `User:[[:space:]]*"root"[[:space:]]+Password[[:space:]]+is[[:space:]]+status:[[:space:]]+[PL]([^A-Za-z0-9]|$)`

**Команда:**

```bash
passwd -S root | awk '$2 ~ /^(P|L)/ {print "User: \"" $1 "\" Password is status: " $2}'
```

**Вывод (stdout + stderr):**

```text
User: "root" Password is status: L
```

## 5.4.2.5 — Целостность PATH пользователя root

- **Статус:** PASS
- **Режим:** self
- **Код возврата:** 0
- **Причина / правило:** в выводе команды обнаружен PASS

**Команда:**

```bash
a_output2=(); l_pmask="0022"; l_maxperm="$(printf '%o' $((0777 & ~$l_pmask)))"
l_root_path="$(sudo su - root -c env | awk -F= '$1=="PATH"{print $2}')"
IFS=":" read -ra a_path_loc <<< "$l_root_path"
grep -q -- "::" <<< "$l_root_path" && a_output2+=("empty directory in path (::)")
grep -Pq -- ':\h*$' <<< "$l_root_path" && a_output2+=("trailing colon in path")
grep -Pq -- '(^\h*|:)\.(:|\h*$)' <<< "$l_root_path" && a_output2+=("current working directory in path (.)")
for l_path in "${a_path_loc[@]}"; do
if [ -d "$l_path" ]; then
while IFS=: read -r l_fmode l_fown; do
[ "$l_fown" != "root" ] && a_output2+=("$l_path owned by $l_fown, should be root")
[ $(( $l_fmode & $l_pmask )) -gt 0 ] && a_output2+=("$l_path mode $l_fmode, should be $l_maxperm or more restrictive")
done <<< "$(stat -Lc '%#a:%U' "$l_path")"
else
a_output2+=("$l_path is not a directory")
fi
done
if [ "${#a_output2[@]}" -le 0 ]; then echo "PASS - Root's path is correctly configured"; else echo "FAIL"; printf '%s\n' "${a_output2[@]}"; fi
```

**Вывод (stdout + stderr):**

```text
PASS - Root's path is correctly configured
```

## 5.4.2.6 — Umask пользователя root

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
grep -Psi -- '^\h*umask\h+((\d{1,2}(\d[^7]|[^2-7]\d)\b)|(u=[rwx]{1,3},)?(((g=[rx]?[rx]?w[rx]?[rx]?\b)(,o=[rwx]{1,3})?)|((g=[wrx]{1,3},)?o=[wrx]{1,3}\b)))' /root/.profile /root/.bashrc
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 5.4.2.7 — Системные учётные записи без оболочки входа

- **Статус:** FAIL
- **Режим:** empty
- **Код возврата:** 0
- **Причина / правило:** вывод не пустой

**Команда:**

```bash
l_valid_shells="^($(awk -F/ '$NF != "nologin" {print}' /etc/shells | sed -rn '/^\//{s,/,\\/,g;p}' | paste -s -d '|' - ))$"
awk -v pat="$l_valid_shells" -F: '($1!~/^(root|halt|sync|shutdown|nfsnobody)$/ && ($3<'"$(awk '/^\s*UID_MIN/{print $2}' /etc/login.defs)"' || $3 == 65534) && $(NF) ~ pat) {print "Service account: \"" $1 "\" has a valid shell: " $7}' /etc/passwd
```

**Вывод (stdout + stderr):**

```text
awk: warning: escape sequence `\/' treated as plain `/'
```

## 5.4.2.8 — Блокировка учётных записей без оболочки

- **Статус:** FAIL
- **Режим:** empty
- **Код возврата:** 0
- **Причина / правило:** вывод не пустой

**Команда:**

```bash
l_valid_shells="^($(awk -F/ '$NF != "nologin" {print}' /etc/shells | sed -rn '/^\//{s,/,\\/,g;p}' | paste -s -d '|' - ))$"
while IFS= read -r l_user; do passwd -S "$l_user" | awk '$2 !~ /^L/ {print "Account: \"" $1 "\" does not have a valid login shell and is not locked"}'; done < <(awk -v pat="$l_valid_shells" -F: '($1 != "root" && $(NF) !~ pat) {print $1}' /etc/passwd)
```

**Вывод (stdout + stderr):**

```text
awk: warning: escape sequence `\/' treated as plain `/'
```

## 5.4.3.1 — Отсутствие nologin в списке оболочек

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
grep -Ps '^\h*([^#\n\r]+)?\/nologin\b' /etc/shells
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 5.4.3.2 — Тайм-аут бездействия оболочки TMOUT

- **Статус:** FAIL
- **Режим:** self
- **Код возврата:** 0
- **Причина / правило:** в выводе команды обнаружен FAIL

**Команда:**

```bash
a_output=(); a_output2=()
while IFS= read -r l_file; do
l_tmout_value="$(grep -Po -- '^([^#\n\r]+)?\bTMOUT=\d+\b' "$l_file" | awk -F= '{print $2}' | head -n1)"
l_ro="$(grep -P -- '^\h*(typeset\h\-xr\hTMOUT=\d+|([^#\n\r]+)?\breadonly\h+TMOUT\b)' "$l_file")"
l_exp="$(grep -P -- '^\h*(typeset\h\-xr\hTMOUT=\d+|([^#\n\r]+)?\bexport\b([^#\n\r]+\b)?TMOUT\b)' "$l_file")"
if [ -n "$l_tmout_value" ] && [ "$l_tmout_value" -gt 0 ] && [ "$l_tmout_value" -le 900 ] && [ -n "$l_ro" ] && [ -n "$l_exp" ]; then a_output+=("TMOUT=$l_tmout_value readonly and exported in $l_file"); else a_output2+=("TMOUT missing, incorrect, not readonly or not exported in $l_file"); fi
done < <(grep -Pls -- '^([^#\n\r]+)?\bTMOUT\b' /etc/*bashrc /etc/profile /etc/profile.d/*.sh)
if [ "${#a_output[@]}" -gt 0 ] && [ "${#a_output2[@]}" -eq 0 ]; then echo "PASS"; else echo "FAIL"; printf '%s\n' "${a_output2[@]}"; fi
```

**Вывод (stdout + stderr):**

```text
FAIL
```

## 5.4.3.3 — Системный umask по умолчанию

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** не найден обязательный шаблон: /etc/profile\.d/[^[:space:]]+:umask[[:space:]]+([0-7]?[2367]7)([^0-9]|$)
- **Шаблоны:**
  - `/etc/profile\.d/[^[:space:]]+:umask[[:space:]]+([0-7]?[2367]7)([^0-9]|$)`
  - `/etc/login\.defs:UMASK[[:space:]]+([0-7]?[2367]7)([^0-9]|$)`

**Команда:**

```bash
grep -Psi -- '^\h*umask\b' /etc/profile.d/*.sh
grep -Psi -- '^\h*UMASK\b' /etc/login.defs
```

**Вывод (stdout + stderr):**

```text
UMASK		022
```

