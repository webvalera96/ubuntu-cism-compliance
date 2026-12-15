# Отчёт проверки: 1 Initial Setup

- **Таблица:** 1 — 1 Initial Setup
- **Сформирован:** 2026-12-15 12:56:21 MSK
- **Хост:** `k3sw3` (Linux-5.15.0-202-generic-x86_64-with-glibc2.35)
- **Проверок:** 81
- **PASS:** 39 · **FAIL:** 41 · **REVIEW:** 1

> [!info] Обозначения
> **PASS** — проверка выполнена и условия выполнены. **FAIL** — условие не выполнено или найден запрещающий шаблон. **REVIEW** — команда выполнена, но нужна ручная оценка (организационная политика, `manual`-правило, таймаут или неоднозначный вывод). В любом случае в отчёте сохранён сырой вывод команды.

## Сводка

| ID | Проверка | Статус | Код | Правило / причина |
| --- | --- | --- | --- | --- |
| 1.1.1.1 | Модуль ядра cramfs отключён | FAIL | 1 | не найден обязательный шаблон: blacklist cramfs |
| 1.1.1.2 | Модуль ядра freevxfs отключён | FAIL | 1 | не найден обязательный шаблон: blacklist freevxfs |
| 1.1.1.3 | Модуль ядра hfs отключён | FAIL | 1 | не найден обязательный шаблон: blacklist hfs |
| 1.1.1.4 | Модуль ядра hfsplus отключён | FAIL | 1 | не найден обязательный шаблон: blacklist hfsplus |
| 1.1.1.5 | Модуль ядра jffs2 отключён | FAIL | 1 | не найден обязательный шаблон: blacklist jffs2 |
| 1.1.1.6 | Модуль ядра overlay отключён | FAIL | 1 | не найден обязательный шаблон: blacklist overlay |
| 1.1.1.7 | Модуль ядра squashfs отключён | FAIL | 1 | не найден обязательный шаблон: blacklist squashfs |
| 1.1.1.8 | Модуль ядра udf отключён | FAIL | 1 | не найден обязательный шаблон: blacklist udf |
| 1.1.1.9 | Модуль ядра firewire-core отключён | FAIL | 1 | не найден обязательный шаблон: blacklist firewire[_-]core |
| 1.1.1.10 | Модуль ядра usb-storage отключён | FAIL | 1 | не найден обязательный шаблон: blacklist usb[_-]storage |
| 1.1.1.11 | Неиспользуемые модули файловых систем отключены | REVIEW | 0 | требуется ручная проверка по описанию/политике организации |
| 1.1.2.1.1 | /tmp смонтирован отдельно | FAIL | 1 | не найден обязательный шаблон: ^/tmp[[:space:]]+[^[:space:]]+[[:space:]]+[^[:space:]]+ |
| 1.1.2.1.2 | Опция nodev для /tmp | PASS | 1 | вывод пустой |
| 1.1.2.1.3 | Опция nosuid для /tmp | PASS | 1 | вывод пустой |
| 1.1.2.1.4 | Опция noexec для /tmp | PASS | 1 | вывод пустой |
| 1.1.2.2.1 | /dev/shm смонтирован как tmpfs | PASS | 0 | все условия выполнены |
| 1.1.2.2.2 | Опция nodev для /dev/shm | PASS | 1 | вывод пустой |
| 1.1.2.2.3 | Опция nosuid для /dev/shm | PASS | 1 | вывод пустой |
| 1.1.2.2.4 | Опция noexec для /dev/shm | FAIL | 0 | вывод не пустой |
| 1.1.2.3.1 | Отдельный раздел для /home | FAIL | 1 | не найден обязательный шаблон: ^/home[[:space:]]+[^[:space:]]+[[:space:]]+[^[:space:]]+ |
| 1.1.2.3.2 | Опция nodev для /home | PASS | 1 | вывод пустой |
| 1.1.2.3.3 | Опция nosuid для /home | PASS | 1 | вывод пустой |
| 1.1.2.4.1 | Отдельный раздел для /var | FAIL | 1 | не найден обязательный шаблон: ^/var[[:space:]]+[^[:space:]]+[[:space:]]+ |
| 1.1.2.4.2 | Опция nodev на разделе /var | PASS | 1 | вывод пустой |
| 1.1.2.4.3 | Опция nosuid на разделе /var | PASS | 1 | вывод пустой |
| 1.1.2.5.1 | Отдельный раздел для /var/tmp | FAIL | 1 | не найден обязательный шаблон: ^/var/tmp[[:space:]]+[^[:space:]]+[[:space:]]+ |
| 1.1.2.5.2 | Опция nodev на разделе /var/tmp | PASS | 1 | вывод пустой |
| 1.1.2.5.3 | Опция nosuid на разделе /var/tmp | PASS | 1 | вывод пустой |
| 1.1.2.5.4 | Опция noexec на разделе /var/tmp | PASS | 1 | вывод пустой |
| 1.1.2.6.1 | Отдельный раздел для /var/log | FAIL | 1 | не найден обязательный шаблон: ^/var/log[[:space:]]+[^[:space:]]+[[:space:]]+ |
| 1.1.2.6.2 | Опция nodev на разделе /var/log | PASS | 1 | вывод пустой |
| 1.1.2.6.3 | Опция nosuid на разделе /var/log | PASS | 1 | вывод пустой |
| 1.1.2.6.4 | Опция noexec на разделе /var/log | PASS | 1 | вывод пустой |
| 1.1.2.7.1 | Отдельный раздел для /var/log/audit | FAIL | 1 | не найден обязательный шаблон: ^/var/log/audit[[:space:]]+[^[:space:]]+[[:space:]]+ |
| 1.1.2.7.2 | Опция nodev на разделе /var/log/audit | PASS | 1 | вывод пустой |
| 1.1.2.7.3 | Опция nosuid на разделе /var/log/audit | PASS | 1 | вывод пустой |
| 1.1.2.7.4 | Опция noexec на разделе /var/log/audit | PASS | 1 | вывод пустой |
| 1.2.1.1 | Проверка Signed-By в источниках APT | FAIL | 2 | вывод не пустой |
| 1.2.1.2 | Отключение слабых зависимостей APT | FAIL | 0 | не найден обязательный шаблон: APT::Install-Recommends[[:space:]]+"0"; |
| 1.2.1.3 | Права на GPG-ключи APT | PASS | 0 | вывод пустой |
| 1.2.1.4 | Права на каталог trusted.gpg.d | PASS | 0 | все условия выполнены |
| 1.2.1.5 | Права на каталог auth.conf.d | PASS | 0 | все условия выполнены |
| 1.2.1.6 | Права на файлы auth.conf.d | FAIL | 1 | не найден обязательный шаблон: Access:[[:space:]]+\(0?[0-7][04]0/ |
| 1.2.1.7 | Права на каталог keyrings | PASS | 0 | все условия выполнены |
| 1.2.1.8 | Права на каталог sources.list.d | PASS | 0 | все условия выполнены |
| 1.2.1.9 | Права на файлы sources.list.d | FAIL | 1 | не найден обязательный шаблон: Access:[[:space:]]+\(0?[0-7][04][04]/ |
| 1.3.1.1 | Установка пакетов AppArmor | FAIL | 1 | не найден обязательный шаблон: apparmor-utils is installed |
| 1.3.1.2 | AppArmor не отключён в GRUB | PASS | 1 | вывод пустой |
| 1.3.1.3 | Профили AppArmor в режиме enforce | PASS | 0 | все условия выполнены |
| 1.3.1.4 | Ограничение непривилегированных unconfined | FAIL | 0 | не найден обязательный шаблон: kernel\.apparmor_restrict_unprivileged_unconfined[[:space:]]*=[[:space:]]*1.*kernel\.apparmor_restrict_unprivileged_unconfined[[:space:]]*=[[:space:]]*1 |
| 1.4.1 | Пароль загрузчика GRUB | FAIL | 0 | не найден обязательный шаблон: set superusers="[^"]+" |
| 1.4.2 | Права на файл grub.cfg | FAIL | 0 | не найден обязательный шаблон: Access:[[:space:]]+\(0?[0246]00/ |
| 1.5.1 | Защита жёстких ссылок fs.protected_hardlinks | PASS | 2 | все условия выполнены |
| 1.5.2 | Защита символических ссылок fs.protected_symlinks | PASS | 2 | все условия выполнены |
| 1.5.3 | Ограничение ptrace kernel.yama.ptrace_scope | PASS | 2 | все условия выполнены |
| 1.5.4 | Запрет дампов suid-программ fs.suid_dumpable | FAIL | 2 | не найден обязательный шаблон: ^fs\.suid_dumpable[[:space:]]*=[[:space:]]*0([[:space:]]\|$) |
| 1.5.5 | Ограничение доступа к журналу ядра dmesg_restrict | FAIL | 2 | не найден обязательный шаблон: :[[:space:]]*kernel\.dmesg_restrict[[:space:]]*=[[:space:]]*1([[:space:]]\|$) |
| 1.5.6 | Отсутствие пакета prelink | PASS | 1 | вывод пустой |
| 1.5.7 | Отключение службы отчётов об ошибках apport | FAIL | 0 | вывод не пустой |
| 1.5.8 | Сокрытие адресов ядра kernel.kptr_restrict | PASS | 2 | все условия выполнены |
| 1.5.9 | Полная рандомизация адресного пространства ASLR | FAIL | 2 | не найден обязательный шаблон: :[[:space:]]*kernel\.randomize_va_space[[:space:]]*=[[:space:]]*2([[:space:]]\|$) |
| 1.5.10 | Ограничение размера core-файлов | FAIL | 1 | не найден обязательный шаблон: :[[:space:]]*\*[[:space:]]+hard[[:space:]]+core[[:space:]]+0([[:space:]]\|$) |
| 1.5.11 | Отключение дампов systemd-coredump ProcessSizeMax | PASS | 1 | все условия выполнены |
| 1.5.12 | Отключение хранения дампов systemd-coredump Storage | PASS | 1 | все условия выполнены |
| 1.6.1 | Отсутствие сведений о системе в MOTD | FAIL | 2 | вывод не пустой |
| 1.6.2 | Отсутствие сведений о системе в /etc/issue | FAIL | 2 | вывод не пустой |
| 1.6.3 | Настройка и содержимое /etc/issue.net | FAIL | 0 | сработал запрещающий шаблон: !ubuntu |
| 1.6.4 | Безопасное содержимое файлов pam_motd | FAIL | 0 | вывод не пустой |
| 1.6.5 | Настройка баннера SSH sshd Banner | FAIL | 2 | не найден обязательный шаблон: ^[^[:space:]] |
| 1.6.6 | Права доступа к файлам MOTD | PASS | 1 | все условия выполнены |
| 1.6.7 | Права доступа к /etc/issue | PASS | 1 | все условия выполнены |
| 1.6.8 | Права доступа к /etc/issue.net | PASS | 0 | все условия выполнены |
| 1.6.9 | Права доступа к файлам pam_motd | PASS | 0 | все условия выполнены |
| 1.6.10 | Права доступа к баннеру SSH | PASS | 1 | все условия выполнены |
| 1.7.1 | Баннер входа GDM | FAIL | 1 | не найден обязательный шаблон: ^false[[:space:]]+false[[:space:]]+true[[:space:]]+'[^']+' |
| 1.7.2 | Скрытие списка пользователей в GDM | FAIL | 1 | не найден обязательный шаблон: ^false[[:space:]]+true([[:space:]]\|$) |
| 1.7.3 | Блокировка экрана GDM | FAIL | 1 | не найден обязательный шаблон: ^false[[:space:]]+false[[:space:]]+uint32[[:space:]]+[0-5][[:space:]]+uint32[[:space:]]+([1-9]\|[1-9][0-9]\|[1-8][0-9]{2}\|900)([[:space:]]\|$) |
| 1.7.4 | Отключение автомонтирования в GDM | FAIL | 1 | не найден обязательный шаблон: ^false[[:space:]]+false[[:space:]]+false[[:space:]]+false([[:space:]]\|$) |
| 1.7.5 | Запрет автозапуска в GDM | FAIL | 1 | не найден обязательный шаблон: ^false[[:space:]]+true([[:space:]]\|$) |
| 1.7.6 | Отключение XDMCP в GDM | PASS | 2 | вывод пустой |
| 1.7.7 | Отключение Xwayland в GDM | FAIL | 1 | не найден обязательный шаблон: ^WaylandEnable[[:space:]]*=[[:space:]]*false([[:space:]]\|$) |

## 1.1.1.1 — Модуль ядра cramfs отключён

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: blacklist cramfs
- **Шаблоны:**
  - `blacklist cramfs`
  - `install cramfs /bin/(false|true)`
  - `!cramfs[[:space:]]+[0-9]+[[:space:]]+[0-9]+`

**Команда:**

```bash
lsmod | grep 'cramfs'
modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+cramfs\b'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.1.1.2 — Модуль ядра freevxfs отключён

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: blacklist freevxfs
- **Шаблоны:**
  - `blacklist freevxfs`
  - `install freevxfs /bin/(false|true)`
  - `!freevxfs[[:space:]]+[0-9]+[[:space:]]+[0-9]+`

**Команда:**

```bash
lsmod | grep 'freevxfs'
modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+freevxfs\b'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.1.1.3 — Модуль ядра hfs отключён

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: blacklist hfs
- **Шаблоны:**
  - `blacklist hfs`
  - `install hfs /bin/(false|true)`
  - `!hfs[[:space:]]+[0-9]+[[:space:]]+[0-9]+`

**Команда:**

```bash
lsmod | grep 'hfs'
modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+hfs\b'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.1.1.4 — Модуль ядра hfsplus отключён

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: blacklist hfsplus
- **Шаблоны:**
  - `blacklist hfsplus`
  - `install hfsplus /bin/(false|true)`
  - `!hfsplus[[:space:]]+[0-9]+[[:space:]]+[0-9]+`

**Команда:**

```bash
lsmod | grep 'hfsplus'
modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+hfsplus\b'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.1.1.5 — Модуль ядра jffs2 отключён

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: blacklist jffs2
- **Шаблоны:**
  - `blacklist jffs2`
  - `install jffs2 /bin/(false|true)`
  - `!jffs2[[:space:]]+[0-9]+[[:space:]]+[0-9]+`

**Команда:**

```bash
lsmod | grep 'jffs2'
modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+jffs2\b'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.1.1.6 — Модуль ядра overlay отключён

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: blacklist overlay
- **Шаблоны:**
  - `blacklist overlay`
  - `install overlay /bin/(false|true)`
  - `!overlay[[:space:]]+[0-9]+[[:space:]]+[0-9]+`

**Команда:**

```bash
lsmod | grep 'overlay'
modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+overlay\b'
```

**Вывод (stdout + stderr):**

```text
overlay               151552  42
```

## 1.1.1.7 — Модуль ядра squashfs отключён

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: blacklist squashfs
- **Шаблоны:**
  - `blacklist squashfs`
  - `install squashfs /bin/(false|true)`
  - `!squashfs[[:space:]]+[0-9]+[[:space:]]+[0-9]+`

**Команда:**

```bash
lsmod | grep 'squashfs'
modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+squashfs\b'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.1.1.8 — Модуль ядра udf отключён

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: blacklist udf
- **Шаблоны:**
  - `blacklist udf`
  - `install udf /bin/(false|true)`
  - `!udf[[:space:]]+[0-9]+[[:space:]]+[0-9]+`

**Команда:**

```bash
lsmod | grep 'udf'
modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+udf\b'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.1.1.9 — Модуль ядра firewire-core отключён

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: blacklist firewire[_-]core
- **Шаблоны:**
  - `blacklist firewire[_-]core`
  - `install firewire[_-]core /bin/(false|true)`
  - `!firewire[_-]core[[:space:]]+[0-9]+[[:space:]]+[0-9]+`

**Команда:**

```bash
lsmod | grep -P -- 'firewire(_|-)core'
modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+firewire(_|-)core\b'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.1.1.10 — Модуль ядра usb-storage отключён

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: blacklist usb[_-]storage
- **Шаблоны:**
  - `blacklist usb[_-]storage`
  - `install usb[_-]storage /bin/(false|true)`
  - `!usb[_-]storage[[:space:]]+[0-9]+[[:space:]]+[0-9]+`

**Команда:**

```bash
lsmod | grep -P -- 'usb(_|-)storage'
modprobe --showconfig | grep -P -- '\b(install|blacklist)\h+usb_storage\b'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.1.1.11 — Неиспользуемые модули файловых систем отключены

- **Статус:** REVIEW
- **Режим:** manual
- **Код возврата:** 0
- **Причина / правило:** требуется ручная проверка по описанию/политике организации

**Команда:**

```bash
findmnt -Dkerno fstype | sort -u
lsmod
```

**Вывод (stdout + stderr):**

```text
devtmpfs
ext4
squashfs
tmpfs
vfat
Module                  Size  Used by
tcp_diag               16384  0
udp_diag               16384  0
inet_diag              24576  2 tcp_diag,udp_diag
rpcsec_gss_krb5        36864  0
auth_rpcgss           139264  1 rpcsec_gss_krb5
nfsv4                 847872  0
nfs                   405504  1 nfsv4
lockd                 110592  1 nfs
grace                  16384  1 lockd
fscache               389120  1 nfs
netfs                  45056  1 fscache
cpuid                  16384  0
tls                   114688  1
iscsi_tcp              24576  2
libiscsi_tcp           32768  1 iscsi_tcp
libiscsi               69632  2 libiscsi_tcp,iscsi_tcp
scsi_transport_iscsi   139264  4 libiscsi_tcp,iscsi_tcp,libiscsi
xt_owner               16384  2
bpfilter               16384  0
veth                   32768  0
vxlan                  86016  0
ip6_udp_tunnel         20480  1 vxlan
udp_tunnel             28672  1 vxlan
nf_conntrack_netlink    49152  0
xt_statistic           16384  46
xt_nat                 16384  126
xt_MASQUERADE          20480  4
nft_chain_nat          16384  8
nft_limit              16384  22
ipt_REJECT             16384  15
nf_reject_ipv4         16384  1 ipt_REJECT
xt_physdev             16384  28
xt_NFLOG               16384  22
nfnetlink_log          20480  22
xt_limit               16384  0
xt_tcpudp              20480  313
xt_set                 20480  34
ip_set_hash_ip         49152  18
xt_mark                16384  99
xt_multiport           20480  2
xt_addrtype            16384  18
xt_conntrack           16384  46
xt_comment             16384  849
nft_compat             20480  1607
nft_counter            16384  887
nf_tables             274432  2367 nft_compat,nft_counter,nft_chain_nat,nft_limit
ip_set                 53248  2 ip_set_hash_ip,xt_set
nfnetlink              20480  5 nft_compat,nf_conntrack_netlink,nf_tables,ip_set,nfnetlink_log
iptable_filter         16384  0
iptable_nat            16384  0
overlay               151552  42
br_netfilter           32768  0
bridge                311296  1 br_netfilter
stp                    16384  1 bridge
llc                    16384  2 bridge,stp
openvswitch           176128  0
nsh                    16384  1 openvswitch
nf_conncount           24576  1 openvswitch
nf_nat                 49152  5 xt_nat,openvswitch,nft_chain_nat,iptable_nat,xt_MASQUERADE
nf_conntrack          172032  7 xt_conntrack,nf_nat,xt_nat,openvswitch,nf_conntrack_netlink,nf_conncount,xt_MASQUERADE
nf_defrag_ipv6         24576  2 nf_conntrack,openvswitch
nf_defrag_ipv4         16384  1 nf_conntrack
snd_sof_pci_intel_tgl    16384  0
snd_sof_intel_hda_common   102400  1 snd_sof_pci_intel_tgl
soundwire_intel        45056  1 snd_sof_intel_hda_common
soundwire_generic_allocation    16384  1 soundwire_intel
soundwire_cadence      36864  1 soundwire_intel
snd_sof_intel_hda      20480  1 snd_sof_intel_hda_common
snd_hda_codec_hdmi     77824  0
snd_sof_pci            20480  2 snd_sof_intel_hda_common,snd_sof_pci_intel_tgl
snd_sof_xtensa_dsp     16384  1 snd_sof_intel_hda_common
snd_sof               147456  2 snd_sof_pci,snd_sof_intel_hda_common
sunrpc                585728  6 nfsv4,auth_rpcgss,lockd,rpcsec_gss_krb5,nfs
snd_soc_hdac_hda       24576  1 snd_sof_intel_hda_common
snd_hda_ext_core       32768  3 snd_sof_intel_hda_common,snd_soc_hdac_hda,snd_sof_intel_hda
snd_soc_acpi_intel_match    61440  2 snd_sof_intel_hda_common,snd_sof_pci_intel_tgl
snd_soc_acpi           16384  2 snd_soc_acpi_intel_match,snd_sof_intel_hda_common
soundwire_bus          94208  3 soundwire_intel,soundwire_generic_allocation,soundwire_cadence
binfmt_misc            24576  1
snd_soc_core          348160  4 soundwire_intel,snd_sof,snd_sof_intel_hda_common,snd_soc_hdac_hda
snd_compress           24576  1 snd_soc_core
nls_iso8859_1          16384  1
snd_hda_codec_realtek   163840  1
snd_hda_codec_generic   102400  1 snd_hda_codec_realtek
x86_pkg_temp_thermal    20480  0
ac97_bus               16384  1 snd_soc_core
intel_powerclamp       24576  0
ledtrig_audio          16384  2 snd_hda_codec_generic,snd_sof
snd_pcm_dmaengine      16384  1 snd_soc_core
snd_hda_intel          53248  0
coretemp               24576  0
snd_intel_dspcfg       28672  2 snd_hda_intel,snd_sof_intel_hda_common
snd_intel_sdw_acpi     20480  2 snd_sof_intel_hda_common,snd_intel_dspcfg
snd_hda_codec         163840  5 snd_hda_codec_generic,snd_hda_codec_hdmi,snd_hda_intel,snd_hda_codec_realtek,snd_soc_hdac_hda
snd_hda_core          110592  9 snd_hda_codec_generic,snd_hda_codec_hdmi,snd_hda_intel,snd_hda_ext_core,snd_hda_codec,snd_hda_codec_realtek,snd_sof_intel_hda_common,snd_soc_hdac_hda,snd_sof_intel_hda
btusb                  61440  0
snd_hwdep              16384  1 snd_hda_codec
snd_pcm               147456  10 snd_hda_codec_hdmi,snd_hda_intel,snd_hda_codec,soundwire_intel,snd_sof,snd_sof_intel_hda_common,snd_compress,snd_soc_core,snd_hda_core,snd_pcm_dmaengine
btrtl                  24576  1 btusb
kvm_intel             372736  0
btbcm                  24576  1 btusb
btintel                40960  1 btusb
iwlwifi               454656  0
bluetooth             688128  5 btrtl,btintel,btbcm,btusb
snd_timer              40960  1 snd_pcm
snd                   106496  10 snd_hda_codec_generic,snd_hda_codec_hdmi,snd_hwdep,snd_hda_intel,snd_hda_codec,snd_hda_codec_realtek,snd_timer,snd_compress,snd_soc_core,snd_pcm
wmi_bmof               16384  0
ee1004                 20480  0
kvm                  1044480  1 kvm_intel
ecdh_generic           16384  1 bluetooth
ecc                    36864  1 ecdh_generic
mei_me                 40960  0
cfg80211              978944  1 iwlwifi
8250_dw                16384  0
mei                   135168  1 mei_me
soundcore              16384  1 snd
acpi_pad              184320  0
acpi_tad               20480  0
mac_hid                16384  0
sch_fq_codel           20480  2
dm_multipath           40960  0
scsi_dh_rdac           20480  0
scsi_dh_emc            16384  0
scsi_dh_alua           20480  0
msr                    16384  0
drm                   622592  0
efi_pstore             16384  0
ip_tables              32768  5 iptable_filter,iptable_nat
x_tables               53248  19 xt_conntrack,xt_statistic,iptable_filter,nft_compat,xt_multiport,xt_NFLOG,xt_tcpudp,xt_addrtype,xt_physdev,xt_nat,xt_comment,xt_owner,xt_set,ipt_REJECT,ip_tables,iptable_nat,xt_limit,xt_MASQUERADE,xt_mark
autofs4                49152  2
btrfs                1568768  0
blake2b_generic        20480  0
zstd_compress         229376  1 btrfs
raid10                 69632  0
raid456               167936  0
async_raid6_recov      24576  1 raid456
async_memcpy           20480  2 raid456,async_raid6_recov
async_pq               24576  2 raid456,async_raid6_recov
async_xor              20480  3 async_pq,raid456,async_raid6_recov
async_tx               20480  5 async_pq,async_memcpy,async_xor,raid456,async_raid6_recov
xor                    24576  2 async_xor,btrfs
raid6_pq              122880  4 async_pq,btrfs,raid456,async_raid6_recov
libcrc32c              16384  6 nf_conntrack,nf_nat,openvswitch,btrfs,nf_tables,raid456
raid1                  49152  0
raid0                  24576  0
multipath              20480  0
linear                 20480  0
crct10dif_pclmul       16384  1
crc32_pclmul           16384  0
ghash_clmulni_intel    16384  0
sha256_ssse3           32768  0
spi_pxa2xx_platform    32768  0
dw_dmac                16384  0
dw_dmac_core           36864  1 dw_dmac
sha1_ssse3             32768  0
aesni_intel           376832  0
crypto_simd            16384  1 aesni_intel
cryptd                 24576  2 crypto_simd,ghash_clmulni_intel
i2c_i801               36864  0
i2c_smbus              20480  1 i2c_i801
r8169                 102400  0
realtek                32768  1
ahci                   49152  2
libahci                49152  1 ahci
intel_lpss_pci         24576  2
intel_lpss             16384  1 intel_lpss_pci
xhci_pci               24576  0
idma64                 20480  0
xhci_pci_renesas       20480  1 xhci_pci
wmi                    32768  1 wmi_bmof
video                  65536  0
```

## 1.1.2.1.1 — /tmp смонтирован отдельно

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: ^/tmp[[:space:]]+[^[:space:]]+[[:space:]]+[^[:space:]]+
- **Шаблоны:**
  - `^/tmp[[:space:]]+[^[:space:]]+[[:space:]]+[^[:space:]]+`
  - `(^|[[:space:]])(generated|enabled)([[:space:]]|$)`
  - `!masked`
  - `!disabled`

**Команда:**

```bash
findmnt -kn /tmp
systemctl is-enabled tmp.mount
```

**Вывод (stdout + stderr):**

```text
Failed to get unit file state for tmp.mount: No such file or directory
```

## 1.1.2.1.2 — Опция nodev для /tmp

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
findmnt -kn /tmp | grep -v nodev
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.1.2.1.3 — Опция nosuid для /tmp

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
findmnt -kn /tmp | grep -v nosuid
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.1.2.1.4 — Опция noexec для /tmp

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
findmnt -kn /tmp | grep -v noexec
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.1.2.2.1 — /dev/shm смонтирован как tmpfs

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `^/dev/shm[[:space:]]+[^[:space:]]+[[:space:]]+[^[:space:]]+`

**Команда:**

```bash
findmnt -kn /dev/shm
```

**Вывод (stdout + stderr):**

```text
/dev/shm tmpfs  tmpfs  rw,nosuid,nodev,inode64
```

## 1.1.2.2.2 — Опция nodev для /dev/shm

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
findmnt -kn /dev/shm | grep -v 'nodev'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.1.2.2.3 — Опция nosuid для /dev/shm

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
findmnt -kn /dev/shm | grep -v 'nosuid'
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.1.2.2.4 — Опция noexec для /dev/shm

- **Статус:** FAIL
- **Режим:** empty
- **Код возврата:** 0
- **Причина / правило:** вывод не пустой

**Команда:**

```bash
findmnt -kn /dev/shm | grep -v 'noexec'
```

**Вывод (stdout + stderr):**

```text
/dev/shm tmpfs  tmpfs  rw,nosuid,nodev,inode64
```

## 1.1.2.3.1 — Отдельный раздел для /home

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: ^/home[[:space:]]+[^[:space:]]+[[:space:]]+[^[:space:]]+
- **Шаблоны:**
  - `^/home[[:space:]]+[^[:space:]]+[[:space:]]+[^[:space:]]+`

**Команда:**

```bash
findmnt -kn /home
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.1.2.3.2 — Опция nodev для /home

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
findmnt -kn /home | grep -v nodev
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.1.2.3.3 — Опция nosuid для /home

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
findmnt -kn /home | grep -v nosuid
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.1.2.4.1 — Отдельный раздел для /var

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: ^/var[[:space:]]+[^[:space:]]+[[:space:]]+
- **Шаблоны:**
  - `^/var[[:space:]]+[^[:space:]]+[[:space:]]+`

**Команда:**

```bash
findmnt -kn /var
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.1.2.4.2 — Опция nodev на разделе /var

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
findmnt -kn /var | grep -v nodev
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.1.2.4.3 — Опция nosuid на разделе /var

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
findmnt -kn /var | grep -v nosuid
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.1.2.5.1 — Отдельный раздел для /var/tmp

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: ^/var/tmp[[:space:]]+[^[:space:]]+[[:space:]]+
- **Шаблоны:**
  - `^/var/tmp[[:space:]]+[^[:space:]]+[[:space:]]+`

**Команда:**

```bash
findmnt -kn /var/tmp
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.1.2.5.2 — Опция nodev на разделе /var/tmp

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
findmnt -kn /var/tmp | grep -v nodev
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.1.2.5.3 — Опция nosuid на разделе /var/tmp

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
findmnt -kn /var/tmp | grep -v nosuid
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.1.2.5.4 — Опция noexec на разделе /var/tmp

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
findmnt -kn /var/tmp | grep -v noexec
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.1.2.6.1 — Отдельный раздел для /var/log

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: ^/var/log[[:space:]]+[^[:space:]]+[[:space:]]+
- **Шаблоны:**
  - `^/var/log[[:space:]]+[^[:space:]]+[[:space:]]+`

**Команда:**

```bash
findmnt -kn /var/log
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.1.2.6.2 — Опция nodev на разделе /var/log

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
findmnt -kn /var/log | grep -v nodev
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.1.2.6.3 — Опция nosuid на разделе /var/log

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
findmnt -kn /var/log | grep -v nosuid
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.1.2.6.4 — Опция noexec на разделе /var/log

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
findmnt -kn /var/log | grep -v noexec
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.1.2.7.1 — Отдельный раздел для /var/log/audit

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: ^/var/log/audit[[:space:]]+[^[:space:]]+[[:space:]]+
- **Шаблоны:**
  - `^/var/log/audit[[:space:]]+[^[:space:]]+[[:space:]]+`

**Команда:**

```bash
findmnt -kn /var/log/audit
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.1.2.7.2 — Опция nodev на разделе /var/log/audit

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
findmnt -kn /var/log/audit | grep -v nodev
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.1.2.7.3 — Опция nosuid на разделе /var/log/audit

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
findmnt -kn /var/log/audit | grep -v nosuid
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.1.2.7.4 — Опция noexec на разделе /var/log/audit

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
findmnt -kn /var/log/audit | grep -v noexec
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.2.1.1 — Проверка Signed-By в источниках APT

- **Статус:** FAIL
- **Режим:** empty
- **Код возврата:** 2
- **Причина / правило:** вывод не пустой

**Команда:**

```bash
grep -PRiLs -- '^([^#\n\r]+)?\bSigned-By\b' /etc/apt/sources.list /etc/apt/sources.list.d/*.{list,sources}
```

**Вывод (stdout + stderr):**

```text
/etc/apt/sources.list
```

## 1.2.1.2 — Отключение слабых зависимостей APT

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** не найден обязательный шаблон: APT::Install-Recommends[[:space:]]+"0";
- **Шаблоны:**
  - `APT::Install-Recommends[[:space:]]+"0";`
  - `APT::Install-Suggests[[:space:]]+"0";`

**Команда:**

```bash
/usr/bin/apt-config dump | /usr/bin/grep "APT::Install-"
```

**Вывод (stdout + stderr):**

```text
APT::Install-Recommends "1";
APT::Install-Suggests "0";
```

## 1.2.1.3 — Права на GPG-ключи APT

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 0
- **Причина / правило:** вывод пустой

**Команда:**

```bash
while IFS= read -r -d '' f; do stat -Lc 'File: %n Mode: (%#a) User: (%U) Group: (%G)' "$f"; done < <(find -L /usr/share/keyrings/ /etc/apt/trusted.gpg.d/ -mount -xdev -type f \( ! -user root -o ! -group root -o -perm /133 \) -name '*gpg' -print0)
while IFS= read -r -d '' f; do grep -PRiLs -- '^([^#\n\r]+)?\bSigned-By\b' "$f" && stat -Lc 'File: %n Mode: (%#a) User: (%U) Group: (%G)' "$f"; done < <(find -L /etc/apt/sources.list.d/ -mount -xdev -type f \( ! -user root -o ! -group root -o -perm /133 \) \( -name '*.list' -o -name '*.sources' \) -print0)
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.2.1.4 — Права на каталог trusted.gpg.d

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `Access:[[:space:]]+\(0?[0-7][0145][0145]/`
  - `Uid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root\)`
  - `Gid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root\)`
  - `!Access:[[:space:]]+\(0?[0-7][2367][0-9]/`
  - `!Access:[[:space:]]+\(0?[0-7][0-9][2367]/`
  - `!Uid:[[:space:]]*\([[:space:]]*[1-9]`
  - `!Gid:[[:space:]]*\([[:space:]]*[1-9]`

**Команда:**

```bash
stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/apt/trusted.gpg.d
```

**Вывод (stdout + stderr):**

```text
Access: (755/drwxr-xr-x) Uid: ( 0/ root) Gid: ( 0/ root)
```

## 1.2.1.5 — Права на каталог auth.conf.d

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `Access:[[:space:]]+\(0?[0-7][0145][0145]/`
  - `Uid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root\)`
  - `Gid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root\)`
  - `!Access:[[:space:]]+\(0?[0-7][2367][0-9]/`
  - `!Access:[[:space:]]+\(0?[0-7][0-9][2367]/`
  - `!Uid:[[:space:]]*\([[:space:]]*[1-9]`
  - `!Gid:[[:space:]]*\([[:space:]]*[1-9]`

**Команда:**

```bash
stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/apt/auth.conf.d
```

**Вывод (stdout + stderr):**

```text
Access: (755/drwxr-xr-x) Uid: ( 0/ root) Gid: ( 0/ root)
```

## 1.2.1.6 — Права на файлы auth.conf.d

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: Access:[[:space:]]+\(0?[0-7][04]0/
- **Шаблоны:**
  - `Access:[[:space:]]+\(0?[0-7][04]0/`
  - `Uid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root\)`
  - `Gid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root\)`
  - `!Access:[[:space:]]+\(0?[0-7][123567][0-9]/`
  - `!Access:[[:space:]]+\(0?[0-7][04][1-7]/`
  - `!Uid:[[:space:]]*\([[:space:]]*[1-9]`
  - `!Gid:[[:space:]]*\([[:space:]]*[1-9]`

**Команда:**

```bash
stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/apt/auth.conf.d/* 2>/dev/null
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.2.1.7 — Права на каталог keyrings

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `Access:[[:space:]]+\(0?[0-7][0145][0145]/`
  - `Uid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root\)`
  - `Gid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root\)`
  - `!Access:[[:space:]]+\(0?[0-7][2367][0-9]/`
  - `!Access:[[:space:]]+\(0?[0-7][0-9][2367]/`
  - `!Uid:[[:space:]]*\([[:space:]]*[1-9]`
  - `!Gid:[[:space:]]*\([[:space:]]*[1-9]`

**Команда:**

```bash
stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /usr/share/keyrings
```

**Вывод (stdout + stderr):**

```text
Access: (755/drwxr-xr-x) Uid: ( 0/ root) Gid: ( 0/ root)
```

## 1.2.1.8 — Права на каталог sources.list.d

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `Access:[[:space:]]+\(0?[0-7][0145][0145]/`
  - `Uid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root\)`
  - `Gid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root\)`
  - `!Access:[[:space:]]+\(0?[0-7][2367][0-9]/`
  - `!Access:[[:space:]]+\(0?[0-7][0-9][2367]/`
  - `!Uid:[[:space:]]*\([[:space:]]*[1-9]`
  - `!Gid:[[:space:]]*\([[:space:]]*[1-9]`

**Команда:**

```bash
stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/apt/sources.list.d
```

**Вывод (stdout + stderr):**

```text
Access: (755/drwxr-xr-x) Uid: ( 0/ root) Gid: ( 0/ root)
```

## 1.2.1.9 — Права на файлы sources.list.d

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: Access:[[:space:]]+\(0?[0-7][04][04]/
- **Шаблоны:**
  - `Access:[[:space:]]+\(0?[0-7][04][04]/`
  - `Uid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root\)`
  - `Gid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root\)`
  - `!Access:[[:space:]]+\(0?[0-7][123567][0-9]/`
  - `!Access:[[:space:]]+\(0?[0-7][04][123567]/`
  - `!Uid:[[:space:]]*\([[:space:]]*[1-9]`
  - `!Gid:[[:space:]]*\([[:space:]]*[1-9]`

**Команда:**

```bash
stat -Lc 'Access: (%a/%A) Uid: ( %u/ %U) Gid: ( %g/ %G)' /etc/apt/sources.list.d/* 2>/dev/null
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.3.1.1 — Установка пакетов AppArmor

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: apparmor-utils is installed
- **Шаблоны:**
  - `apparmor is installed`
  - `apparmor-utils is installed`
  - `!отсутствует`

**Команда:**

```bash
dpkg-query -s apparmor &>/dev/null && echo "apparmor is installed"
dpkg-query -s apparmor-utils &>/dev/null && echo "apparmor-utils is installed"
```

**Вывод (stdout + stderr):**

```text
apparmor is installed
```

## 1.3.1.2 — AppArmor не отключён в GRUB

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
grep "^\s*linux" /boot/grub/grub.cfg | grep "apparmor=0"
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.3.1.3 — Профили AppArmor в режиме enforce

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `[1-9][0-9]* profiles are loaded`
  - `[1-9][0-9]* profiles are in enforce mode`
  - `![1-9][0-9]* profiles are in complain mode`
  - `![1-9][0-9]* processes are unconfined`

**Команда:**

```bash
apparmor_status | grep profiles
apparmor_status | grep processes
```

**Вывод (stdout + stderr):**

```text
39 profiles are loaded.
39 profiles are in enforce mode.
0 profiles are in complain mode.
0 profiles are in kill mode.
0 profiles are in unconfined mode.
45 processes have profiles defined.
45 processes have profiles defined.
45 processes are in enforce mode.
0 processes are in complain mode.
0 processes are unconfined but have a profile defined.
0 processes are in mixed mode.
0 processes are in kill mode.
```

## 1.3.1.4 — Ограничение непривилегированных unconfined

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** не найден обязательный шаблон: kernel\.apparmor_restrict_unprivileged_unconfined[[:space:]]*=[[:space:]]*1.*kernel\.apparmor_restrict_unprivileged_unconfined[[:space:]]*=[[:space:]]*1
- **Шаблоны:**
  - `kernel\.apparmor_restrict_unprivileged_unconfined[[:space:]]*=[[:space:]]*1.*kernel\.apparmor_restrict_unprivileged_unconfined[[:space:]]*=[[:space:]]*1`

**Команда:**

```bash
sysctl kernel.apparmor_restrict_unprivileged_unconfined
/usr/lib/systemd/systemd-sysctl --cat-config | grep -i 'apparmor_restrict_unprivileged_unconfined' | tail -n 1
```

**Вывод (stdout + stderr):**

```text
sysctl: cannot stat /proc/sys/kernel/apparmor_restrict_unprivileged_unconfined: No such file or directory
```

## 1.4.1 — Пароль загрузчика GRUB

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** не найден обязательный шаблон: set superusers="[^"]+"
- **Шаблоны:**
  - `set superusers="[^"]+"`
  - `password_pbkdf2[[:space:]]+[^[:space:]]+[[:space:]]+grub\.pbkdf2\.sha512`

**Команда:**

```bash
grep "^set superusers" /boot/grub/grub.cfg
awk -F. '/^\s*password/ {print $1"."$2"."$3}' /boot/grub/grub.cfg
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.4.2 — Права на файл grub.cfg

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** не найден обязательный шаблон: Access:[[:space:]]+\(0?[0246]00/
- **Шаблоны:**
  - `Access:[[:space:]]+\(0?[0246]00/`
  - `Uid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root\)`
  - `Gid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root\)`
  - `!Access:[[:space:]]+\(0?[0-7][1-7][0-9]/`
  - `!Access:[[:space:]]+\(0?[0-7][0-9][1-7]/`
  - `!Uid:[[:space:]]*\([[:space:]]*[1-9]`
  - `!Gid:[[:space:]]*\([[:space:]]*[1-9]`

**Команда:**

```bash
stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: ( %g/ %G)' /boot/grub/grub.cfg
```

**Вывод (stdout + stderr):**

```text
Access: (0644/-rw-r--r--)  Uid: ( 0/ root) Gid: ( 0/ root)
```

## 1.5.1 — Защита жёстких ссылок fs.protected_hardlinks

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `^fs\.protected_hardlinks[[:space:]]*=[[:space:]]*1([[:space:]]|$)`
  - `:[[:space:]]*fs\.protected_hardlinks[[:space:]]*=[[:space:]]*1([[:space:]]|$)`
  - `!fs\.protected_hardlinks[[:space:]]*=[[:space:]]*([02-9]|[0-9]{2,})`

**Команда:**

```bash
sysctl fs.protected_hardlinks
grep -RE '^[[:space:]]*fs\.protected_hardlinks[[:space:]]*=' /etc/sysctl.conf /etc/sysctl.d /run/sysctl.d /usr/lib/sysctl.d /usr/local/lib/sysctl.d 2>/dev/null
```

**Вывод (stdout + stderr):**

```text
fs.protected_hardlinks = 1
/usr/lib/sysctl.d/50-default.conf:fs.protected_hardlinks = 1
/usr/lib/sysctl.d/99-protect-links.conf:fs.protected_hardlinks = 1
```

## 1.5.2 — Защита символических ссылок fs.protected_symlinks

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `^fs\.protected_symlinks[[:space:]]*=[[:space:]]*1([[:space:]]|$)`
  - `:[[:space:]]*fs\.protected_symlinks[[:space:]]*=[[:space:]]*1([[:space:]]|$)`
  - `!fs\.protected_symlinks[[:space:]]*=[[:space:]]*([02-9]|[0-9]{2,})`

**Команда:**

```bash
sysctl fs.protected_symlinks
grep -RE '^[[:space:]]*fs\.protected_symlinks[[:space:]]*=' /etc/sysctl.conf /etc/sysctl.d /run/sysctl.d /usr/lib/sysctl.d /usr/local/lib/sysctl.d 2>/dev/null
```

**Вывод (stdout + stderr):**

```text
fs.protected_symlinks = 1
/usr/lib/sysctl.d/50-default.conf:fs.protected_symlinks = 1
/usr/lib/sysctl.d/99-protect-links.conf:fs.protected_symlinks = 1
```

## 1.5.3 — Ограничение ptrace kernel.yama.ptrace_scope

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `^kernel\.yama\.ptrace_scope[[:space:]]*=[[:space:]]*[123]([[:space:]]|$)`
  - `:[[:space:]]*kernel\.yama\.ptrace_scope[[:space:]]*=[[:space:]]*[123]([[:space:]]|$)`
  - `!kernel\.yama\.ptrace_scope[[:space:]]*=[[:space:]]*([04-9]|[0-9]{2,})`

**Команда:**

```bash
sysctl kernel.yama.ptrace_scope
grep -RE '^[[:space:]]*kernel\.yama\.ptrace_scope[[:space:]]*=' /etc/sysctl.conf /etc/sysctl.d /run/sysctl.d /usr/lib/sysctl.d /usr/local/lib/sysctl.d 2>/dev/null
```

**Вывод (stdout + stderr):**

```text
kernel.yama.ptrace_scope = 1
/etc/sysctl.d/10-ptrace.conf:kernel.yama.ptrace_scope = 1
```

## 1.5.4 — Запрет дампов suid-программ fs.suid_dumpable

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** не найден обязательный шаблон: ^fs\.suid_dumpable[[:space:]]*=[[:space:]]*0([[:space:]]|$)
- **Шаблоны:**
  - `^fs\.suid_dumpable[[:space:]]*=[[:space:]]*0([[:space:]]|$)`
  - `:[[:space:]]*fs\.suid_dumpable[[:space:]]*=[[:space:]]*0([[:space:]]|$)`
  - `!fs\.suid_dumpable[[:space:]]*=[[:space:]]*([1-9]|[0-9]{2,})`

**Команда:**

```bash
sysctl fs.suid_dumpable
grep -RE '^[[:space:]]*fs\.suid_dumpable[[:space:]]*=' /etc/sysctl.conf /etc/sysctl.d /run/sysctl.d /usr/lib/sysctl.d /usr/local/lib/sysctl.d 2>/dev/null
```

**Вывод (stdout + stderr):**

```text
fs.suid_dumpable = 2
```

## 1.5.5 — Ограничение доступа к журналу ядра dmesg_restrict

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** не найден обязательный шаблон: :[[:space:]]*kernel\.dmesg_restrict[[:space:]]*=[[:space:]]*1([[:space:]]|$)
- **Шаблоны:**
  - `^kernel\.dmesg_restrict[[:space:]]*=[[:space:]]*1([[:space:]]|$)`
  - `:[[:space:]]*kernel\.dmesg_restrict[[:space:]]*=[[:space:]]*1([[:space:]]|$)`
  - `!kernel\.dmesg_restrict[[:space:]]*=[[:space:]]*([02-9]|[0-9]{2,})`

**Команда:**

```bash
sysctl kernel.dmesg_restrict
grep -RE '^[[:space:]]*kernel\.dmesg_restrict[[:space:]]*=' /etc/sysctl.conf /etc/sysctl.d /run/sysctl.d /usr/lib/sysctl.d /usr/local/lib/sysctl.d 2>/dev/null
```

**Вывод (stdout + stderr):**

```text
kernel.dmesg_restrict = 1
```

## 1.5.6 — Отсутствие пакета prelink

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 1
- **Причина / правило:** вывод пустой

**Команда:**

```bash
dpkg-query -s prelink &>/dev/null && echo "prelink is installed"
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.5.7 — Отключение службы отчётов об ошибках apport

- **Статус:** FAIL
- **Режим:** empty
- **Код возврата:** 0
- **Причина / правило:** вывод не пустой

**Команда:**

```bash
dpkg-query -s apport &> /dev/null && grep -Psi -- '^\h*enabled\h*=\h*[^0]\b' /etc/default/apport
systemctl is-active apport.service | grep '^active'
```

**Вывод (stdout + stderr):**

```text
enabled=1
active
```

## 1.5.8 — Сокрытие адресов ядра kernel.kptr_restrict

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `^kernel\.kptr_restrict[[:space:]]*=[[:space:]]*[12]([[:space:]]|$)`
  - `:[[:space:]]*kernel\.kptr_restrict[[:space:]]*=[[:space:]]*[12]([[:space:]]|$)`
  - `!kernel\.kptr_restrict[[:space:]]*=[[:space:]]*([03-9]|[0-9]{2,})`

**Команда:**

```bash
sysctl kernel.kptr_restrict
grep -RE '^[[:space:]]*kernel\.kptr_restrict[[:space:]]*=' /etc/sysctl.conf /etc/sysctl.d /run/sysctl.d /usr/lib/sysctl.d /usr/local/lib/sysctl.d 2>/dev/null
```

**Вывод (stdout + stderr):**

```text
kernel.kptr_restrict = 1
/etc/sysctl.d/10-kernel-hardening.conf:kernel.kptr_restrict = 1
```

## 1.5.9 — Полная рандомизация адресного пространства ASLR

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** не найден обязательный шаблон: :[[:space:]]*kernel\.randomize_va_space[[:space:]]*=[[:space:]]*2([[:space:]]|$)
- **Шаблоны:**
  - `^kernel\.randomize_va_space[[:space:]]*=[[:space:]]*2([[:space:]]|$)`
  - `:[[:space:]]*kernel\.randomize_va_space[[:space:]]*=[[:space:]]*2([[:space:]]|$)`
  - `!kernel\.randomize_va_space[[:space:]]*=[[:space:]]*([013-9]|[0-9]{2,})`

**Команда:**

```bash
sysctl kernel.randomize_va_space
grep -RE '^[[:space:]]*kernel\.randomize_va_space[[:space:]]*=' /etc/sysctl.conf /etc/sysctl.d /run/sysctl.d /usr/lib/sysctl.d /usr/local/lib/sysctl.d 2>/dev/null
```

**Вывод (stdout + stderr):**

```text
kernel.randomize_va_space = 2
```

## 1.5.10 — Ограничение размера core-файлов

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: :[[:space:]]*\*[[:space:]]+hard[[:space:]]+core[[:space:]]+0([[:space:]]|$)
- **Шаблоны:**
  - `:[[:space:]]*\*[[:space:]]+hard[[:space:]]+core[[:space:]]+0([[:space:]]|$)`

**Команда:**

```bash
grep -RE '^[[:space:]]*\*[[:space:]]+hard[[:space:]]+core[[:space:]]+0' /etc/security/limits.conf /etc/security/limits.d/ 2>/dev/null
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.5.11 — Отключение дампов systemd-coredump ProcessSizeMax

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `!ProcessSizeMax[[:space:]]*=[[:space:]]*([^0]|0[^[:space:]])`

**Команда:**

```bash
systemd-analyze cat-config systemd/coredump.conf | awk '/^\[Coredump\]/{a=1;next}/^\[/{a=0}a' | grep -i '^\h*ProcessSizeMax\h*='
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.5.12 — Отключение хранения дампов systemd-coredump Storage

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `!Storage[[:space:]]*=[[:space:]]*[^n]`
  - `!Storage[[:space:]]*=[[:space:]]*n[^o]`
  - `!Storage[[:space:]]*=[[:space:]]*no[^n]`
  - `!Storage[[:space:]]*=[[:space:]]*non[^e]`
  - `!Storage[[:space:]]*=[[:space:]]*none[^[:space:]]`
  - `!Storage[[:space:]]*=[[:space:]]*[^[:space:]]{0,3}$`

**Команда:**

```bash
systemd-analyze cat-config systemd/coredump.conf | awk '/^\[Coredump\]/{a=1;next}/^\[/{a=0}a' | grep -i '^\h*Storage\h*='
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.6.1 — Отсутствие сведений о системе в MOTD

- **Статус:** FAIL
- **Режим:** empty
- **Код возврата:** 2
- **Причина / правило:** вывод не пустой

**Команда:**

```bash
grep -Psi -- "(\v|\r|\m|\s|\b$(grep ^ID= /etc/os-release | cut -d= -f2 | sed -e 's/"//g')\b)" /etc/motd /run/motd /usr/lib/motd /etc/motd.d/* /run/motd.d/* /usr/lib/motd.d/* /etc/update-motd.d/* 2>/dev/null
```

**Вывод (stdout + stderr):**

```text
/etc/update-motd.d/00-header:#    00-header - create the header of the MOTD
/etc/update-motd.d/00-header:#    Copyright (C) 2009-2010 Canonical Ltd.
/etc/update-motd.d/00-header:#    Authors: Dustin Kirkland <kirkland@canonical.com>
/etc/update-motd.d/00-header:#    This program is free software; you can redistribute it and/or modify
/etc/update-motd.d/00-header:#    it under the terms of the GNU General Public License as published by
/etc/update-motd.d/00-header:#    the Free Software Foundation; either version 2 of the License, or
/etc/update-motd.d/00-header:#    (at your option) any later version.
/etc/update-motd.d/00-header:#    This program is distributed in the hope that it will be useful,
/etc/update-motd.d/00-header:#    but WITHOUT ANY WARRANTY; without even the implied warranty of
/etc/update-motd.d/00-header:#    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
/etc/update-motd.d/00-header:#    GNU General Public License for more details.
/etc/update-motd.d/00-header:#    You should have received a copy of the GNU General Public License along
/etc/update-motd.d/00-header:#    with this program; if not, write to the Free Software Foundation, Inc.,
/etc/update-motd.d/00-header:#    51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.
/etc/update-motd.d/00-header:[ -r /etc/lsb-release ] && . /etc/lsb-release
/etc/update-motd.d/00-header:if [ -z "$DISTRIB_DESCRIPTION" ] && [ -x /usr/bin/lsb_release ]; then
/etc/update-motd.d/00-header:	# Fall back to using the very slow lsb_release utility
/etc/update-motd.d/00-header:	DISTRIB_DESCRIPTION=$(lsb_release -s -d)
/etc/update-motd.d/00-header:printf "Welcome to %s (%s %s %s)\n" "$DISTRIB_DESCRIPTION" "$(uname -o)" "$(uname -r)" "$(uname -m)"
/etc/update-motd.d/10-help-text:#    10-help-text - print the help text associated with the distro
/etc/update-motd.d/10-help-text:#    Copyright (C) 2009-2010 Canonical Ltd.
/etc/update-motd.d/10-help-text:#    Authors: Dustin Kirkland <kirkland@canonical.com>,
/etc/update-motd.d/10-help-text:#             Brian Murray <brian@canonical.com>
/etc/update-motd.d/10-help-text:#    This program is free software; you can redistribute it and/or modify
/etc/update-motd.d/10-help-text:#    it under the terms of the GNU General Public License as published by
/etc/update-motd.d/10-help-text:#    the Free Software Foundation; either version 2 of the License, or
/etc/update-motd.d/10-help-text:#    (at your option) any later version.
/etc/update-motd.d/10-help-text:#    This program is distributed in the hope that it will be useful,
/etc/update-motd.d/10-help-text:#    but WITHOUT ANY WARRANTY; without even the implied warranty of
/etc/update-motd.d/10-help-text:#    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
/etc/update-motd.d/10-help-text:#    GNU General Public License for more details.
/etc/update-motd.d/10-help-text:#    You should have received a copy of the GNU General Public License along
/etc/update-motd.d/10-help-text:#    with this program; if not, write to the Free Software Foundation, Inc.,
/etc/update-motd.d/10-help-text:#    51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.
/etc/update-motd.d/10-help-text:printf "\n"
/etc/update-motd.d/10-help-text:printf " * Documentation:  https://help.ubuntu.com\n"
/etc/update-motd.d/10-help-text:printf " * Management:     https://landscape.canonical.com\n"
/etc/update-motd.d/10-help-text:printf " * Support:        https://ubuntu.com/pro\n"
/etc/update-motd.d/50-landscape-sysinfo:# don't try refresh this more than once per minute
/etc/update-motd.d/50-landscape-sysinfo:# Due to cpu consumption and login delays (LP: #1893716)
/etc/update-motd.d/50-landscape-sysinfo:[ -r "$CACHE" ] && HAS_CACHE="TRUE"
/etc/update-motd.d/50-landscape-sysinfo:[ -z "$(find "$CACHE" -newermt 'now-1 minutes' 2> /dev/null)" ] && CACHE_NEEDS_UPDATE="TRUE"
/etc/update-motd.d/50-landscape-sysinfo:if [ "$HAS_CACHE" = "TRUE" ] && [ "$CACHE_NEEDS_UPDATE" = "FALSE" ]; then
/etc/update-motd.d/50-landscape-sysinfo:    cat "$CACHE"
/etc/update-motd.d/50-landscape-sysinfo:    SYSINFO=""
/etc/update-motd.d/50-landscape-sysinfo:    # pam_motd does not carry the environment
/etc/update-motd.d/50-landscape-sysinfo:    [ -f /etc/default/locale ] && . /etc/default/locale
/etc/update-motd.d/50-landscape-sysinfo:    export LANG
/etc/update-motd.d/50-landscape-sysinfo:    CORES=$(grep -c ^processor /proc/cpuinfo 2>/dev/null)
/etc/update-motd.d/50-landscape-sysinfo:    [ "$CORES" -eq "0" ] && CORES=1
/etc/update-motd.d/50-landscape-sysinfo:    THRESHOLD="${CORES:-1}.0"
/etc/update-motd.d/50-landscape-sysinfo:    if [ $(echo "`cut -f1 -d ' ' /proc/loadavg` < $THRESHOLD" | bc) -eq 1 ]; then
/etc/update-motd.d/50-landscape-sysinfo:        SYSINFO=$(printf "\n System information as of %s\n\n%s\n" \
/etc/update-motd.d/50-landscape-sysinfo:            "$(/bin/date)" \
/etc/update-motd.d/50-landscape-sysinfo:            "$(/usr/bin/landscape-sysinfo)")
/etc/update-motd.d/50-landscape-sysinfo:        echo "$SYSINFO" 2>/dev/null >"$CACHE" || true
/etc/update-motd.d/50-landscape-sysinfo:        chmod 0644 "$CACHE" 2>/dev/null || true
/etc/update-motd.d/50-landscape-sysinfo:    else
/etc/update-motd.d/50-landscape-sysinfo:        SYSINFO=$(printf "\n System information disabled due to load higher than %s\n" "$THRESHOLD")
/etc/update-motd.d/50-landscape-sysinfo:        if [ "$HAS_CACHE" = "TRUE" ]; then
/etc/update-motd.d/50-landscape-sysinfo:            if ! grep -q "System information as of" $CACHE 2>/dev/null; then
/etc/update-motd.d/50-landscape-sysinfo:                # do not replace a formerly good result due to load
/etc/update-motd.d/50-landscape-sysinfo:                echo "$SYSINFO" 2>/dev/null >"$CACHE" || true
/etc/update-motd.d/50-landscape-sysinfo:                chmod 0644 "$CACHE" 2>/dev/null || true
/etc/update-motd.d/50-landscape-sysinfo:            else
/etc/update-motd.d/50-landscape-sysinfo:                SYSINFO=$(cat "$CACHE")
/etc/update-motd.d/50-landscape-sysinfo:            fi
/etc/update-motd.d/50-landscape-sysinfo:        fi
/etc/update-motd.d/50-landscape-sysinfo:    fi
/etc/update-motd.d/50-landscape-sysinfo:    printf "%s\n" "$SYSINFO"
/etc/update-motd.d/50-landscape-sysinfo:exit 0
/etc/update-motd.d/50-motd-news:#    50-motd-news - print the live news from the Ubuntu wire
/etc/update-motd.d/50-motd-news:#    Copyright (C) 2016-2020 Canonical Ltd.
/etc/update-motd.d/50-motd-news:#    Copyright (C) 2016-2017 Dustin Kirkland
/etc/update-motd.d/50-motd-news:#    Authors: Dustin Kirkland <kirkland@canonical.com>
/etc/update-motd.d/50-motd-news:#             Steve Langasek <steve.langasek@canonical.com>
/etc/update-motd.d/50-motd-news:#    This program is free software; you can redistribute it and/or modify
/etc/update-motd.d/50-motd-news:#    it under the terms of the GNU General Public License as published by
/etc/update-motd.d/50-motd-news:#    the Free Software Foundation; either version 2 of the License, or
/etc/update-motd.d/50-motd-news:#    (at your option) any later version.
/etc/update-motd.d/50-motd-news:#    This program is distributed in the hope that it will be useful,
/etc/update-motd.d/50-motd-news:#    but WITHOUT ANY WARRANTY; without even the implied warranty of
/etc/update-motd.d/50-motd-news:#    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
/etc/update-motd.d/50-motd-news:#    GNU General Public License for more details.
/etc/update-motd.d/50-motd-news:#    You should have received a copy of the GNU General Public License along
/etc/update-motd.d/50-motd-news:#    with this program; if not, write to the Free Software Foundation, Inc.,
/etc/update-motd.d/50-motd-news:#    51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.
/etc/update-motd.d/50-motd-news:# This program could be rewritten in C or Golang for faster performance.
/etc/update-motd.d/50-motd-news:# Or it could be rewritten in Python or another higher level language
/etc/update-motd.d/50-motd-news:# for more modularity.
/etc/update-motd.d/50-motd-news:# However, I've insisted on shell here for transparency!
/etc/update-motd.d/50-motd-news:#                                                                     - Dustin
/etc/update-motd.d/50-motd-news:# Source the local configuration
/etc/update-motd.d/50-motd-news:[ -r /etc/default/motd-news ] && . /etc/default/motd-news
/etc/update-motd.d/50-motd-news:# Exit immediately, unless we're enabled
/etc/update-motd.d/50-motd-news:# This makes this script very easy to disable in /etc/default/motd-news configuration
/etc/update-motd.d/50-motd-news:[ "$ENABLED" = "1" ] || exit 0
/etc/update-motd.d/50-motd-news:# Ensure sane defaults
/etc/update-motd.d/50-motd-news:[ -n "$URLS" ] || URLS="https://motd.ubuntu.com"
/etc/update-motd.d/50-motd-news:[ -n "$WAIT" ] || WAIT=5
/etc/update-motd.d/50-motd-news:[ -n "$CACHE" ] || CACHE="/var/cache/motd-news"
/etc/update-motd.d/50-motd-news:[ "$1" = "--force" ] && FORCED=1
/etc/update-motd.d/50-motd-news:# Ensure we print safely, maximum of the first 10 lines,
/etc/update-motd.d/50-motd-news:# maximum of the first 80 chars per line, no control chars
/etc/update-motd.d/50-motd-news:safe_print() {
/etc/update-motd.d/50-motd-news:	cat "$1" | head -n 10 | tr -d '\000-\011\013\014\016-\037' | cut -c -80
/etc/update-motd.d/50-motd-news:# If we're not forcing an update, and we have a cached motd-news file,
/etc/update-motd.d/50-motd-news:# then just print it and exit as quickly as possible, for login performance.
/etc/update-motd.d/50-motd-news:# Note that systemd should keep this cache file up to date, asynchronously
/etc/update-motd.d/50-motd-news:if [ "$FORCED" != "1" ]; then
/etc/update-motd.d/50-motd-news:  	if [ -r $CACHE ]; then
/etc/update-motd.d/50-motd-news:		echo
/etc/update-motd.d/50-motd-news:		safe_print $CACHE
/etc/update-motd.d/50-motd-news:	elif [ "$(id -u)" -eq 0 ]; then
/etc/update-motd.d/50-motd-news:		: > $CACHE
/etc/update-motd.d/50-motd-news:	fi
/etc/update-motd.d/50-motd-news:	exit 0
/etc/update-motd.d/50-motd-news:# If we've made it here, we've been given the --force argument,
/etc/update-motd.d/50-motd-news:# probably from the systemd motd-news.service.  Let's update...
/etc/update-motd.d/50-motd-news:# Abort early if wget is missing
/etc/update-motd.d/50-motd-news:[ -x /usr/bin/wget ] || exit 0
/etc/update-motd.d/50-motd-news:# Generate our temp files, clean up when done
/etc/update-motd.d/50-motd-news:NEWS=$(mktemp) || exit 1
/etc/update-motd.d/50-motd-news:ERR=$(mktemp) || exit 1
/etc/update-motd.d/50-motd-news:CLOUD=$(mktemp) || exit 1
/etc/update-motd.d/50-motd-news:trap "rm -f $NEWS $ERR $CLOUD" HUP INT QUIT ILL TRAP KILL BUS TERM
/etc/update-motd.d/50-motd-news:# Construct a user agent, similar to Firefox/Chrome/Safari/IE to
/etc/update-motd.d/50-motd-news:# ensure a proper, tailored, accurate message of the day
/etc/update-motd.d/50-motd-news:# wget browser version, for debug purposes
/etc/update-motd.d/50-motd-news:wget_ver="$(dpkg -l wget | awk '$1 == "ii" { print($3); exit(0); }')"
/etc/update-motd.d/50-motd-news:# Distribution version, for messages releated to this Ubuntu release
/etc/update-motd.d/50-motd-news:. /etc/lsb-release
/etc/update-motd.d/50-motd-news:lsb=$(echo "$DISTRIB_DESCRIPTION" | sed -e "s/ /\//g")
/etc/update-motd.d/50-motd-news:codename="$DISTRIB_CODENAME"
/etc/update-motd.d/50-motd-news:# Kernel version and CPU type, for messages related to a particular revision or hardware
/etc/update-motd.d/50-motd-news:platform="$(uname -o)/$(uname -r)/$(uname -m)"
/etc/update-motd.d/50-motd-news:arch="$(uname -m)"
/etc/update-motd.d/50-motd-news:cpu="$(grep -m1 "^model name" /proc/cpuinfo | sed -e "s/.*: //" -e "s:\s\+:/:g")"
/etc/update-motd.d/50-motd-news:if [ -x /usr/bin/cloud-id ]; then
/etc/update-motd.d/50-motd-news:    /usr/bin/cloud-id > "$CLOUD" 2>/dev/null
/etc/update-motd.d/50-motd-news:    if [ "$?" -eq "0" ]; then
/etc/update-motd.d/50-motd-news:        # sanitize it a bit, just in case
/etc/update-motd.d/50-motd-news:        cloud_id=$(cut -c -40 "${CLOUD}" | tr -c -d '[:alnum:]')
/etc/update-motd.d/50-motd-news:        if [ -z "${cloud_id}" ]; then
/etc/update-motd.d/50-motd-news:            cloud_id="unknown"
/etc/update-motd.d/50-motd-news:        fi
/etc/update-motd.d/50-motd-news:    fi
/etc/update-motd.d/50-motd-news:# Piece together the user agent
/etc/update-motd.d/50-motd-news:USER_AGENT="wget/$wget_ver $lsb $platform $cpu cloud_id/$cloud_id"
/etc/update-motd.d/50-motd-news:# Loop over any configured URLs
/etc/update-motd.d/50-motd-news:for u in $URLS; do
/etc/update-motd.d/50-motd-news:	# Ensure https:// protocol, for security reasons
/etc/update-motd.d/50-motd-news:	case $u in
/etc/update-motd.d/50-motd-news:		https://*)
/etc/update-motd.d/50-motd-news:			true
/etc/update-motd.d/50-motd-news:		;;
/etc/update-motd.d/50-motd-news:		https://motd.ubuntu.com)
/etc/update-motd.d/50-motd-news:			u="$u/$codename/$arch"
/etc/update-motd.d/50-motd-news:		;;
/etc/update-motd.d/50-motd-news:		*)
/etc/update-motd.d/50-motd-news:			continue
/etc/update-motd.d/50-motd-news:		;;
/etc/update-motd.d/50-motd-news:	esac
/etc/update-motd.d/50-motd-news:	# If we're forced, set the wait to much higher (1 minute)
/etc/update-motd.d/50-motd-news:	[ "$FORCED" = "1" ] && WAIT=60
/etc/update-motd.d/50-motd-news:	# Fetch and print the news motd
/etc/update-motd.d/50-motd-news:	result=0
/etc/update-motd.d/50-motd-news:	not_found_is_ok=0
/etc/update-motd.d/50-motd-news:	wget --timeout "$WAIT" -U "$USER_AGENT" -O- --content-on-error "$u" >"$NEWS" 2>"$ERR" || result=$?
/etc/update-motd.d/50-motd-news:	# from wget's manpage: 8   Server issued an error response.
/etc/update-motd.d/50-motd-news:	if [ $result -eq 8 ]; then
/etc/update-motd.d/50-motd-news:		if grep -q "ERROR 404" "$ERR"; then
/etc/update-motd.d/50-motd-news:			# The server's 404 document is the generic, non cloud-specific, motd-news
/etc/update-motd.d/50-motd-news:			# content present in the index.txt file
/etc/update-motd.d/50-motd-news:			not_found_is_ok=1
/etc/update-motd.d/50-motd-news:		fi
/etc/update-motd.d/50-motd-news:	fi
/etc/update-motd.d/50-motd-news:	if [ $result -eq 0 ] || [ $not_found_is_ok -eq 1 ]; then
/etc/update-motd.d/50-motd-news:		echo
/etc/update-motd.d/50-motd-news:		# At most, 10 lines of text, remove control characters, print at most 80 characters per line
/etc/update-motd.d/50-motd-news:		safe_print "$NEWS"
/etc/update-motd.d/50-motd-news:		# Try to update the cache
/etc/update-motd.d/50-motd-news:		safe_print "$NEWS" 2>/dev/null >$CACHE || true
/etc/update-motd.d/50-motd-news:	else
/etc/update-motd.d/50-motd-news:		: > "$CACHE"
/etc/update-motd.d/50-motd-news: 	fi
/etc/update-motd.d/50-motd-news:rm -f "$NEWS" "$ERR" "$CLOUD"
/etc/update-motd.d/50-motd-news:exit 0
/etc/update-motd.d/85-fwupd:if [ -f /run/motd.d/85-fwupd ]; then
/etc/update-motd.d/85-fwupd:        cat /run/motd.d/85-fwupd
/etc/update-motd.d/90-updates-available:stamp="/var/lib/update-notifier/updates-available"
/etc/update-motd.d/90-updates-available:[ ! -r "$stamp" ] || cat "$stamp"
/etc/update-motd.d/90-updates-available:find $stamp -newermt 'now-7 days' 2> /dev/null | grep -q -m 1 '.' || /usr/share/update-notifier/notify-updates-outdated
/etc/update-motd.d/91-contract-ua-esm-status:contract_status_stamp="/var/lib/ubuntu-advantage/messages/motd-contract-status"
/etc/update-motd.d/91-contract-ua-esm-status:[ ! -r "$contract_status_stamp" ] || cat "$contract_status_stamp"
/etc/update-motd.d/91-contract-ua-esm-status:auto_attach_stamp="/var/lib/ubuntu-advantage/messages/motd-auto-attach-status"
/etc/update-motd.d/91-contract-ua-esm-status:[ ! -r "$auto_attach_stamp" ] || cat "$auto_attach_stamp"
/etc/update-motd.d/91-release-upgrade:# if the current release is under development there won't be a new one
/etc/update-motd.d/91-release-upgrade:[ -r /etc/lsb-release ] && . /etc/lsb-release
/etc/update-motd.d/91-release-upgrade:if [ -z "$DISTRIB_DESCRIPTION" ] && command -v lsb_release > /dev/null; then
/etc/update-motd.d/91-release-upgrade:    DISTRIB_DESCRIPTION=$(lsb_release -s -d)
/etc/update-motd.d/91-release-upgrade:if [ "$(echo "$DISTRIB_DESCRIPTION" | cut -d' ' -f4)" = "(development" ]; then
/etc/update-motd.d/91-release-upgrade:    exit 0
/etc/update-motd.d/91-release-upgrade:# if it is non-root user, skip
/etc/update-motd.d/91-release-upgrade:if [ $(id -u) -ne 0 ]; then
/etc/update-motd.d/91-release-upgrade:    exit 0
/etc/update-motd.d/91-release-upgrade:if [ -x /usr/lib/ubuntu-release-upgrader/release-upgrade-motd ]; then
/etc/update-motd.d/91-release-upgrade:    exec /usr/lib/ubuntu-release-upgrader/release-upgrade-motd
/etc/update-motd.d/92-unattended-upgrades:if [ -x /usr/share/unattended-upgrades/update-motd-unattended-upgrades ]; then
/etc/update-motd.d/92-unattended-upgrades:    exec /usr/share/unattended-upgrades/update-motd-unattended-upgrades
/etc/update-motd.d/95-hwe-eol:# this stamp is created and updated by /usr/lib/update-notifier/update-motd-hwe-eol
/etc/update-motd.d/95-hwe-eol:stamp="/var/lib/update-notifier/hwe-eol"
/etc/update-motd.d/95-hwe-eol:# do not try to refresh this more than once per day
/etc/update-motd.d/95-hwe-eol:[ -z "$(find "$stamp" -newermt 'now-1 days' 2> /dev/null)" ] && exit 0
/etc/update-motd.d/95-hwe-eol:if [ -x /usr/lib/update-notifier/update-motd-hwe-eol ]; then
/etc/update-motd.d/95-hwe-eol:    exec /usr/lib/update-notifier/update-motd-hwe-eol
/etc/update-motd.d/97-overlayroot:(egrep "overlayroot|/media/root-ro|/media/root-rw" /proc/mounts 2>/dev/null | sort -r) || true
/etc/update-motd.d/98-fsck-at-reboot:if [ -x /usr/lib/update-notifier/update-motd-fsck-at-reboot ]; then
/etc/update-motd.d/98-fsck-at-reboot:    exec /usr/lib/update-notifier/update-motd-fsck-at-reboot
/etc/update-motd.d/98-reboot-required:if [ -x /usr/lib/update-notifier/update-motd-reboot-required ]; then
/etc/update-motd.d/98-reboot-required:    exec /usr/lib/update-notifier/update-motd-reboot-required
```

## 1.6.2 — Отсутствие сведений о системе в /etc/issue

- **Статус:** FAIL
- **Режим:** empty
- **Код возврата:** 2
- **Причина / правило:** вывод не пустой

**Команда:**

```bash
grep -Psi "(\v|\r|\m|\s|\b$(grep '^ID=' /etc/os-release | cut -d= -f2 | sed -e 's/"//g')\b)" /etc/issue /usr/lib/issue.d/* /etc/issue.d/* /run/issue.d/* 2>/dev/null
```

**Вывод (stdout + stderr):**

```text
/etc/issue:Ubuntu 22.04.5 LTS \n \l
```

## 1.6.3 — Настройка и содержимое /etc/issue.net

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** сработал запрещающий шаблон: !ubuntu
- **Шаблоны:**
  - `^[^[:space:]]`
  - `!No such file or directory`
  - `!ubuntu`
  - `![0-9]+\.[0-9]+\.[0-9]+`

**Команда:**

```bash
cat /etc/issue.net
grep -Psi "(\v|\r|\m|\s|\b$(grep '^ID=' /etc/os-release | cut -d= -f2 | sed -e 's/"//g')\b)" /etc/issue.net 2>/dev/null
```

**Вывод (stdout + stderr):**

```text
Ubuntu 22.04.5 LTS
Ubuntu 22.04.5 LTS
```

## 1.6.4 — Безопасное содержимое файлов pam_motd

- **Статус:** FAIL
- **Режим:** empty
- **Код возврата:** 0
- **Причина / правило:** вывод не пустой

**Команда:**

```bash
for svc in sshd login su gdm-password; do
  f="/etc/pam.d/$svc"; [ -f "$f" ] || f="/usr/lib/pam.d/$svc"; [ -f "$f" ] || continue
  while IFS= read -r line; do
    for p in $(grep -oP '\bmotd=\K\S+' <<< "$line" | tr -d "\"'"); do
      [ -r "$p" ] && grep -Pi "(\v|\r|\m|\s|\b$(grep ^ID= /etc/os-release | cut -d= -f2 | tr -d '"')\b)" "$p" && echo "$f: $line motd=$p"
    done
  done < <(grep -Pi '^\h*session\h+(required|optional)\h+pam_motd\.so\b.*\bmotd=' "$f")
done
```

**Вывод (stdout + stderr):**

```text
Welcome to Ubuntu 22.04.5 LTS (GNU/Linux 5.15.0-202-generic x86_64)
 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/pro
 System information as of Tue Dec 15 09:55:37 AM UTC 2026
  System load:  0.5                 Temperature:             65.0 C
  Usage of /:   75.4% of 467.35GB   Processes:               242
  Memory usage: 45%                 Users logged in:         1
  Swap usage:   0%                  IPv4 address for enp1s0: 192.168.1.13
 * Canonical Workshop gives developers fast, composable, reproducible, and
   secure developer environments that are perfect for agentic workflows.
   https://ubuntu.com/workshop
Expanded Security Maintenance for Applications is not enabled.
62 updates can be applied immediately.
3 of these updates are standard security updates.
To see these additional updates run: apt list --upgradable
Enable ESM Apps to receive additional future security updates.
See https://ubuntu.com/esm or run: sudo pro status
New release '24.04.5 LTS' available.
Run 'do-release-upgrade' to upgrade to it.
*** System restart required ***
/etc/pam.d/sshd: session    optional     pam_motd.so  motd=/run/motd.dynamic motd=/run/motd.dynamic
Welcome to Ubuntu 22.04.5 LTS (GNU/Linux 5.15.0-202-generic x86_64)
 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/pro
 System information as of Tue Dec 15 09:55:37 AM UTC 2026
  System load:  0.5                 Temperature:             65.0 C
  Usage of /:   75.4% of 467.35GB   Processes:               242
  Memory usage: 45%                 Users logged in:         1
  Swap usage:   0%                  IPv4 address for enp1s0: 192.168.1.13
 * Canonical Workshop gives developers fast, composable, reproducible, and
   secure developer environments that are perfect for agentic workflows.
   https://ubuntu.com/workshop
Expanded Security Maintenance for Applications is not enabled.
62 updates can be applied immediately.
3 of these updates are standard security updates.
To see these additional updates run: apt list --upgradable
Enable ESM Apps to receive additional future security updates.
See https://ubuntu.com/esm or run: sudo pro status
New release '24.04.5 LTS' available.
Run 'do-release-upgrade' to upgrade to it.
*** System restart required ***
/etc/pam.d/login: session    optional   pam_motd.so motd=/run/motd.dynamic motd=/run/motd.dynamic
```

## 1.6.5 — Настройка баннера SSH sshd Banner

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 2
- **Причина / правило:** не найден обязательный шаблон: ^[^[:space:]]
- **Шаблоны:**
  - `^[^[:space:]]`
  - `!No such file or directory`
  - `!ubuntu`
  - `![0-9]+\.[0-9]+\.[0-9]+`

**Команда:**

```bash
[ -e "$(sshd -T | awk '$1 == "banner" {print $2}')" ] && cat "$(sshd -T | awk '$1 == "banner" {print $2}')"
grep -Psi -- "(\v|\r|\m|\s|\b$(grep '^ID=' /etc/os-release | cut -d= -f2 | sed -e 's/"//g')\b)" "$(sshd -T | awk '$1 == "banner" {print $2}')" 2>/dev/null
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.6.6 — Права доступа к файлам MOTD

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `!Access:[[:space:]]*\(0[0-7][5-7][0-7]`
  - `!Access:[[:space:]]*\(0[0-7][0-7][5-7]`
  - `!Uid:[[:space:]]*\([[:space:]]*[1-9][0-9]*/`
  - `!Gid:[[:space:]]*[({][[:space:]]*[1-9][0-9]*/`

**Команда:**

```bash
stat -Lc 'File: %n  Access: (%a/%A)  Uid: ( %u/ %U)  Gid: ( %g/ %G)' /etc/motd /run/motd /usr/lib/motd /etc/motd.d/* /run/motd.d/* /usr/lib/motd.d/* /etc/update-motd.d/* 2>/dev/null
```

**Вывод (stdout + stderr):**

```text
File: /run/motd.d/85-fwupd  Access: (644/-rw-r--r--)  Uid: ( 0/ root)  Gid: ( 0/ root)
File: /etc/update-motd.d/00-header  Access: (755/-rwxr-xr-x)  Uid: ( 0/ root)  Gid: ( 0/ root)
File: /etc/update-motd.d/10-help-text  Access: (755/-rwxr-xr-x)  Uid: ( 0/ root)  Gid: ( 0/ root)
File: /etc/update-motd.d/50-landscape-sysinfo  Access: (755/-rwxr-xr-x)  Uid: ( 0/ root)  Gid: ( 0/ root)
File: /etc/update-motd.d/50-motd-news  Access: (755/-rwxr-xr-x)  Uid: ( 0/ root)  Gid: ( 0/ root)
File: /etc/update-motd.d/85-fwupd  Access: (755/-rwxr-xr-x)  Uid: ( 0/ root)  Gid: ( 0/ root)
File: /etc/update-motd.d/90-updates-available  Access: (755/-rwxr-xr-x)  Uid: ( 0/ root)  Gid: ( 0/ root)
File: /etc/update-motd.d/91-contract-ua-esm-status  Access: (755/-rwxr-xr-x)  Uid: ( 0/ root)  Gid: ( 0/ root)
File: /etc/update-motd.d/91-release-upgrade  Access: (755/-rwxr-xr-x)  Uid: ( 0/ root)  Gid: ( 0/ root)
File: /etc/update-motd.d/92-unattended-upgrades  Access: (755/-rwxr-xr-x)  Uid: ( 0/ root)  Gid: ( 0/ root)
File: /etc/update-motd.d/95-hwe-eol  Access: (755/-rwxr-xr-x)  Uid: ( 0/ root)  Gid: ( 0/ root)
File: /etc/update-motd.d/97-overlayroot  Access: (755/-rwxr-xr-x)  Uid: ( 0/ root)  Gid: ( 0/ root)
File: /etc/update-motd.d/98-fsck-at-reboot  Access: (755/-rwxr-xr-x)  Uid: ( 0/ root)  Gid: ( 0/ root)
File: /etc/update-motd.d/98-reboot-required  Access: (755/-rwxr-xr-x)  Uid: ( 0/ root)  Gid: ( 0/ root)
```

## 1.6.7 — Права доступа к /etc/issue

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `Access:[[:space:]]*\(0[0-7][0-4][0-4]/`
  - `Uid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root\)`
  - `Gid:[[:space:]]*[{][[:space:]]*0/[[:space:]]*root\)`
  - `!Access:[[:space:]]*\(0[0-7][5-7][0-7]`
  - `!Access:[[:space:]]*\(0[0-7][0-7][5-7]`
  - `!Uid:[[:space:]]*\([[:space:]]*[1-9][0-9]*/`
  - `!Gid:[[:space:]]*[({][[:space:]]*[1-9][0-9]*/`

**Команда:**

```bash
stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: { %g/ %G)' /etc/issue /usr/lib/issue.d/* /etc/issue.d/* /run/issue.d/* 2>/dev/null
```

**Вывод (stdout + stderr):**

```text
Access: (0644/-rw-r--r--)  Uid: ( 0/ root) Gid: { 0/ root)
```

## 1.6.8 — Права доступа к /etc/issue.net

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `Access:[[:space:]]*\(0[0-7][0-4][0-4]/`
  - `Uid:[[:space:]]*\([[:space:]]*0/[[:space:]]*root\)`
  - `Gid:[[:space:]]*[{][[:space:]]*0/[[:space:]]*root\)`
  - `!Access:[[:space:]]*\(0[0-7][5-7][0-7]`
  - `!Access:[[:space:]]*\(0[0-7][0-7][5-7]`
  - `!Uid:[[:space:]]*\([[:space:]]*[1-9][0-9]*/`
  - `!Gid:[[:space:]]*[({][[:space:]]*[1-9][0-9]*/`

**Команда:**

```bash
stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: { %g/ %G)' /etc/issue.net 2>/dev/null
```

**Вывод (stdout + stderr):**

```text
Access: (0644/-rw-r--r--)  Uid: ( 0/ root) Gid: { 0/ root)
```

## 1.6.9 — Права доступа к файлам pam_motd

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 0
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `!Access:[[:space:]]*\(0[0-7][5-7][0-7]`
  - `!Access:[[:space:]]*\(0[0-7][0-7][5-7]`
  - `!Uid:[[:space:]]*\([[:space:]]*[1-9][0-9]*/`
  - `!Gid:[[:space:]]*[({][[:space:]]*[1-9][0-9]*/`

**Команда:**

```bash
grep -hPo 'motd=\K\S+' /etc/pam.d/* 2>/dev/null | sort -u | xargs -r stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: { %g/ %G)'
```

**Вывод (stdout + stderr):**

```text
Access: (0644/-rw-r--r--)  Uid: ( 0/ root) Gid: { 0/ root)
```

## 1.6.10 — Права доступа к баннеру SSH

- **Статус:** PASS
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** все условия выполнены
- **Шаблоны:**
  - `!Access:[[:space:]]*\(0[0-7][5-7][0-7]`
  - `!Access:[[:space:]]*\(0[0-7][0-7][5-7]`
  - `!Uid:[[:space:]]*\([[:space:]]*[1-9][0-9]*/`
  - `!Gid:[[:space:]]*[({][[:space:]]*[1-9][0-9]*/`

**Команда:**

```bash
banner=$(sshd -T | grep -Pi -- '^banner\h+\/\H+') && stat -Lc 'Access: (%#a/%A)  Uid: ( %u/ %U) Gid: { %g/ %G)' $banner 2>/dev/null
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.7.1 — Баннер входа GDM

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: ^false[[:space:]]+false[[:space:]]+true[[:space:]]+'[^']+'
- **Шаблоны:**
  - `^false[[:space:]]+false[[:space:]]+true[[:space:]]+'[^']+'`

**Команда:**

```bash
gsettings writable org.gnome.login-screen banner-message-enable
gsettings writable org.gnome.login-screen banner-message-text
gsettings get org.gnome.login-screen banner-message-enable
gsettings get org.gnome.login-screen banner-message-text
```

**Вывод (stdout + stderr):**

```text
No schemas installed
No schemas installed
No schemas installed
No schemas installed
```

## 1.7.2 — Скрытие списка пользователей в GDM

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: ^false[[:space:]]+true([[:space:]]|$)
- **Шаблоны:**
  - `^false[[:space:]]+true([[:space:]]|$)`

**Команда:**

```bash
gsettings writable org.gnome.login-screen disable-user-list
gsettings get org.gnome.login-screen disable-user-list
```

**Вывод (stdout + stderr):**

```text
No schemas installed
No schemas installed
```

## 1.7.3 — Блокировка экрана GDM

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: ^false[[:space:]]+false[[:space:]]+uint32[[:space:]]+[0-5][[:space:]]+uint32[[:space:]]+([1-9]|[1-9][0-9]|[1-8][0-9]{2}|900)([[:space:]]|$)
- **Шаблоны:**
  - `^false[[:space:]]+false[[:space:]]+uint32[[:space:]]+[0-5][[:space:]]+uint32[[:space:]]+([1-9]|[1-9][0-9]|[1-8][0-9]{2}|900)([[:space:]]|$)`

**Команда:**

```bash
gsettings writable org.gnome.desktop.session idle-delay
gsettings writable org.gnome.desktop.screensaver lock-delay
gsettings get org.gnome.desktop.screensaver lock-delay
gsettings get org.gnome.desktop.session idle-delay
```

**Вывод (stdout + stderr):**

```text
No schemas installed
No schemas installed
No schemas installed
No schemas installed
```

## 1.7.4 — Отключение автомонтирования в GDM

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: ^false[[:space:]]+false[[:space:]]+false[[:space:]]+false([[:space:]]|$)
- **Шаблоны:**
  - `^false[[:space:]]+false[[:space:]]+false[[:space:]]+false([[:space:]]|$)`

**Команда:**

```bash
gsettings writable org.gnome.desktop.media-handling automount
gsettings writable org.gnome.desktop.media-handling automount-open
gsettings get org.gnome.desktop.media-handling automount
gsettings get org.gnome.desktop.media-handling automount-open
```

**Вывод (stdout + stderr):**

```text
No schemas installed
No schemas installed
No schemas installed
No schemas installed
```

## 1.7.5 — Запрет автозапуска в GDM

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: ^false[[:space:]]+true([[:space:]]|$)
- **Шаблоны:**
  - `^false[[:space:]]+true([[:space:]]|$)`

**Команда:**

```bash
gsettings writable org.gnome.desktop.media-handling autorun-never
gsettings get org.gnome.desktop.media-handling autorun-never
```

**Вывод (stdout + stderr):**

```text
No schemas installed
No schemas installed
```

## 1.7.6 — Отключение XDMCP в GDM

- **Статус:** PASS
- **Режим:** empty
- **Код возврата:** 2
- **Причина / правило:** вывод пустой

**Команда:**

```bash
awk '/\[xdmcp\]/{f=1;next}/\[/{f=0}f&&/^\s*Enable\s*=\s*true/{print FILENAME": "$0}' /etc/gdm3/custom.conf /etc/gdm3/daemon.conf /etc/gdm/custom.conf /etc/gdm/daemon.conf 2>/dev/null
```

**Вывод (stdout + stderr):**

```text
(вывод пустой)
```

## 1.7.7 — Отключение Xwayland в GDM

- **Статус:** FAIL
- **Режим:** match
- **Код возврата:** 1
- **Причина / правило:** не найден обязательный шаблон: ^WaylandEnable[[:space:]]*=[[:space:]]*false([[:space:]]|$)
- **Шаблоны:**
  - `^WaylandEnable[[:space:]]*=[[:space:]]*false([[:space:]]|$)`

**Команда:**

```bash
sed -n '/\[daemon\]/,/\[/p' /etc/gdm/custom.conf | grep -Psi '^\h*waylandenable\b'
```

**Вывод (stdout + stderr):**

```text
sed: can't read /etc/gdm/custom.conf: No such file or directory
```

