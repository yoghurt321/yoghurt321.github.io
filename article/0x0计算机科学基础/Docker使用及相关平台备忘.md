Docker的常见用法及项目的安装备忘录

```
用法：docker [选项] 命令

一个为容器提供自给自足运行环境的运行时

常见命令：
run 从镜像创建并运行一个新的容器
exec 在正在运行的容器中执行命令
ps 列出容器
build 从 Dockerfile 构建镜像
pull 从注册表下载一个镜像
push 将一个镜像上传到注册表
images 列出镜像
login 登录到一个注册表
logout 从一个注册表注销
search 在 Docker Hub 中搜索镜像
version 显示 Docker 版本信息
info 显示系统范围的信息

管理命令：
builder 管理构建
buildx* Docker Buildx（Docker 公司，v0.10.5）
compose* Docker Compose（Docker 公司，v2.18.1）
container 管理容器
context 管理上下文
image 管理镜像
manifest 管理 Docker 镜像清单和清单列表
network 管理网络
plugin 管理插件
system 管理 Docker
trust 管理 Docker 镜像的信任
volume 管理卷

Swarm 命令：
swarm 管理 Swarm

命令：
attach 将本地标准输入、输出和错误流附加到正在运行的容器
commit 从容器的更改创建一个新的镜像
cp 在容器和本地文件系统之间复制文件/文件夹
create 创建一个新的容器
diff 检查容器文件系统中文件或目录的更改
events 从服务器获取实时事件
export 将容器的文件系统导出为一个 tar 存档
history 显示一个镜像的历史
import 从一个 tar 存档导入内容以创建一个文件系统镜像
inspect 返回 Docker 对象的低级信息
kill 终止一个或多个正在运行的容器
load 从一个 tar 存档或 STDIN 中加载一个镜像
logs 获取一个容器的日志
pause 暂停一个或多个容器内的所有进程
port 列出容器的端口映射或特定映射
rename 重命名一个容器
restart 重启一个或多个容器
rm 删除一个或多个容器
rmi 删除一个或多个镜像
save 将一个或多个镜像保存到一个 tar 存档（默认情况下通过 STDOUT 流式传输）
start 启动一个或多个已停止的容器
stats 显示一个或多个容器的资源使用统计的实时流
stop 停止一个或多个正在运行的容器
tag 创建一个指向源镜像的目标镜像的标签
top 显示一个容器的运行进程
unpause 恢复一个或多个容器内的所有进程
update 更新一个或多个容器的配置
wait 阻塞，直到一个或多个容器停止，然后打印它们的退出码

全局选项：
--config string 客户端配置文件的位置（默认为“/root/.docker”）
-c, --context string 要用于连接到守护程序的上下文的名称（覆盖 DOCKER_HOST 环境变量和使用“docker context use”设置的默认上下文）
-D, --debug 启用调试模式
-H, --host list 要连接的守护进程套接字
-l, --log-level string 设置日志级别（“debug”、“info”、“warn”、“error”、“fatal”）（默认为“info”）
--tls 使用 TLS；由 --tlsverify 隐含
--tlscacert string 仅信任由此 CA 签名的证书（默认为“/root/.docker/ca.pem”）
--tlscert string TLS 证书文件的路径（默认为“/root/.docker/cert.pem”）
--tlskey string TLS 密钥文件的路径（默认为“/root/.docker/key.pem”）
--tlsverify 使用 TLS 并验证远程
-v, --version 打印版本信息并退出
```

### 安装

```
apt install docker.io
```

### 常用命令

#### 操作镜像

```
#通过关键字查找镜像
docker search hello-world
#拉取镜像
docker pull mcc0624/flask_ssti:last
#查看本地镜像
docker images
#在当前目录下创建一个名为image_name:tag的镜像，需要配置Dockerfile
docker build -t image_name:tag .
#删除镜像
docker rmi <IMAGE ID>
#将镜像保存到本地文件
docker save mirage_ubuntu:v1 > mirage.tar
#从本地文件释放镜像
docker load -i mirage.tar
#查看镜像的详细配置内容
docker inspect ubuntu
```

#### 操作容器

```
#查看所有容器
docker ps -a
#关闭容器
docer stop <CONTAINER ID>
#开启容器
docker start <CONTAINER ID>
#进入正在运行的容器
docker exec -it <CONTAINER ID or NAME> sh
#删除容器
docker rm <CONTAINER ID>
```

```
#运行容器
docker run -p 18022:22 -p 18080:80 -i -t mcc0624/flask_ssti:last bash -c '/etc/rc.local; /bin/bash'

-p 18022:22/-p 18080:80：将18022和18080分别映射到内部端口22和80
-i：交互式模式
-d：后台启动
-t：分配一个伪终端（TTY），通常与 -i 一起使用，以便在容器内运行交互式shell
-d：表示以守护进程模式运行容器，容器会在后台运行
--name ubuntu：为容器设置一个名称ubuntu
```

##### 打包一个已经运行并修改过的容器

