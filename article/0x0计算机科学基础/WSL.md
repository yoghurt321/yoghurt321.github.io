---
created: 2026-03-20T23:33
updated: 2026-12-05T23:26
---
### 部署WSL
下载wsl.2.6.3.0.x64.msi，[下载链接](https://github.com/microsoft/WSL/releases/download/2.6.3/wsl.2.6.3.0.x64.msi)
```
# 运行安装
wsl --install
```
重启
```
# 验证
wsl --status
```
### 部署Linux虚拟机
```
# 查看可用的发行版
wsl -l -o
wsl --list --online

# 安装 Ubuntu 22.04（推荐）
wsl --install -d Ubuntu-22.04

# 检查是否安装成功
wsl -d 22.04

#启动虚拟机(首次启动会提示创建用户名和密码)
wsl
```
### 虚拟机操作

#### 常用命令

```
# 关机
wsl --shutdown

# 检查虚拟机状态
wsl -l -v

# 多虚拟机时启动指定的虚拟机
wsl -d <NAME>

# 关闭特定的虚拟机
wsl --terminate <NAME>
```

#### 导出导入

https://mirrors.tuna.tsinghua.edu.cn/ubuntu-cloud-images/wsl/jammy/20250318/ubuntu-jammy-wsl-amd64-ubuntu22.04lts.rootfs.tar.gz

```
# 导出ubuntu-22.04到D:\WSL\ubuntu-22.04\目录下
wsl --export ubuntu-22.04 D:\WSL\ubuntu-22.04\ubuntu-22.04.tar

# 手动注销虚拟机注册，释放C硬盘空间
wsl --unregister ubuntu

# 将D盘目录下的ubuntu-22.04导入到wsl
wsl --import ubuntu-22.04 D:\WSL\ubuntu-22.04 D:\WSL\ubuntu-22.04\ubuntu-jammy-wsl-amd64-ubuntu22.04lts.rootfs.tar.gz --version 2

D:\WSL\ubuntu-22.04：重新指定的运行目录，需要手动创建
```

### 换源配置环境

```
# 更换apt源
cat > /etc/apt/sources.list << EOF
deb http://mirrors.aliyun.com/ubuntu/ jammy main restricted universe multiverse
deb http://mirrors.aliyun.com/ubuntu/ jammy-updates main restricted universe multiverse
deb http://mirrors.aliyun.com/ubuntu/ jammy-backports main restricted universe multiverse
deb http://mirrors.aliyun.com/ubuntu/ jammy-security main restricted universe multiverse
EOF

apt update
# 添加 NodeSource 仓库（Node.js 22）
curl -fsSL https://deb.nodesource.com/setup_22.x | bash -
# 安装 Node.js
apt install nodejs
# 验证安装
node --version
npm --version
# 启用 pnpm
corepack enable
# 配置 npm 镜像（加速）
npm config set registry https://registry.npmmirror.com
# 验证配置
npm config get registry
```
### 代理配置
```bash
# 写入.bashrc
# Proxy (Clash on Windows host) — off by default
# Run 'proxy' to enable, 'noproxy' to disable

proxy() {
    export HTTP_PROXY=http://172.31.208.1:7987
    export HTTPS_PROXY=http://172.31.208.1:7987
    export ALL_PROXY=http://172.31.208.1:7988
    export NO_PROXY=localhost,127.0.0.1,.local
    echo "proxy on"
}

noproxy() {
    unset HTTP_PROXY HTTPS_PROXY ALL_PROXY NO_PROXY
    echo "proxy off"
}
```