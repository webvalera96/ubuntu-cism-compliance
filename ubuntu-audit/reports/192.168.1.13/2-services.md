# Отчёт проверки: 2 Services

- **Таблица:** 2 — 2 Services
- **Сформирован:** 2026-12-15 12:56:43 MSK
- **Хост:** `k3sw3` (Linux-5.15.0-202-generic-x86_64-with-glibc2.35)
- **Проверок:** 45
- **PASS:** 27 · **FAIL:** 15 · **REVIEW:** 3

> [!info] Обозначения
> **PASS** — проверка выполнена и условия выполнены. **FAIL** — условие не выполнено или найден запрещающий шаблон. **REVIEW** — команда выполнена, но нужна ручная оценка (организационная политика, `manual`-правило, таймаут или неоднозначный вывод). В любом случае в отчёте сохранён сырой вывод команды.

## Сводка

| ID | Проверка | Статус | Код | Правило / причина |
| --- | --- | --- | --- | --- |
| 2.1.1 | Проверить отсутствие autofs и его службы | PASS | 1 | вывод пустой |
| 2.1.2 | Проверить локальный режим почтового агента | REVIEW | 2 | в выводе нет однозначного PASS/FAIL |
| 2.1.3 | Проверить отсутствие avahi-daemon и его служб | PASS | 1 | вывод пустой |
| 2.1.4 | Проверить состав прослушиваемых сетевых служб | REVIEW | 0 | требуется ручная проверка по описанию/политике организации |
| 2.1.5 | Проверить отсутствие DHCP-сервера kea | PASS | 1 | вывод пустой |
| 2.1.6 | Проверить отсутствие веб-серверов apache2 и nginx | PASS | 1 | вывод пустой |
| 2.1.7 | Проверить отсутствие DNS-сервера bind9 | PASS | 1 | вывод пустой |
| 2.1.8 | Проверить отсутствие FTP-сервера vsftpd | PASS | 1 | вывод пустой |
| 2.1.9 | Проверить отсутствие dnsmasq и его службы | PASS | 1 | вывод пустой |
| 2.1.10 | Проверить отсутствие LDAP-сервера slapd | PASS | 1 | вывод пустой |
| 2.1.11 | Проверить отсутствие серверов IMAP и POP3 | PASS | 1 | вывод пустой |
| 2.1.12 | Проверить отсутствие NFS-сервера | PASS | 1 | вывод пустой |
| 2.1.13 | Проверить отсутствие NIS-сервера ypserv | PASS | 1 | вывод пустой |
| 2.1.14 | Проверить отсутствие сервера печати CUPS | PASS | 1 | вывод пустой |
| 2.1.15 | Проверить отсутствие rpcbind и его служб | FAIL | 0 | вывод не пустой |
| 2.1.16 | Проверить отсутствие rsync-сервера | FAIL | 1 | вывод не пустой |
| 2.1.17 | Проверить отсутствие файлового сервера Samba | PASS | 1 | вывод пустой |
| 2.1.18 | Проверить отсутствие SNMP-сервера snmpd | PASS | 1 | вывод пустой |
| 2.1.19 | Проверить отсутствие telnet-сервера | PASS | 1 | вывод пустой |
| 2.1.20 | Проверить отсутствие TFTP-сервера tftpd-hpa | PASS | 1 | вывод пустой |
| 2.1.21 | Проверить отсутствие прокси-сервера squid | PASS | 1 | вывод пустой |
| 2.1.22 | Проверить отсутствие супердемона xinetd | PASS | 1 | вывод пустой |
| 2.1.23 | Проверить отсутствие X Window Server | PASS | 1 | вывод пустой |
| 2.2.1 | Пакет nis не установлен | PASS | 1 | вывод пустой |
| 2.2.2 | Пакет rsh-client не установлен | PASS | 1 | вывод пустой |
| 2.2.3 | Пакет talk не установлен | PASS | 1 | вывод пустой |
| 2.2.4 | Пакеты telnet и inetutils-telnet не установлены | FAIL | 1 | вывод не пустой |
| 2.2.5 | Пакет ldap-utils не установлен | PASS | 1 | вывод пустой |
| 2.2.6 | Пакеты ftp и tnftp не установлены | FAIL | 0 | вывод не пустой |
| 2.3.1.1 | Один демон синхронизации времени | REVIEW | 3 | в выводе нет однозначного PASS/FAIL |
| 2.3.2.1 | Настроен авторизованный NTP-сервер timesyncd | FAIL | 1 | не найден обязательный шаблон: (^\|[[:space:]])(NTP\|FallbackNTP)=[0-9A-Za-z] |
| 2.3.2.2 | Служба systemd-timesyncd включена и активна | PASS | 0 | все условия выполнены |
| 2.3.3.1 | Chrony настроен на авторизованный сервер времени | FAIL | 2 | не найден обязательный шаблон: (^\|[[:space:]:])(server\|pool)[[:space:]]+[0-9a-z] |
| 2.3.3.2 | Chronyd работает под пользователем _chrony | PASS | 0 | вывод пустой |
| 2.3.3.3 | Служба chrony включена и активна | FAIL | 3 | не найден обязательный шаблон: ^enabled[[:space:]]+active$ |
| 2.4.1.1 | Служба cron включена и активна | PASS | 0 | все условия выполнены |
| 2.4.1.2 | Права доступа к /etc/crontab | FAIL | 0 | не найден обязательный шаблон: Access:[[:space:]]*\(600/ |
| 2.4.1.3 | Права доступа к /etc/cron.hourly | FAIL | 0 | не найден обязательный шаблон: Access:[[:space:]]*\(700/ |
| 2.4.1.4 | Права доступа к /etc/cron.daily | FAIL | 0 | не найден обязательный шаблон: Access:[[:space:]]*\(700/ |
| 2.4.1.5 | Права доступа к /etc/cron.weekly | FAIL | 0 | не найден обязательный шаблон: Access:[[:space:]]*\(700/ |
| 2.4.1.6 | Права доступа к /etc/cron.monthly | FAIL | 0 | не найден обязательный шаблон: Access:[[:space:]]*\(700/ |
| 2.4.1.7 | Права доступа к /etc/cron.yearly | PASS | 1 | вывод пустой |
| 2.4.1.8 | Права доступа к /etc/cron.d | FAIL | 0 | не найден обязательный шаблон: Access:[[:space:]]*\(700/ |
| 2.4.1.9 | Права доступа к cron.allow и cron.deny | FAIL | 1 | не найден обязательный шаблон: ^Access:[[:space:]]*\((000\|400\|440\|600\|640)/[^)]*\)[[:space:]]+Owner:[[:space:]]*\(root\)[[:space:]]+Group:[[:space:]]*\((root\|crontab)\)([[:space:]]+Access:[[:space:]]*\((000\|400\|440\|600\|640)/[^)]*\)[[:space:]]+Owner:[[:space:]]*\(root\)[[:space:]]+Group:[[:space:]]*\((root\|crontab)\))?$ |
| 2.4.2.1 | Права доступа к at.allow и at.deny | FAIL | 1 | не найден обязательный шаблон: ^Access:[[:space:]]*\((000\|400\|440\|600\|640)/[^)]*\)[[:space:]]+Owner:[[:space:]]*\(root\)[[:space:]]+Group:[[:space:]]*\((root\|daemon)\)([[:space:]]+Access:[[:space:]]*\((000\|400\|440\|600\|640)/[^)]*\)[[:space:]]+Owner:[[:space:]]*\(root\)[[:space:]]+Group:[[:space:]]*\((root\|daemon)\))?$ |

## 2.1.1 — Проверить отсутствие autofs и его службы

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
dpkg-query -s autofs &>/dev/null && echo "autofs is installed"
systemctl is-enabled autofs.service 2>/dev/null | grep 'enabled'
systemctl is-active autofs.service 2>/dev/null | grep '^active'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 2.1.2 — Проверить локальный режим почтового агента

- **Статус:** REVIEW
- **Режим:** self
- **Код возврата:** 2
- **Причина / правило:** в выводе нет однозначного PASS/FAIL

**Команда:**

```bash
ss -plntu | grep -P ':(25|465|587)\b'
postconf -n inet_interfaces
exim -bP local_interfaces
grep -i "O DaemonPortOptions=" /etc/mail/sendmail.cf
```

**Вывод (stdout + stderr):**

```text
bash: line 2: postconf: command not found
bash: line 3: exim: command not found
grep: /etc/mail/sendmail.cf: No such file or directory
```

## 2.1.3 — Проверить отсутствие avahi-daemon и его служб

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
dpkg-query -s avahi-daemon &>/dev/null && echo "avahi-daemon is installed"
systemctl is-enabled avahi-daemon.socket avahi-daemon.service 2>/dev/null | grep 'enabled'
systemctl is-active avahi-daemon.socket avahi-daemon.service 2>/dev/null | grep '^active'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 2.1.4 — Проверить состав прослушиваемых сетевых служб

- **Статус:** REVIEW
- **Режим:** manual
- **Код возврата:** 0
- **Причина / правило:** требуется ручная проверка по описанию/политике организации

**Команда:**

```bash
ss -plntu
```

**Вывод (stdout + stderr):**

```text
Netid State  Recv-Q Send-Q                     Local Address:Port  Peer Address:PortProcess                                                   
udp   UNCONN 0      0                           192.168.1.13:7946       0.0.0.0:*    users:(("speaker",pid=5396,fd=9))                        
udp   UNCONN 0      0                          127.0.0.53%lo:53         0.0.0.0:*    users:(("systemd-resolve",pid=704,fd=13))                
udp   UNCONN 0      0                    192.168.1.13%enp1s0:68         0.0.0.0:*    users:(("systemd-network",pid=672,fd=15))                
udp   UNCONN 0      0                                0.0.0.0:111        0.0.0.0:*    users:(("rpcbind",pid=684,fd=5),("systemd",pid=1,fd=172))
udp   UNCONN 0      0                                0.0.0.0:8472       0.0.0.0:*                                                             
udp   UNCONN 0      0                                0.0.0.0:33607      0.0.0.0:*    users:(("python3",pid=3609427,fd=25))                    
udp   UNCONN 0      0                                0.0.0.0:1900       0.0.0.0:*    users:(("python3",pid=3609427,fd=24))                    
udp   UNCONN 0      0                                0.0.0.0:3784       0.0.0.0:*    users:(("bfdd",pid=5673,fd=11))                          
udp   UNCONN 0      0                                0.0.0.0:4784       0.0.0.0:*    users:(("bfdd",pid=5673,fd=12))                          
udp   UNCONN 0      0                           192.168.1.13:5353       0.0.0.0:*    users:(("python3",pid=3609427,fd=16))                    
udp   UNCONN 0      0                                   [::]:111           [::]:*    users:(("rpcbind",pid=684,fd=7),("systemd",pid=1,fd=174))
udp   UNCONN 0      0                                      *:1900             *:*    users:(("python3",pid=3609427,fd=26))                    
udp   UNCONN 0      0                                   [::]:3784          [::]:*    users:(("bfdd",pid=5673,fd=13))                          
udp   UNCONN 0      0                                   [::]:3785          [::]:*    users:(("bfdd",pid=5673,fd=16))                          
udp   UNCONN 0      0                                      *:37316            *:*    users:(("python3",pid=3609427,fd=27))                    
udp   UNCONN 0      0                                   [::]:4784          [::]:*    users:(("bfdd",pid=5673,fd=14))                          
udp   UNCONN 0      0                                      *:5353             *:*    users:(("python3",pid=3609427,fd=15))                    
udp   UNCONN 0      0      [fe80::eaff:1eff:fed4:6a9]%enp1s0:5353          [::]:*    users:(("python3",pid=3609427,fd=17))                    
tcp   LISTEN 0      4096                        192.168.1.13:7472       0.0.0.0:*    users:(("speaker",pid=5396,fd=13))                       
tcp   LISTEN 0      4096                           127.0.0.1:8118       0.0.0.0:*    users:(("tetragon",pid=4025,fd=3))                       
tcp   LISTEN 0      4096                        192.168.1.13:7946       0.0.0.0:*    users:(("speaker",pid=5396,fd=8))                        
tcp   LISTEN 0      4096                           127.0.0.1:6444       0.0.0.0:*    users:(("k3s-agent",pid=1085,fd=7))                      
tcp   LISTEN 0      128                              0.0.0.0:8123       0.0.0.0:*    users:(("python3",pid=3609427,fd=9))                     
tcp   LISTEN 0      3                                0.0.0.0:2623       0.0.0.0:*    users:(("mgmtd",pid=5657,fd=15))                         
tcp   LISTEN 0      4096                           127.0.0.1:18554      0.0.0.0:*    users:(("go2rtc",pid=3609666,fd=7))                      
tcp   LISTEN 0      4096                           127.0.0.1:10248      0.0.0.0:*    users:(("k3s-agent",pid=1085,fd=34))                     
tcp   LISTEN 0      4096                           127.0.0.1:10249      0.0.0.0:*    users:(("k3s-agent",pid=1085,fd=44))                     
tcp   LISTEN 0      4096                           127.0.0.1:10256      0.0.0.0:*    users:(("k3s-agent",pid=1085,fd=32))                     
tcp   LISTEN 0      3                              127.0.0.1:2605       0.0.0.0:*    users:(("bgpd",pid=5659,fd=18))                          
tcp   LISTEN 0      3                              127.0.0.1:2601       0.0.0.0:*    users:(("zebra",pid=5652,fd=23))                         
tcp   LISTEN 0      3                              127.0.0.1:2616       0.0.0.0:*    users:(("staticd",pid=5668,fd=12))                       
tcp   LISTEN 0      3                              127.0.0.1:2617       0.0.0.0:*    users:(("bfdd",pid=5673,fd=19))                          
tcp   LISTEN 0      4096                             0.0.0.0:111        0.0.0.0:*    users:(("rpcbind",pid=684,fd=4),("systemd",pid=1,fd=171))
tcp   LISTEN 0      128                              0.0.0.0:22         0.0.0.0:*    users:(("sshd",pid=1084,fd=3))                           
tcp   LISTEN 0      4096                           127.0.0.1:10010      0.0.0.0:*    users:(("containerd",pid=1121,fd=13))                    
tcp   LISTEN 0      4096                       127.0.0.53%lo:53         0.0.0.0:*    users:(("systemd-resolve",pid=704,fd=14))                
tcp   LISTEN 0      4096                                   *:6789             *:*    users:(("tetragon",pid=4025,fd=21))                      
tcp   LISTEN 0      4096                                   *:7473             *:*    users:(("frr-metrics",pid=5607,fd=8))                    
tcp   LISTEN 0      128                                 [::]:8123          [::]:*    users:(("python3",pid=3609427,fd=11))                    
tcp   LISTEN 0      4096                                   *:54321            *:*    users:(("tetragon",pid=4025,fd=17))                      
tcp   LISTEN 0      4096                                   *:2112             *:*    users:(("tetragon",pid=4025,fd=6))                       
tcp   LISTEN 0      4096                                   *:18555            *:*    users:(("go2rtc",pid=3609666,fd=8))                      
tcp   LISTEN 0      4096                                   *:10250            *:*    users:(("k3s-agent",pid=1085,fd=35))                     
tcp   LISTEN 0      3                                   [::]:2623          [::]:*    users:(("mgmtd",pid=5657,fd=16))                         
tcp   LISTEN 0      4096                                [::]:111           [::]:*    users:(("rpcbind",pid=684,fd=6),("systemd",pid=1,fd=173))
tcp   LISTEN 0      128                                 [::]:22            [::]:*    users:(("sshd",pid=1084,fd=4))                           
tcp   LISTEN 0      4096                                   *:9100             *:*    users:(("node_exporter",pid=2809,fd=4))                  
```

## 2.1.5 — Проверить отсутствие DHCP-сервера kea

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
dpkg-query -l | awk '{print $2}' | grep -Pio -- '^kea' &>/dev/null && echo "kea is installed"
systemctl show kea-dhcp-ddns-server.service kea-dhcp4-server.service kea-dhcp6-server.service -p UnitFileState,ActiveState | grep -Pi '=(enabled|active)'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 2.1.6 — Проверить отсутствие веб-серверов apache2 и nginx

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
dpkg-query -s apache2 &>/dev/null && echo "apache2 is installed"
dpkg-query -s nginx &>/dev/null && echo "nginx is installed"
systemctl show apache2.socket apache2.service -p UnitFileState,ActiveState | grep -Pi '=(enabled|active)'
systemctl show nginx.service -p UnitFileState,ActiveState | grep -Pi '=(enabled|active)'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 2.1.7 — Проверить отсутствие DNS-сервера bind9

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
dpkg-query -s bind9 &>/dev/null && echo "bind9 is installed"
systemctl is-enabled named.service 2>/dev/null | grep 'enabled'
systemctl is-active named.service 2>/dev/null | grep '^active'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 2.1.8 — Проверить отсутствие FTP-сервера vsftpd

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
dpkg-query -s vsftpd &>/dev/null && echo "vsftpd is installed"
systemctl is-enabled vsftpd.service 2>/dev/null | grep 'enabled'
systemctl is-active vsftpd.service 2>/dev/null | grep '^active'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 2.1.9 — Проверить отсутствие dnsmasq и его службы

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
dpkg-query -s dnsmasq &>/dev/null && echo "dnsmasq is installed"
systemctl is-enabled dnsmasq.service 2>/dev/null | grep 'enabled'
systemctl is-active dnsmasq.service 2>/dev/null | grep '^active'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 2.1.10 — Проверить отсутствие LDAP-сервера slapd

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
dpkg-query -s slapd &>/dev/null && echo "slapd is installed"
systemctl is-enabled slapd.service 2>/dev/null | grep 'enabled'
systemctl is-active slapd.service 2>/dev/null | grep '^active'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 2.1.11 — Проверить отсутствие серверов IMAP и POP3

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
dpkg-query -s dovecot-imapd &>/dev/null && echo "dovecot-imapd is installed"
dpkg-query -s dovecot-pop3d &>/dev/null && echo "dovecot-pop3d is installed"
systemctl is-enabled dovecot.socket dovecot.service 2>/dev/null | grep 'enabled'
systemctl is-active dovecot.socket dovecot.service 2>/dev/null | grep '^active'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 2.1.12 — Проверить отсутствие NFS-сервера

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
dpkg-query -s nfs-kernel-server &>/dev/null && echo "nfs-kernel-server is installed"
systemctl is-enabled nfs-server.service 2>/dev/null | grep 'enabled'
systemctl is-active nfs-server.service 2>/dev/null | grep '^active'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 2.1.13 — Проверить отсутствие NIS-сервера ypserv

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
dpkg-query -s ypserv &>/dev/null && echo "ypserv is installed"
systemctl is-enabled ypserv.service 2>/dev/null | grep 'enabled'
systemctl is-active ypserv.service 2>/dev/null | grep '^active'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 2.1.14 — Проверить отсутствие сервера печати CUPS

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
dpkg-query -s cups &>/dev/null && echo "cups is installed"
systemctl is-enabled cups.socket cups.service 2>/dev/null | grep 'enabled'
systemctl is-active cups.socket cups.service 2>/dev/null | grep '^active'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 2.1.15 — Проверить отсутствие rpcbind и его служб

- **Статус:** FAIL
- **Режим:** empty
- **Код возврата:** 0
- **Причина / правило:** вывод не пустой

**Команда:**

```bash
dpkg-query -s rpcbind &>/dev/null && echo "rpcbind is installed"
systemctl is-enabled rpcbind.socket rpcbind.service 2>/dev/null | grep 'enabled'
systemctl is-active rpcbind.socket rpcbind.service 2>/dev/null | grep '^active'
```

**Вывод (stdout + stderr):**

```text
rpcbind is installed
enabled
enabled
active
active
```

## 2.1.16 — Проверить отсутствие rsync-сервера

- **Статус:** FAIL
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод не пустой

**Команда:**

```bash
dpkg-query -s rsync &>/dev/null && echo "rsync is installed"
systemctl is-enabled rsync.service 2>/dev/null | grep 'enabled'
systemctl is-active rsync.service 2>/dev/null | grep '^active'
```

**Вывод (stdout + stderr):**

```text
rsync is installed
```

## 2.1.17 — Проверить отсутствие файлового сервера Samba

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
dpkg-query -s samba &>/dev/null && echo "samba is installed"
systemctl is-enabled smbd.service 2>/dev/null | grep 'enabled'
systemctl is-active smbd.service 2>/dev/null | grep '^active'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 2.1.18 — Проверить отсутствие SNMP-сервера snmpd

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
dpkg-query -s snmpd &>/dev/null && echo "snmpd is installed"
systemctl is-enabled snmpd.service 2>/dev/null | grep 'enabled'
systemctl is-active snmpd.service 2>/dev/null | grep '^active'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 2.1.19 — Проверить отсутствие telnet-сервера

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
dpkg-query -l | awk '{print $2}' | grep -Pio -- '^telnetd|^telnetd-ssl' &>/dev/null && echo "telnetd is installed"
systemctl is-enabled inetutils-inetd.service 2>/dev/null | grep 'enabled'
systemctl is-active inetutils-inetd.service 2>/dev/null | grep '^active'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 2.1.20 — Проверить отсутствие TFTP-сервера tftpd-hpa

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
dpkg-query -s tftpd-hpa &>/dev/null && echo "tftpd-hpa is installed"
systemctl is-enabled tftpd-hpa.service 2>/dev/null | grep 'enabled'
systemctl is-active tftpd-hpa.service 2>/dev/null | grep '^active'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 2.1.21 — Проверить отсутствие прокси-сервера squid

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
dpkg-query -s squid &>/dev/null && echo "squid is installed"
systemctl is-enabled squid.service 2>/dev/null | grep 'enabled'
systemctl is-active squid.service 2>/dev/null | grep '^active'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 2.1.22 — Проверить отсутствие супердемона xinetd

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
dpkg-query -s xinetd &>/dev/null && echo "xinetd is installed"
systemctl is-enabled xinetd.service 2>/dev/null | grep 'enabled'
systemctl is-active xinetd.service 2>/dev/null | grep '^active'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 2.1.23 — Проверить отсутствие X Window Server

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
dpkg-query -s xserver-common &>/dev/null && echo "xserver-common is installed"
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 2.2.1 — Пакет nis не установлен

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
dpkg-query -s nis &>/dev/null && echo "nis is installed"
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 2.2.2 — Пакет rsh-client не установлен

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
dpkg-query -s rsh-client &>/dev/null && echo "rsh-client is installed"
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 2.2.3 — Пакет talk не установлен

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
dpkg-query -s talk &>/dev/null && echo "talk is installed"
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 2.2.4 — Пакеты telnet и inetutils-telnet не установлены

- **Статус:** FAIL
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод не пустой

**Команда:**

```bash
dpkg-query -s telnet &>/dev/null && echo "telnet package is installed"
dpkg-query -s inetutils-telnet &>/dev/null && echo "inetutils-telnet package is installed"
```

**Вывод (stdout + stderr):**

```text
telnet package is installed
```

## 2.2.5 — Пакет ldap-utils не установлен

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
dpkg-query -s ldap-utils &>/dev/null && echo "ldap-utils is installed"
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 2.2.6 — Пакеты ftp и tnftp не установлены

- **Статус:** FAIL
- **Режим:** empty
- **Код возврата:** 0
- **Причина / правило:** вывод не пустой

**Команда:**

```bash
dpkg-query -l | awk '{print $2}' 2>&1 | grep -Pqs -- '^(ftp|tnftp)' && echo "ftp is installed"
```

**Вывод (stdout + stderr):**

```text
ftp is installed
```

## 2.3.1.1 — Один демон синхронизации времени

- **Статус:** REVIEW
- **Режим:** self
- **Код возврата:** 3
- **Причина / правило:** в выводе нет однозначного PASS/FAIL

**Команда:**

```bash
systemctl is-enabled systemd-timesyncd.service
systemctl is-active systemd-timesyncd.service
systemctl is-enabled chrony.service
systemctl is-active chrony.service
```

**Вывод (stdout + stderr):**

```text
enabled
active
inactive
Failed to get unit file state for chrony.service: No such file or directory
```

## 2.3.2.1 — Настроен авторизованный NTP-сервер timesyncd

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: (^|[[:space:]])(NTP|FallbackNTP)=[0-9A-Za-z]
- **Шаблоны:**
  - `(^|[[:space:]])(NTP|FallbackNTP)=[0-9A-Za-z]`
  - `!pool\.ntp\.org`

**Команда:**

```bash
systemd-analyze cat-config /etc/systemd/timesyncd.conf | grep -E '^\s*(NTP|FallbackNTP)='
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 2.3.2.2 — Служба systemd-timesyncd включена и активна

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `^enabled[[:space:]]+active$`

**Команда:**

```bash
systemctl is-enabled systemd-timesyncd.service
systemctl is-active systemd-timesyncd.service
```

**Вывод (stdout + stderr):**

```text
enabled
active
```

## 2.3.3.1 — Chrony настроен на авторизованный сервер времени

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** не найден обязательный шаблон: (^|[[:space:]:])(server|pool)[[:space:]]+[0-9a-z]
- **Шаблоны:**
  - `(^|[[:space:]:])(server|pool)[[:space:]]+[0-9a-z]`

**Команда:**

```bash
grep -RE '^\s*(server|pool)\s+' /etc/chrony/chrony.conf /etc/chrony/conf.d /etc/chrony/sources.d 2>/dev/null
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 2.3.3.2 — Chronyd работает под пользователем _chrony

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 0
- **Причина / правило:** вывод пустой

**Команда:**

```bash
ps -ef | awk '(/[c]hronyd/ && $1!="_chrony") { print $1 }'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 2.3.3.3 — Служба chrony включена и активна

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 3
- **Причина / правило:** не найден обязательный шаблон: ^enabled[[:space:]]+active$
- **Шаблоны:**
  - `^enabled[[:space:]]+active$`

**Команда:**

```bash
systemctl is-enabled chrony.service
systemctl is-active chrony.service
```

**Вывод (stdout + stderr):**

```text
inactive
Failed to get unit file state for chrony.service: No such file or directory
```

## 2.4.1.1 — Служба cron включена и активна

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `^enabled[[:space:]]+active$`

**Команда:**

```bash
systemctl list-unit-files | awk '$1~/^crond?\.service/{print $2}'
systemctl list-units | awk '$1~/^crond?\.service/{print $3}'
```

**Вывод (stdout + stderr):**

```text
enabled
active
```

## 2.4.1.2 — Права доступа к /etc/crontab

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** не найден обязательный шаблон: Access:[[:space:]]*\(600/
- **Шаблоны:**
  - `Access:[[:space:]]*\(600/`
  - `Uid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root[[:space:]]*\)`
  - `Gid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root[[:space:]]*\)`

**Команда:**

```bash
stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/crontab
```

**Вывод (stdout + stderr):**

```text
Access: (644/-rw-r--r--) Uid: ( 0/ root) Gid: ( 0/ root)
```

## 2.4.1.3 — Права доступа к /etc/cron.hourly

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** не найден обязательный шаблон: Access:[[:space:]]*\(700/
- **Шаблоны:**
  - `Access:[[:space:]]*\(700/`
  - `Uid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root[[:space:]]*\)`
  - `Gid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root[[:space:]]*\)`

**Команда:**

```bash
stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/cron.hourly/
```

**Вывод (stdout + stderr):**

```text
Access: (755/drwxr-xr-x) Uid: ( 0/ root) Gid: ( 0/ root)
```

## 2.4.1.4 — Права доступа к /etc/cron.daily

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** не найден обязательный шаблон: Access:[[:space:]]*\(700/
- **Шаблоны:**
  - `Access:[[:space:]]*\(700/`
  - `Uid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root[[:space:]]*\)`
  - `Gid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root[[:space:]]*\)`

**Команда:**

```bash
stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/cron.daily/
```

**Вывод (stdout + stderr):**

```text
Access: (755/drwxr-xr-x) Uid: ( 0/ root) Gid: ( 0/ root)
```

## 2.4.1.5 — Права доступа к /etc/cron.weekly

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** не найден обязательный шаблон: Access:[[:space:]]*\(700/
- **Шаблоны:**
  - `Access:[[:space:]]*\(700/`
  - `Uid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root[[:space:]]*\)`
  - `Gid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root[[:space:]]*\)`

**Команда:**

```bash
stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/cron.weekly/
```

**Вывод (stdout + stderr):**

```text
Access: (755/drwxr-xr-x) Uid: ( 0/ root) Gid: ( 0/ root)
```

## 2.4.1.6 — Права доступа к /etc/cron.monthly

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** не найден обязательный шаблон: Access:[[:space:]]*\(700/
- **Шаблоны:**
  - `Access:[[:space:]]*\(700/`
  - `Uid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root[[:space:]]*\)`
  - `Gid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root[[:space:]]*\)`

**Команда:**

```bash
stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/cron.monthly/
```

**Вывод (stdout + stderr):**

```text
Access: (755/drwxr-xr-x) Uid: ( 0/ root) Gid: ( 0/ root)
```

## 2.4.1.7 — Права доступа к /etc/cron.yearly

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/cron.yearly/ 2>/dev/null
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 2.4.1.8 — Права доступа к /etc/cron.d

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** не найден обязательный шаблон: Access:[[:space:]]*\(700/
- **Шаблоны:**
  - `Access:[[:space:]]*\(700/`
  - `Uid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root[[:space:]]*\)`
  - `Gid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root[[:space:]]*\)`

**Команда:**

```bash
stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/cron.d/
```

**Вывод (stdout + stderr):**

```text
Access: (755/drwxr-xr-x) Uid: ( 0/ root) Gid: ( 0/ root)
```

## 2.4.1.9 — Права доступа к cron.allow и cron.deny

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: ^Access:[[:space:]]*\((000|400|440|600|640)/[^)]*\)[[:space:]]+Owner:[[:space:]]*\(root\)[[:space:]]+Group:[[:space:]]*\((root|crontab)\)([[:space:]]+Access:[[:space:]]*\((000|400|440|600|640)/[^)]*\)[[:space:]]+Owner:[[:space:]]*\(root\)[[:space:]]+Group:[[:space:]]*\((root|crontab)\))?$
- **Шаблоны:**
  - `^Access:[[:space:]]*\((000|400|440|600|640)/[^)]*\)[[:space:]]+Owner:[[:space:]]*\(root\)[[:space:]]+Group:[[:space:]]*\((root|crontab)\)([[:space:]]+Access:[[:space:]]*\((000|400|440|600|640)/[^)]*\)[[:space:]]+Owner:[[:space:]]*\(root\)[[:space:]]+Group:[[:space:]]*\((root|crontab)\))?$`

**Команда:**

```bash
stat -Lc 'Access: (%a/%A) Owner: (%U) Group: (%G)' /etc/cron.allow
[ -e "/etc/cron.deny" ] && stat -Lc 'Access: (%a/%A) Owner: (%U) Group: (%G)' /etc/cron.deny
```

**Вывод (stdout + stderr):**

```text
stat: cannot statx '/etc/cron.allow': No such file or directory
```

## 2.4.2.1 — Права доступа к at.allow и at.deny

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: ^Access:[[:space:]]*\((000|400|440|600|640)/[^)]*\)[[:space:]]+Owner:[[:space:]]*\(root\)[[:space:]]+Group:[[:space:]]*\((root|daemon)\)([[:space:]]+Access:[[:space:]]*\((000|400|440|600|640)/[^)]*\)[[:space:]]+Owner:[[:space:]]*\(root\)[[:space:]]+Group:[[:space:]]*\((root|daemon)\))?$
- **Шаблоны:**
  - `^Access:[[:space:]]*\((000|400|440|600|640)/[^)]*\)[[:space:]]+Owner:[[:space:]]*\(root\)[[:space:]]+Group:[[:space:]]*\((root|daemon)\)([[:space:]]+Access:[[:space:]]*\((000|400|440|600|640)/[^)]*\)[[:space:]]+Owner:[[:space:]]*\(root\)[[:space:]]+Group:[[:space:]]*\((root|daemon)\))?$`

**Команда:**

```bash
stat -Lc 'Access: (%a/%A) Owner: (%U) Group: (%G)' /etc/at.allow
[ -e "/etc/at.deny" ] && stat -Lc 'Access: (%a/%A) Owner: (%U) Group: (%G)' /etc/at.deny
```

**Вывод (stdout + stderr):**

```text
stat: cannot statx '/etc/at.allow': No such file or directory
```