```
1、#将一个正在运行的或已停止的容器的当前状态（包括所有文件、配置和数据）打包成一个新的镜像
docker commit my_db my_db_image:v1.0
my_db：容器名称
my_db_image：新镜像起的名字
v1.0：新镜像的标签
2、#将镜像保存到本地文件
docker save mirage_ubuntu:v1 > mirage.tar
```

##### 查看容器的运行日志

```
docker logs <CONTAINER ID>

#实时跟踪并显示时间戳
docker logs -ft <CONTAINER ID>
```

#### 外部配置

```
#复制宿主机文件到容器内
docker cp cdk_linux_amd64 escape:/exp
```

```
#创建一个名为 postgres-volume 的 Docker 卷
docker volume create postgres-volume

#功能
例如，如果你正在运行一个 PostgreSQL 数据库容器，你可以将 postgres-volume 卷挂载到容器的 /var/lib/postgresql/data 目录（这是 PostgreSQL 数据库的默认数据目录）。这样，即使容器被删除或重新启动，存储在该卷中的数据仍然会被保留，因为数据实际上是存储在宿主机的文件系统中的。
docker run --name my-postgres -v postgres-volume:/var/lib/postgresql/data -e POSTGRES_PASSWORD=mysecretpassword -d postgres

-v postgres-volume:/var/lib/postgresql/data：将 postgres-volume 卷挂载到容器的 /var/lib/postgresql/data 目录
-e POSTGRES_PASSWORD=mysecretpassword：设置 PostgreSQL 数据库的密码环境变量
```

```
#查看所有数据卷
docker volume ls
#删除指定数据卷
docker volume rm <数据卷名称>
#删除所有当前没有被任何容器使用的本地数据卷
docker volume prune
```

### 源配置

```
#/etc/docker/daemon.json

{
    "registry-mirrors" : [
    	"https://docker.sunzishaokao.com",
        "https://docker.xuanyuan.me/",
        "https://docker.1ms.run",
        "https://docker.1panel.live",
        "https://hub.rat.dev",
        "https://docker.wanpeng.top",
        "https://doublezonline.cloud",
        "https://docker.mrxn.net",
        "https://docker.anyhub.us.kg",
        "https://dislabaiot.xyz",
        "https://docker.fxxk.dedyn.io",
        "https://docker-mirror.aigc2d.com",
        "https://hub-mirror.c.163.com",
        "https://xxx.mirror.aliyuncs.com"
  ]
}
```

### 重载

```
systemctl restart docker
systemctl daemon-reload
```

### 环境部署备忘

#### HFish

```
#运行HFish（全部复制，粘贴，执行即可）
docker run -itd --name hfish -v /usr/share/hfish:/usr/share/hfish --network host --privileged=true threatbook/hfish-server:latest
```

```
#后续更新
docker run -d    \
 --name watchtower \
 --restart unless-stopped \
  -v /var/run/docker.sock:/var/run/docker.sock  \
  --label=com.centurylinklabs.watchtower.enable=false \
--privileged=true \
  containrrr/watchtower  \
  --cleanup  \
  hfish \
  --interval 3600
```

```
登陆地址：https://[server]:4433/web/
初始用户名：admin
初始密码：HFish2021
```

#### CTFwiki

```
docker run -d --name=ctf-wiki -p 4100:80 ctfwiki/ctf-wiki
```

本地没有镜像的话 docker 会自动到 registry仓库中去找

#### phpmyadmin

```
docker run --name pma -dit -e PMA_HOST=192.168.20.46 -e PMA_PORT=49153 -e PMA_USER和PMA_PASSWORD=123456 -P phpmyadmin
```

#### nginx反代知识星球

```
docker run  --name zsxq -d -e YOUR_ACCESS_TOKEN="xxxxx" -e YOUR_IP_OR_DOMAIN="xx.xx.xx.xx:9090" -p 9090:80 zgao/zsxq
```

#### leishianquan/awvs-nessus

注意：该镜像大小有10-20G左右，拉取前要预留好空间

```
docker pull leishianquan/awvs-nessus:v1
docker run -it -d -p 3443:3443 -p 8834:8834 leishianquan/awvs-nessus:v1
#启动nessus
/etc/init.d/nessusd start
#访问
https://your-ip:8834/
#账户密码
leishi:leishianquan

#注册awvs
cp /home/license_info.json /home/acunetix/.acunetix/data/license/
#访问
https://your-ip:3443/
#账户密码
leishi@leshi.com:Leishi123
```

#### MySQL

版本：5.7

```
sudo docker run --name mysql-server -e MYSQL_ROOT_PASSWORD=123456 -p 3306:3306  mysql:5.7
```

```
#导入 sql 文件
sudo docker cp /tmp/apikiller.sql bteye-mysql:/tmp/apikiller.sql
sudo docker exec -it mysql-server mysql -uroot -p123456
source /tmp/apikiller.sql
```

#### postgresql

```
docker pull postgres:latest
docker volume create postgres-volume
docker run -d --name=postgres -p 5432:5432 -v postgres_docker_db:/var/lib/postgresql/data -e POSTGRES_PASSWORD=123456 postgres
```

