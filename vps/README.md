# vps

VPS 运维脚本与 systemd 服务模板备份。

## 内容

- `scripts/audit-readonly.sh`：只读巡检脚本，在服务器上执行，不修改任何配置。检查系统版本、负载、内存、磁盘、监听端口、失败服务、关键服务状态、待更新、SSH 配置要点、防火墙与最近登录。
- `scripts/ssh_proxy.py`：通过环境变量 `https_proxy` 的 HTTP CONNECT 代理转发 SSH 连接的助手脚本，供 SSH 的 ProxyCommand 使用；代理凭据只在运行时从环境变量读取，不写死在脚本里。
- `systemd/pagermaid.service`：PagerMaid 服务单元。
- `systemd/sing-box.service.template`：sing-box 服务单元模板，细节以服务器上 `systemctl cat sing-box` 为准。
- `systemd/snell-server.service.template`：Snell 服务单元模板，细节以服务器上 `systemctl cat snell-server` 为准。

## 注意

不提交节点密钥、预共享密钥、Telegram 会话或任何真实凭据；
服务器上的真实配置以服务器本身为准，这里只存模板和流程。
