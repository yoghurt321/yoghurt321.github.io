---
created: 2024-11-19T20:54
updated: 2026-12-12T11:39
---
## 逻辑连接符

| OS                                           | Windows | Linux |
| -------------------------------------------- | ------- | ----- |
| 管道操作符                                   | \|      | \|    |
| 逻辑与                                       | &&      | &&    |
| 逻辑或                                       | \|\|    | \|\|  |
| 不管前一条命令执行成功与否，都执行下一条命令 | &       | ;     |

## 一、用户系统

##### net-服务

```
net start/stop telnet  #开启/关闭telnet服务
net user #列出用户
net user admin #查看admin用户权限
net user administrator #查看管理员用户权限
net user admin 123 /add  #添加admin用户，密码为123  需在管理员权限下进行
net user admin$ 123 /add #添加隐藏的admin用户
net localgroup administrator admin /add  #提权，将用户admin添加到administrator组内
net user admin /delete #删除admin用户

net user administrator password	#更改administrator的密码为password
```

##### logoff-注销

如果远程登录3389桌面的话，可以用这个命令把对方的远程登陆注销掉

##### shutdown-关机

```
/s 在一分钟内关机
/a 计划取消
/r 重启
/g 在一分钟内重启
/r /t 0   #/t设置时间 设置为0立即执行
```

## 二、文件系统

##### echo

```
echo /?  #查看帮助文档
echo 1  #输出1
echo 1 > 1.txt #输出1，并重定向到1.txt文件 (会覆盖原文件)
echo 111 >> 1.txt #把内容追加到1.txt
echo %Path%  #输出环境变量
```

##### dir-展示当前目录文件

##### cd-切换目录

```
c:  或d:   直接切换到c或d盘
cd . #进入当前目录
cd .. #进入上一级目录 (cd ../也可以)
cd /文件夹  
```

##### tree-树状图输出当前目录文件

##### md(mkdir的缩写)

```
md  xxx  #创建文件夹
rd xxx  #删除文件夹
tab #补全功能 例如 rd k (tab)
```

##### copy

```
#把1.txt复制到上一级的2.txt中
copy 1.txt ../2.txt
#把1.txt和2.txt拼接写入到3.txt中
copy 1.txt+2.txt > 3.txt
```

##### move

```
#把上一级目录的1.txt移动到当前目录并命名为4.txt
move ..\1.txt 4.txt
```

##### ren(rename)

```
#把a.txt重命名为b.txt
rename a.txt b.txt
```

##### del-永久删除

```
del 1.txt 2.txt 3.txt #删除这三个文件
```

##### type

显示文本文件的内容

```
type 1.txt #查看1.txt中内容
```



##### find-查找

```
find "a" 1.txt #查看1.txt中带a的字段

type与find结合
type 1.txt | find "a"  #查看1.txt内容并输出带有a的字段
type 1.txt | find "a" /N 并排序行号
```

##### attrib-操作文件和目录

```
+s参数可将文件标记为系统文件
+h参数可将文件隐藏
```

##### findstr

类似于Linux中的grep命令

## 三、网络系统

##### ipconfig-查询网卡

```
#查看主机上的所有网卡
ipconfig /all
```

##### netstat-查询网络状态

```
netstat -ano
-a（All）：显示所有选项，默认不显示LISTEN相关。
-n（Numeric）：以数字形式显示地址和端口号，而不是尝试解析主机名和服务名称。
-o（Owning process）：显示每个连接所属的进程 ID（PID）。

#查看路由表信息
nestat -rn
```

##### telnet-协议工具

控制面板-程序-打开或关闭Windows功能-telnet客户端

##### arp

```
arp -a #查看内网中有哪些主机
```

##### mstsc

开启远程管理窗口

##### netsh

关闭防火墙

```
netsh firewall set opmode disable
```

## 四、进程线程管理系统

##### tasklist-显示进程列表

```
tasklist /? 查看帮助文档
tasklist /v 显示详细任务信息
```

##### taskkill-杀死进程

```
常使用/pid   /f 指定强制终止进程  /t终止指定的进程和由它启用的子进程。    
首先开启一个calc进程，然后tasklist查看进程的pid，使用taskkill /pid 3760 
```

##### start-启动命令

```
start cmd
start calc
start ping www.baidu.com（再看一个终端）
```



## 五、核心管理系统

### 注册表

##### regedit
打开注册表
##### reg(注册表)
```
regedit 打开注册表图形界面
reg /? #查看帮助文档
reg ADD \\ABC\HKLM\Software\MyCo
添加远程机器 ABC 上的一个注册表项 HKLM\Software\MyCo

reg ADD HKLM\Software\MyCo /v Data /t REG_BINARY /d fe340ead
添加一个值(键名: Data，键型: REG_BINARY，键值: fe340ead)

/f：强制/无需确认
```

右键菜单的清理，注册表路径

```
HKEY_CLASSE_ROOT\*	里面的Shell，Shellex
*：代表的是任何文件后缀的右键菜单都含有

HKEY_CLASSE_ROOT\Directory	里面的Shell，Shellex
Directory：代表的是与文件夹相关的右键操作菜单项目

HKEY_CLASSE_ROOT\Directory\Background	里面的Shell，Shellex
Background：该项里面的Shell和Shellex对应的则是在文件夹里面空白右键的选项

HKEY_CLASSE_ROOT\AllFilesystemObjects同上
```

桌面秒表显示

```
HKEY_CURRENT_USER\SOFTWARE\Microsoft\Windows\CurrentVersion\Explorer\Advanced
添加DOWRD(32位)命名为ShowSecondsInSystemClock，值为1
```

### 服务

#### services.msc

打开服务

### 本地组策略

#### gpedit.msc

打开本地组策略编辑器

### 系统信息

##### msinfo32

图形化界面显示系统信息

##### ver || winver

查看系统版本

##### cls-清屏

### WMIC 命令行工具

WMI 是 Windows 提供的一种管理技术，用于访问和管理 Windows 系统的硬件和软件资源。它允许管理员通过命令行或脚本获取系统信息、配置系统设置等。

```
#列出所有用户账户
wmic useraccount
wmic useraccount get * /value
#获取用户账户的详细信息
wmic useraccount where name='用户名' get /all

#列出当前运行的所有进程及其详细属性
wmic process get * /value
包括但不限于
进程名称（Name）
进程 ID（ProcessId）
父进程 ID（ParentProcessId）
启动时间（CreationDate）
所属用户（Owner）
使用的 CPU 时间（KernelModeTime、UserModeTime）
占用的内存（WorkingSetSize）
命令行参数（CommandLine）
#过滤特定信息，如标题和命令行
vmic process get caption,commandline /value
#配合where字段筛选指定程序
wmic process where processid=1234 get caption,commandline /value
```

### 计划任务

##### schtasks

```
#创建一个计划任务
schtasks /create /tn "plan" /tr "C:\Program File\Download" /sc minute /mo 1
#查看计划任务的详细信息
schtasks /querry /tn "plan" /v /fo:list
```

## 常用命令

#### 文件md5校验

```
certutil -hashfile C:\path\to\file MD5
```

