### 安装

```
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
```

```
使用 Docker 定义和运行多容器应用程序。

用法：
  docker-compose [-f <参数>...] [选项] [命令] [参数...]
  docker-compose -h|--help

选项：
  -f, --file 文件            指定替代的 compose 文件（默认：docker-compose.yml）
  -p, --project-name 名称    指定替代的项目名称（默认：目录名称）
  --verbose                   显示更多输出
  --no-ansi                   不打印 ANSI 控制字符
  -v, --version               打印版本并退出
  -H, --host 主机             连接到守护进程套接字

  --tls                       使用 TLS；由 --tlsverify 暗示
  --tlscacert CA 路径         只信任由这个 CA 签名的证书
  --tlscert 客户端证书路径     TLS 证书文件的路径
  --tlskey TLS 密钥路径         TLS 密钥文件的路径
  --tlsverify                 使用 TLS 并验证远程
  --skip-hostname-check       不要检查守护进程的主机名是否与客户端证书中指定的名称相符
                              （例如，如果您的 Docker 主机是一个 IP 地址）
  --project-directory 路径      指定替代的工作目录
                              （默认：Compose 文件的路径）

命令：
  build              构建或重建服务
  bundle             从 Compose 文件生成 Docker 包
  config             验证并查看 Compose 文件
  create             创建服务
  down               停止并移除容器、网络、镜像和卷
  events             从容器接收实时事件
  exec               在运行中的容器中执行命令
  help               获取命令的帮助
  images             列出镜像
  kill               杀死容器
  logs               查看容器的输出
  pause              暂停服务
  port               打印端口绑定的公共端口
  ps                 列出容器
  pull               拉取服务镜像
  push               推送服务镜像
  restart            重启服务
  rm                 移除已停止的容器
  run                运行一次性命令
  scale             为服务设置容器数量
  start             启动服务
  stop               停止服务
  top                显示正在运行的进程
  unpause           取消暂停服务
  up                 创建并启动容器
  version            显示 Docker-Compose 版本信息
```

### 常用命令

```
#启动容器
docker-compose up -d
```

```
#关闭容器
docker-compose stop
```

