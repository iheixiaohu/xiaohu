#!/usr/bin/env bash
# 只读巡检：在服务器上执行，不修改任何配置
set -u
echo "== identity =="; hostname; grep -E '^(PRETTY_NAME|VERSION)=' /etc/os-release 2>/dev/null; uname -r
echo "== uptime/load =="; uptime
echo "== cpu/mem =="; echo "cores: $(nproc)"; free -h
echo "== disk =="; df -hT -x tmpfs -x devtmpfs
echo "== listening ports =="; ss -tulnp 2>/dev/null | head -n 40
echo "== failed services =="; systemctl --failed --no-legend 2>/dev/null
echo "== key services =="; systemctl is-active sing-box snell-server pagermaid ssh 2>/dev/null
echo "== top processes by mem =="; ps -eo pid,comm,%cpu,%mem --sort=-%mem | head -n 8
echo "== reboot required =="; [ -f /var/run/reboot-required ] && echo yes || echo no
echo "== pending updates (cached lists) =="; apt list --upgradable 2>/dev/null | tail -n +2 | wc -l
echo "== ssh config highlights =="; grep -RhiE '^(PermitRootLogin|PasswordAuthentication|PubkeyAuthentication|Port) ' /etc/ssh/sshd_config /etc/ssh/sshd_config.d/ 2>/dev/null | head -n 20
echo "== firewall =="; if command -v ufw >/dev/null 2>&1; then ufw status 2>/dev/null | head -n 3; elif command -v firewall-cmd >/dev/null 2>&1; then firewall-cmd --state 2>/dev/null; else echo "no ufw/firewalld found"; fi
echo "== recent logins =="; last -n 5 -w 2>/dev/null | head -n 8
