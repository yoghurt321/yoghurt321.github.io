---
created: 2024-11-30T18:38
updated: 2026-12-05T23:26
---
## 简介
### Linux 系统内核与 Linux 发行套件的区别
Linux 系统内核指的是由 Linus Torvalds 负责维护，提供硬件抽象层、硬盘及文件系统控制及多任务功能的系统核心程序。
Linux 发行套件系统是我们常说的 Linux 操作系统，也即是由 Linux 内核与各种常用软件的集合产品。

> [!NOTE] 总结
> 真正的 Linux 指的是系统内核，而我们常说的 Linux 指的是"发行版完整的包含一些基础软件的操作系统"

### Linux系统种类
Linux 的众多发行版可以大致归为两个主要家族

| 家族名称             | 主要代表发行版                      | 根基             | 目标用途              |
| ---------------- | ---------------------------- | -------------- | ----------------- |
| Debian/Ubuntu 家族 | Debian、**Ubuntu**、Linux Mint | Debian Project | 桌面、Web 服务器、云计算    |
| RHEL 家族          | **RHEL**、**CentOS**、Fedora   | Red Hat        | 企业级服务器、大型机、关键任务系统 |
两者之间的差异主要体现在**软件包管理、启动系统、日志系统**和**文件路径**这四个方面
- halt：关闭系统，需要 root 身份
- reboot：重启系统，需要 root 身份
- poweroff：直接运行即可关机，不需要 root 身份
## Shell
Shell 这个单词的原意是"外壳"，跟 kernel（内核）相对应，比喻内核外面的一层，即用户跟内核交互的对话界面。
- Shell 是一个程序，提供一个与用户对话的环境。这个环境只有一个命令提示符，让用户从键盘输入命令，所以又称为命令行环境（ command line interface ，简写为 CLI ）。Shell 接收到用户输入的命令，将命令送入操作系统执行，并将结果返回给用户。
- Shell 是一个命令解释器，解释用户输入的命令。它支持变量、条件判断、循环操作等语法，所以用户可以用 Shell 命令写出各种小程序，又称为 Shell 脚本。这些脚本都通过 Shell 的解释执行，而不通过编译。
- Shell 是一个工具箱，提供了各种小工具，供用户方便地使用操作系统的功能。
### Shell种类
Shell 有很多种，只要能给用户提供命令行环境的程序，都可以看作是 Shell 。
历史上，主要的 Shell 有下面这些：
```
Bourne Shell（sh）
Bourne Again shell（bash）
C Shell（csh）
TENEX C Shell（tcsh）
Korn shell（ksh）
Z Shell（zsh）
Friendly Interactive Shell（fish）
```
其中 Bash 是目前最常用的 Shell 。MacOS 中的默认 Shell 就是 Bash 。
通过执行 `echo $SHELL` 命令可以查看到当前正在使用的 Shell 。还可以通过 `cat /etc/shells` 查看当前系统安装的所有 Shell 种类。
### 命令
#### 命令行提示符
进入命令行环境以后，用户会看到 Shell 的提示符。提示符往往是一串前缀，最后以一个美元符号 $ 结尾，用户可以在这个符号后面输入各种命令。
执行一个简单的命令 pwd：
```
[root@vps-937283550040969226 ~ ]# pwd
/root

root ：表示用户名；
vps-937283550040969226 ：表示主机名；
~ ：表示目前所在目录为家目录，其中 root 用户的家目录是 /root 普通用户的家目录在 /home 下；
# ：指示你所具有的权限（root 用户为 # ，普通用户为 $ ）。
执行 whoami 命令可以查看当前用户名；
执行 hostname 命令可以查看当前主机名；
```
## 快捷方式
- **Ctrl + R**：用于查找使用过的命令（history 命令用于列出之前使用过的所有命令，然后输入 **!** 命令加上编号( **!2** )就可以直接执行该历史命令）；
- **Ctrl + L**：清除屏幕并将当前行移到页面顶部；
- **Ctrl + C**：中止当前正在执行的命令；
- **Ctrl + U**：从光标位置剪切到行首；
- **Ctrl + K**：从光标位置剪切到行尾；
- **Ctrl + W**：剪切光标左侧的一个单词；
- **Ctrl + Y**：粘贴 Ctrl + U | K | Y 剪切的命令；
- **Ctrl + A**：光标跳到命令行的开头；
- **Ctrl + E**：光标跳到命令行的结尾；
- **Ctrl + D**：关闭 Shell 会话；
## 一、文件管理

```bash
#创建空文件
touch newfile
#删除文件
rm newfile
#新建目录
mkdir newdir
#删除空目录
rmdir newdir
#重命名文件
mv file1.txt file2.txt
#移动文件，移动文件newfile到目录newdir下
mv newfile newdir/
#拷贝文件，将复制文件file1.txt并将复制的文件命名为file2.txt
cp file1.txt file2.txt
#软连接，强制执行(已经存在一个同名文件或链接，这个参数会强制删除它，然后重新创建新的链接)
ln -sf orininal.txt /path/to/symlink.txt
#硬连接
ln ~/offsec123.txt /path/to/hardlink.txt
```
### cat, less, more
查看文件内容
### 软连接和硬连接

1. **软连接（符号链接）**：
   - **类似于快捷方式**：软连接类似于Windows中的快捷方式。它是一个特殊的文件，包含对另一个文件或目录的引用路径。
   - **跨文件系统**：软连接可以跨越不同的文件系统。
   - **删除源文件的影响**：如果源文件被删除，软连接会变成“死链接”，因为它指向的目标不再存在。
   - **空间占用**：软连接本身只存储目标文件的路径，因此占用的空间非常小。
   - **权限**：软连接的权限与目标文件的权限是独立的，即使目标文件的权限改变，软连接的权限也不会受到影响。
   - **硬链接数量**：软连接不计入目标文件的硬链接数量。
2. **硬连接**：
   - **直接引用**：硬连接实际上是文件数据的一个额外的目录项（dentry），它直接引用文件的数据块。
   - **不能跨文件系统**：硬连接不能跨越不同的文件系统。
   - **删除源文件的影响**：即使删除了创建硬连接的原始文件，硬连接仍然可以访问文件的数据，因为它们指向的是同一个数据块。
   - **空间占用**：每个硬连接都占用文件系统的inode，因此如果文件很大，硬连接会占用更多的空间。
   - **权限**：硬连接的权限与源文件的权限相同，因为它们实际上是同一个文件的不同引用。
   - **硬链接数量**：硬连接会计入文件的硬链接数量，这在删除文件时很重要，因为只有当硬链接数量为零时，文件才会被真正删除。

### fd - 文件描述符

Linux中一切皆可以看成是文件，⽂件⼜可分为：普通⽂件、⽬录⽂件、链接⽂件和设备⽂件。在操作这些所谓的⽂件的时候，我们每操作⼀次就找⼀次名字，这会耗费⼤ 量的时间和效率。所以Linux中规定每⼀个⽂件对应⼀个索引，这样要操作⽂件的时候，我们 直接找到索引就可以对其进⾏操作了。⽂件描述符（file descriptor）就是内核为了⾼效管理这些已经被打开的⽂件所创建的索引。

```
ls -al /proc/$$/fd

/proc：linux伪⽂件系统，进程相关的信息挂载在这⾥
$$：linux下当前进程的pid
```

三个特殊的文件描述符，只要创建了进程就会出现该fd

```
0：标准输入 stin
1：标准输出 stout
2：标准错误 sterr
```

### which

```bash
#查询ls脚本在系统中的具体位置
which ls
#打印环境变量PATH
echo $PATH
```

### locate (local.db)

`locate`命令用于快速查找文件，它通过一个预先构建的文件数据库来实现，搜索包含关键字的所有文件和目录。后接需要查找的文件名，也可以用正则表达式。

```bash
locate file.txt
locate fil*.txt
```

> [!NOTE] 注意
> locate 命令会去文件数据库中查找命令，而不是全磁盘查找，因此刚创建的文件并不会更新到数据库中，所以无法被查找到，可以执行 **updatedb** 命令去更新数据库。

### find
find 命令只会查找完全符合 “何物” 字符串的文件，而 locate 会查找所有包含关键字的文件
```
find <何处><何物><做什么>
```
###### 根据文件名查找
```bash
find -name "file.txt" # 当前目录以及子目录下通过名称查找文件 
find . -name "syslog" # 当前目录以及子目录下通过名称查找文件
find / -name "syslog" # 整个硬盘下查找syslog
find /var/log -name "syslog" # 在指定的目录/var/log下查找syslog文件
find /var/log -name "syslog*" # 查找syslog1、syslog2 ... 等文件，通配符表示所有
find /var/log -name "*syslog*" # 查找包含syslog的文件

find . -type f -iname '*.sh' -mmin -30 -ls
.：	表示在当前目录下进行查找
-type f:	表示查找类型为普通文件
-iname '*.sh'：	查找以”.sh“结尾的文件
-mmin -30：	表示查找在30分钟内被修改过的文件信息
-ls：	用于以长列表形式显示找到的文件信息


find / -user root -type f -perm -o=w -name '*.sh' 2>/dev/null
/：	根目录，在整个文件系统下进行查找
-user root：	表示查找所有者为root用户的文件
-type f：	表示查找类型为普通文件
-perm -o=w：	表示查找其他用户有写权限的文件
-name '*.sh'：	查找以“.sh”结尾的文件
2>/dev/null：	将错误输出重定向到/dev/null，即不显示错误信息
```
###### 根据文件大小查找
```bash
find /var -size +10M # /var 目录下查找文件大小超过 10M 的文件
find /var -size -50k # /var 目录下查找文件大小小于 50k 的文件 
find /var -size +1G # /var 目录下查找文件大小查过 1G 的文件
find /var -size 1M # /var 目录下查找文件大小等于 1M 的文件
```
###### 根据文件最近访问时间查找
```bash
find -name "*.txt" -atime -7 # 近 7天内访问过的.txt结尾的文件

find ~ -mtime 2 -ls | sort -k9 -k10 | more
~：	表示在当前用户的主目录下进行查找
-mtime 2：	表示查找在两天内被修改过的文件
-ls：	用于以长列表形式显示找到的文件信息
|：	管道符，将前一个命令的输出作为后一个命令的输入
sort -k9 -k10：	按照第九列和第十列的内容对文件信息进行排序
more：	用于分页显示结果，方便查看
```

###### 仅查找目录或文件
```bash
find . -name "file" -type f  # 只查找当前目录下的file文件
find . -name "file" -type d  # 只查找当前目录下的file目录

#删除SVN残留目录
find . -type d -name '.svn' -exec rm -rf {} \;
-name '*.svn'：	查找以“.svn”结尾的文件
-exec rm -rf {} ;：	表示对找到的每个结果执行“rm -rf”命令
```

###### 操作查找结果
```bash
find -name "*.txt" -printf"%p - %u\n"  # 找出所有后缀为txt的文件，并按照 %p - %u\n 格式打印，其中%p=文件名，%u=文件所有者 
find -name "*.jpg" -delete  # 删除当前目录以及子目录下所有.jpg为后缀的文件，不会有删除提示，因此要慎用
find -name "*.c" -execchmod600 {} \; # 对每个.c结尾的文件，都进行 -exec 参数指定的操作，{} 会被查找到的文件替代，\; 是必须的结尾
find -name "*.c" -ok chmod600 {} \; # 和上面的功能一直，会多一个确认提示
```
### scp-远程拷贝
```bash
scp root@1.1.1.1:/home/kali/.bashrc Copiedbashrc
scp：	Secure Copy的缩写，用于在不同主机之间安全地复制文件
root@1.1.1.1：	从IP地址为1.1.1.1的主机上以root用户身份进行操作
/home/kali/.bashrc：	源文件路径，即要从远程主机上复制的文件
Copiedbashrc：	目标文件名称或目标路径，即将远程文件复制到本地后的名称或存放位置
```

### 用户账号数据库
```bash
/etc/passwd
/etc/shadow
```
### 组账号
```bash
cat /etc/group
```
### 禁用账号
```bash
sudo passwd -l username
chage -E 1990-01-01 kali
passwd -S username
```
### tar - 压缩解压
```
tar -cvf sort.tar sort/ # 将sort文件夹归档为sort.tar 
tar -cvf archive.tar file1 file2 file3 # 将 file1 file2 file3 归档为archive.tar
-cvf：create（创建）+ verbose（细节）+ file（文件），创建归档文件并显示操作细节
-tf：显示归档里的内容，并不解开归档

tar -rvf archive.tar file.txt
-rvf：追加文件到归档

tar -xvf archive.tar
-xvf：解开归档
```
### zip, unzip
```
unzip archive.zip # 解压 .zip 文件 
unzip -l archive.zip # 不解开 .zip 文件，只看其中内容

zip -r sort.zipsort/ # 将sort文件夹压缩为 sort.zip，其中-r表示递归
```
### zcat, zless, zmore
查看压缩文件的内容
## 二、账户管理

### useradd

```
useradd <新账户名>

-m：创建家目录
-s /bin/bash：指定shell为bash
```

### userdel

```
userdel <指定用户名>
```

### usermod

```
usermod -aG sudo <指定用户名>

-a：添加 (Append)：必须与 -G 结合使用，表示将用户添加到指定的附加组，而不是替换他们当前所在的组
-G：组 (Groups)：指定用户要加入的附加组
```
### su
```
su - <指定用户名>
-：移动到用户的用户根目录下
```

## 三、文件系统权限

**linux系统中一切都是文件**
### ls

```bash
ls -al /etc/passwd
ls：	列出目录内容的命令
-a：	以长格式显示文件信息，包括文件的权限、所有者、所属组、文件大小、修改时间等详细信息
-l：	显示包括隐藏文件在内的所有文件
stat /etc/passwd
#词条解析
#-rwxrwxr-- 1 root brexit 1617 Jun 1 2019 /etc/passwd

-rwxrwxr--：
这是文件的权限部分，显示了文件所有者、所属组和其他用户的读（r）、写（w）和执行（x）权限。
第一个字符 - 表示这是一个普通文件（如果是 d 则表示目录）。
接下来的三个字符 rwx 表示文件所有者（在这个例子中是 root）拥有读、写和执行权限。
紧随其后的 rwx 表示所属组（在这个例子中是 brexit）也拥有读、写和执行权限。
最后三个字符 r-- 表示其他用户只有读权限，没有写和执行权限。
1：
这个数字表示硬链接的数量，即有多少个目录项指向这个文件。对于普通文件来说，这个数字通常是1，因为每个文件至少有一个硬链接，即它自己的文件名。
root：
这是文件所有者的用户名。在这个例子中，文件所有者是 root 用户。
brexit：
这是文件所属的用户组名。在这个例子中，文件属于 brexit 用户组。
1617：
这是文件的大小，单位是字节。在这个例子中，文件大小为1617字节。
Jun 1 2019：
这是文件的最后修改日期。在这个例子中，文件最后被修改是在2019年6月1日。
/etc/passwd：s
这是文件的路径和名称。在这个例子中，文件位于 /etc 目录下，文件名为 passwd。
```

### /etc/passwd

```bash
root:x:0:0:root:/root:/bin/bash
ppop:$6$r5djXd/pWGB3mtO1$JfrOk9YowRDClrf9xCda/mrbyCPq.TmmVeL7WoRr8.w8Mg6exPDGeOZnl6iy3pTMmr0NGMXUdZ9OkhRZeGZBa1:0:0:::/bin/bash

root：这是用户名，表示这是系统的超级用户账户，拥有最高的权限。
x：这是密码字段。在早期的系统中，这个字段存储着密码的加密形式，但在现代系统中，出于安全考虑，这个字段通常被设置为x，实际的密码存储在/etc/shadow文件中。
0：这是用户的用户ID（UID）。root用户的UID总是0，表示它是超级用户。
0：这是用户的组ID（GID）。对于root用户，这个值也是0，对应于系统的第一个用户组，通常也是名为root的组。
root：这是用户的全名或描述，在这里它就是root。
/root：这是用户的主目录路径。对于root用户，这个路径指向系统的根目录。
/bin/bash：这是用户的默认登录shell。当用户登录系统时，这个shell会被启动。
```
### /etc/shadow
```bash
backdoor:$6$b2WBsXa8xOUn9mWU$jfW6Y91pNtYxw6Zs7fU/nR9dX1qR2Q7nMp83oVpZ7jL6M1cA2sDfGhJkLzxCVBnM1q2w3e4r5t6y7u8i9o0p:19000:0:99999:7:::

backdoor：用户名
$6$b2WBsXa8xOUn9mWU$jfW6Y91pNtYxw6Zs7fU/nR9dX1qR2Q7nMp83oVpZ7jL6M1cA2sDfGhJkLzxCVBnM1q2w3e4r5t6y7u8i9o0p：$6$表示用SHA-512算法，b2WBsXa8xOUn9mWU表示随机生成的盐值，后面长字符串表示经过盐值和明文密码计算出的哈希值
19000：最后一次修改密码的时间
0：密码最小修改间隔
99999：密码有效期
7：密码过期前的警告天数
(空)：密码过期后的宽限天数
(空)：账户失效日期
(空)：保留字段
```
### chown

```bash
#将文件的所有者更改为用户root
chown root file
chown：	改变文件所有者的命令
root：	是新的所有者用户名，这里表示文件的所有者改为root用户
file：	是要更改所有者的文件名称
```

### chmod

~~~bash
sudo chmod u=rwx,g+rw,o-r file
sudo：	表示以管理员权限执行命令
chmod：	是改变文件所有者的命令
u=rwx：	表示文件所有者（u）具有读（r）、写（w）、执行（x）的权限
o-r：	表示其他用户（o）去除（-）读（r）权限
file：	表示要修改权限的文件的名称
`````````````````````````````````````````````````````````````````````````````````````````
sudo chmod u+x,g+w,o-r file
sudo：	表示以管理员权限执行命令
chmod：	是改变文件所有者的命令
u=rwx：	表示给文件所有者（u）增加（+）执行（x）权限
g+w：	表示给文件所属组（g）增加（+）写（w）权限
o-r：	表示其他用户（o）去除（-）读（r）权限
file：	表示要修改权限的文件的名称
~~~

###### 标准权限

```
权限的数字表示
读（4）、写（2）、执行（1）
sudo chmode 400 file
400：是权限的数字表示，4表示文件所有者的权限(读)|0表示文件所属组的权限（无）|0表示其他用户的权限（无）
```

###### 特殊权限

| **第四位数字** | **特殊权限位**          | **含义**                                                     | 符号模式 | 数字模式 |
| -------------- | ----------------------- | ------------------------------------------------------------ | -------- | -------- |
| **4**          | **Set-User-ID (SUID)**  | 应用于可执行文件。程序运行时，无论谁执行它，都会以**文件所有者**的权限来运行 | u+s      | 4xxx     |
| **2**          | **Set-Group-ID (SGID)** | 应用于可执行文件：程序运行时，以**文件所属组**的权限来运行。 应用于目录：在该目录下创建的新文件或目录，其所属组会自动继承该目录的所属组 | g+s      | 2xxx     |
| **1**          | **Sticky Bit**          | 应用于目录。在该目录下，文件只能由其所有者或 root 用户删除或重命名(常见于/tmp目录) | o+t      | 1xxx     |

> 注意一点，对于特殊权限位来说，可执行文件的4、2权限都是在用户**已获得**执行权限的前提下，文件已所有者/所属组的身份运行

## 四、日志

### 系统日志

```bash
ls -l /var/log
/var/log：	该目录是系统日志文件的所在目录
```

### 认证信息日志

```bash
sudo tail -3 /var/log/auth.log
tail -3：	表示显示最后3行内容
/var/log/auth.log：	存储系统认证信息的日志文件，包括用户登录、认证失败等信息
```

### 二进制日志

```bash
who /var/log/wtmp | tail -5
/var/log/wtmp：	二进制的日志文件，记录了系统的登录和注销信息
tail -5：	表示显示最后5行内容
```

### dmesg

用于显示内核环形缓冲区 （kernel ring buffer）中的信息，包括系统启动时的硬件检测信息、内核模块加载信息、设备驱动的初始化信息等。它可以帮助用户了解系统的硬件状态和内核的运行情况

### journalctl

用于查看和管理systemd日志的命令，systemd是Linux系统的初始化系统和服务管理器，它会记录系统和服务的启动、运行和错误信息等日志。journalctl可以根据不同的参数来筛选、查看特定时间段、特定服务或特定优先级的日志记录
```
journalctl -b -p warning
```
## 五、存储管理

### 内存使用量

```bash
free -m
free：	用于显示系统内促的使用情况
-m：	表示以兆字节（MB）为单位显示内存信息
```

### 磁盘使用量

```bash
df -hT
df：	用于显示磁盘空间使用情况
-h：	表示以人类可读的格式（如KB、MB、GB等）显示磁盘空间大小
-T：	显示文件系统类型
```

### 文件或目录大小

```bash
sudo du  ./* -hsc
du：	用于统计文件或目录的磁盘使用空间
./*：	表示当前目录下的所有文件和目录
-h：	以人类可读的格式显示大小
-s：	表示汇总显示每个参数的总大小
-c：	表示在最后显示总计
```

### 查看硬盘分区

```bash
sudo fdisk -l
fdisk：	一个磁盘分区工具
-l：	表示列出系统中的所有磁盘分区信息，包括磁盘的大小、分区类型、分区编号、起始和结束扇区等
```

### 挂载分区-mount

```bash
sudo mount /dev/sdb1 /mnt/usb
mount：	用于将一个文件系统挂载到指定的目录
/dev/sdb1：	是要挂载的磁盘分区设备路径
/mnt/usb：	挂载点，即要将分区挂载到的目录
#远程挂载smb共享文件目录到本地
mount -t cifs //<ip>:/<文件名> /tmp/<本地名> -o username=user,password=password
```

## 六、网络相关

### 基本网络工具

```bash
ifocnfig
用于配置和现实网络接口信息的命令行工具

ip addr
提供了比ifconfig更详细和灵活的网络接口信息显示，包括接口的状态、IP地址、子网掩码、广播地址等

sudo ifdown eth0
ifdown：	用于关闭指定的网络接口
eth0：	名字为eth0的网络接口

sudo ifup eth0
ifup：	用于启动指定的网络接口
```

### 网络配置

~~~bash
/etc/network/interfaces
用于配置网络接口的静态IP地址、子网掩码、网关等信息的系统文件
`````````````````````````````````````````````````````````````````````````````````````````
NetworkManager
一个动态网络控制和配置守护进程
它可以自动管理网络连接，包括有线网络、无限网络和VPN连接等
提供了图形界面和命令行工具来配置和管理网络
~~~

### 网络连接状态查看工具

~~~bash
netstat -natup
netstat：	用于显示网络连接、路由表、接口统计等信息的命令
-n：	以数字形式显示地址和端口号，避免进行域名解析
-a：	显示所有的连接和监听端口
-t：	显示TCP连接
-u：	显示UDP连接
-p：	显示与连接相关的进程ID和程序名称
`````````````````````````````````````````````````````````````````````````````````````````
ss -natup
ss：	用于显示网络套接字状态的工具，比netstat更快速和高效
~~~

### 二层地址查看工具

```bash
arp -en
arp：	地址解析协议（Address Resolution Protocal）工具
-e：	以详细格式显示ARP缓存表
-n：	以数字形式显示IP地址，避免进行域名解析
```

### 路由信息相关工具

~~~bash
route
显示和管理系统的路由表
可以查看系统当前的路由信息，包括目标网络、网关、子网掩码等，还可以用于添加、删除或修改路由条目
`````````````````````````````````````````````````````````````````````````````````````````
ip route
ip命令的一部分，用于管理系统的路由表
`````````````````````````````````````````````````````````````````````````````````````````
sudo ip route add 10.13.37.0/24 dev eth1
ip route add：	用于添加一条路由条目
10.13.37.0/24：	目标网络地址和子网掩码
dev eth1：	表示通过名为eth1的网络接口到达目标网络
~~~

### 路由跟踪工具
```bash
traceroute www.baidu.com
traceroute：	用于跟踪数据包从本地主机到目标主机所经过的路由路径的工具
```
## 七、进程相关
### w
帮助我们快速了解系统中目前有哪些用户登录着，以及他们在干什么
```bash
[root@lion ~]# w
 06:31:53 up 25 days,  9:53,  1 user,  load average: 0.00, 0.01, 0.05
USER     TTY      FROM             LOGIN@   IDLE   JCPU   PCPU WHAT
root     pts/0    118.31.243.53    05:56    1.00s  0.02s  0.00s w
 
- 06:31:53：表示当前时间
up 25 days, 9:53：表示系统已经正常运行了“25天9小时53分钟”
- 1 user：表示一个用户
load average: 0.00, 0.01, 0.05：表示系统的负载，3个值分别表示“1分钟的平均负载”，“5分钟的平均负载”，“15分钟的平均负载”

 USER：表示登录的用于
 TTY：登录的终端名称为pts/0
 FROM：连接到服务器的ip地址
 LOGIN@：登录时间
 IDLE：用户有多久没有活跃了
 JCPU：该终端所有相关的进程使用的 CPU 时间，每当进程结束就停止计时，开始新的进程则会重新计时
 PCPU：表示 CPU 执行当前程序所消耗的时间，当前进程就是在 WHAT 列里显示的程序
 WHAT：表示当下用户正运行的程序是什么，这里我运行的是 w
```
### ps
用于显示当前系统中的进程， ps 命令显示的进程列表不会随时间而更新，是静态的，是运行 ps 命令那个时刻的状态或者说是一个进程快照
```bash
[root@lion ~]# ps
  PID TTY          TIME CMD
 1793 pts/0    00:00:00 bash
 4756 pts/0    00:00:00 ps
 
 PID：进程号，每个进程都有唯一的进程号
 TTY：进程运行所在的终端
 TIME：进程运行时间
 CMD：产生这个进程的程序名，如果在进程列表中看到有好几行都是同样的程序名，那么就是同样的程序产生了不止一个进程

ps aux：显示所有进程的详细信息，包括CPU、内存占用等。
ps -ef：显示所有进程的信息，包括进程之间的父子关系。
-efH：以乔木状列举出所有进程
-aux --sort -pcpu：按CPU使用降序排列
-aux --sort -pmem：表示按内存使用降序排列
```

### top
动态显示系统中进程的资源占用情况。它提供实时的CPU、内存和进程信息，是监视系统性能的有力工具。在top界面中，可以通过按键来进行不同的排序和过滤。

```
top
```
### kill
结束一个进程
```bash
# 终止进程（PID为1234）
kill 1234

# 强制终止进程
kill -9 1234
```

```bash
# 启动新进程并设置优先级为10
nice -n 10 command

# 修改正在运行的进程的优先级为10（PID为1234）
renice 10 -p 1234
```

### 进程管理
#### 进程状态
主要是切换进程的状态。我们先了解下 Linux 下进程的五种状态：
1. 状态码 R ：表示正在运行的状态；
2. 状态码 S ：表示中断（休眠中，受阻，当某个条件形成后或接受到信号时，则脱离该状态）；
3. 状态码 D ：表示不可中断（进程不响应系统异步信号，即使用kill命令也不能使其中断）；
4. 状态码 Z ：表示僵死（进程已终止，但进程描述符依然存在，直到父进程调用 wait4() 系统函数后将进程释放）；
5. 状态码 T ：表示停止（进程收到 SIGSTOP 、 SIGSTP 、 SIGTIN 、 SIGTOU 等停止信号后停止运行）。

#### 前台进程 & 后台进程
默认情况下，用户创建的进程都是前台进程，前台进程从键盘读取数据，并把处理结果输出到显示器。例如运行 top 命令，这就是一个一直运行的前台进程。
后台进程的优点是不必等待程序运行结束，就可以输入其它命令。在需要执行的命令后面添加 & 符号，就表示启动一个后台进程。

#### linux区分用户态和内核态
⽤户态程序要进⾏所有动作、其实都是通过调⽤system call（系统调⽤syscall）向内核发起请求，最终在内核态执⾏完毕后才能得到返回，系统调⽤跟⽤户⾃定义函数⼀样也是⼀个函数，不同的是`系统调⽤运⾏在内核态`，⽽`⽤户⾃定义函数运⾏在⽤户态`

由于某些指令（如设置时钟、关闭/打开中断和I/O操作等）只能运⾏在内核态，所以操作系统必须提供⼀种能够进⼊内核态的⽅式，系统调⽤ 就是这样的⼀种机制

fork和execve

- fork：用于创建一个与父进程相似的子进程，两者拥有相同的地址空间，但具有独立的PID，子进程通过写时复制机制与父进程共享资源
- execve：在当前进程上下文替换并运行新的程序

linux进程的创建⼤致是这样⼀个流程：
当执⾏命令时
```
bash -c whoami
```
其实在内核态执⾏了以下动作
```
bash(pid:52350) --> sys_fork
 --> bash(pid:52796) --> sys_execve --> /bin/whoami(pid:52796)
```

> 【Linux】syscall系统调用原理及实现
> https://blog.csdn.net/yanbw/article/details/123076039
>
> Linux控制流③：fork和execve
> https://blog.csdn.net/qq_33369979/article/details/109172295

#### &
启动后台进程，它的缺点是后台进程与终端相关联，一旦关闭终端，进程就自动结束了。
```
cp name.csv name-copy.csv &
```
#### nohup
使进程不受挂断（关闭终端等动作）的影响
```bash
nohup cp name.csv name-copy.csv

nohup cp name.csv name-copy.csv &  # nohup 命令也可以和 & 结合使用
```
#### jobs
显示当前终端后台进程状态
#### bg
使一个"后台暂停运行"的进程，状态改为"后台运行"
#### fg
fg 使进程转为前台运行，用法和 bg 命令类似

### systemctl - 守护进程
一个运行起来的程序被称为进程。在 Linux 中有些进程是特殊的，它不与任何进程关联，不论用户的身份如何，都在后台运行，这些进程的父进程是 PID 为1的进程， PID 为1的进程只在系统关闭时才会被销毁。它们会在后台一直运行等待分配工作。我们将这类进程称之为守护进程 daemon 。
守护进程的名字通常会在最后有一个 d ，表示 daemon 守护的意思，例如 systemd、httpd。
systemd 是一个 Linux 系统基础组件的集合，提供了一个系统和服务管理器，运行为 PID 1 并负责启动其它程序。
通过命令也可以看到 PID 为1的进程就是 systemd 的系统进程。
```
systemctl start nginx # 启动服务
systemctl stop nginx # 停止服务
systemctl restart nginx # 重启服务
systemctl status nginx # 查看服务状态
systemctl reload nginx # 重载配置文件(不停止服务的情况)
systemctl enable nginx # 开机自动启动服务
systemctl disable nginx # 开机不自动启动服务
systemctl is-enabled nginx # 查看服务是否开机自动启动
systemctl list-unit-files --type=service # 查看各个级别下服务的启动和禁用情况
```
## 八、软件/应用仓库

### apt
换源
```
vim /etc/apt/source.list	#传统格式
vim /etc/apt/source.list.d/ubuntu.source	#DEB822 格式
```
```
# 传统格式
#中科大源
deb https://mirrors.ustc.edu.cn/ubuntu/ bionic main restricted universe multiverse
deb-src https://mirrors.ustc.edu.cn/ubuntu/ bionic main restricted universe multiverse
deb https://mirrors.ustc.edu.cn/ubuntu/ bionic-updates main restricted universe multiverse
deb-src https://mirrors.ustc.edu.cn/ubuntu/ bionic-updates main restricted universe multiverse
deb https://mirrors.ustc.edu.cn/ubuntu/ bionic-backports main restricted universe multiverse
deb-src https://mirrors.ustc.edu.cn/ubuntu/ bionic-backports main restricted universe multiverse
deb https://mirrors.ustc.edu.cn/ubuntu/ bionic-security main restricted universe multiverse
deb-src https://mirrors.ustc.edu.cn/ubuntu/ bionic-security main restricted universe multiverse
deb https://mirrors.ustc.edu.cn/ubuntu/ bionic-proposed main restricted universe multiverse
deb-src https://mirrors.ustc.edu.cn/ubuntu/ bionic-proposed main restricted universe multiverse
```
```
# DEB822格式
#中科大源
Types: deb
URIs: http://mirrors.ustc.edu.cn/ubuntu/
Suites: noble noble-updates noble-security
Components: main restricted universe multiverse
Signed-By: /usr/share/keyrings/ubuntu-archive-keyring.gpg
```
常用命令
```bash
# 更新软件包列表
apt update
# 升级所有软件包
apt upgrade
# 搜索软件包
apt search <关键词>
#安装已有本地程序
apt install ./xxx.deb
#从apt库安装
apt install nmap
# 清理缓存
apt clean
# 删除未使用依赖
apt autoremove
```
### pacman
常用命令
```bash
# 更新软件包列表
pacman -Sy
# 升级所有软件包
pacman -Su
# 搜索软件包
pacman -Ss <keyword>
#安装已有本地程序
apt install ./xxx.deb
#从pacman库安装
pacman -S <包名>
# 清理缓存
pacman -Scc
# 删除未使用依赖
pacman -Rns $(pacman -Qdtq)
```
### man - 阅读手册
Linux 命令种类繁杂，我们凭借记忆不可能全部记住，因此学会查用手册是非常重要的。
```
#输入 man + 数字 + 命令/函数，可以查到相关的命令和函数，若不加数字， man 默认从数字较小的手册中寻找相关命令和函数
man 3 rand  # 表示在手册的第三部分查找 rand 函数
man ls    # 查找 ls 用法手册

```
### SSH远程连接
#### 连接本地主机
```bash
ssh root@localhost
ssh：	是Secure Shell的客户端命令
root：	表示以root用户身份进行登录
@localhost：	表示连接到本地主机
```
#### 配置文件
```bash
/etc/ssh/sshd_config
SSH服务器的主要配置文件
```
#### 客户端配置
```bash
~/.ssh/know_hosts：	文件用于存储已知的远程主机的公钥信息，以确保连接的安全性
~/.ssh：	当前用户下的一个目录，用于存储SSH客户端的配置和相关文件，通常包含私钥文件（如id_rsa）、公钥文件（如id_rsa.pub）以及已知主机文件（kown_hosts）等
```
### rsync
主要用于远程同步文件。它可以同步两个目录，不管它们是否处于同一台电脑。它应该是最常用于"增量备份"的命令了。它就是智能版的 **scp** 命令
```
rsync -arv Images/ backups/ # 将Images 目录下的所有文件备份到 backups 目录下
rsync -arv Images/ root@192.x.x.x:backups/ # 同步到服务器的backups目录下
-a：保留文件的所有信息，包括权限，修改日期等
-r：递归调用，表示子目录的所有文件也都包括
-v：冗余模式，输出详细操作信息
```
默认地，**rsync** 在同步时并不会删除目标目录的文件，例如你在源目录中删除一个文件，但是用 **rsync** 同步时，它并不会删除同步目录中的相同文件。如果想删除也可以这么做：
```
rsync -arv --delete Images/ backups/
```
## 九、Vim编辑器
### 交互模式
也称为正常模式，这是 Vim 的默认模式，每次运行 Vim 程序的时候，就会进入这个模式。
```bash
vim name.txt  # 例如这样子执行命令，则会进入交互模式

交互模式特征：
- 在这个模式下，你不能输入文本；
- 它可以让我们在文本间移动，删除一行文本，复制黏贴文本，跳转到指定行，撤销操作，等等
```
### 插入模式
这个模式是我们熟悉的文本编辑器的模式，就是可以输入任何你想输入的内容。进入这个模式有几种方法，最常用的方法是按字母键 i （ **i、I、a、A、o、O** 都可以进入插入模式，只是所处的位置不同），退出这种模式，只需要按下 Esc 键
```
i：为"从目前光标所在处输入"
I：为"在目前所在行的第一个非空格符处开始输入"；
a：为"从目前光标所在的下一个字符处开始输入"
A：为"从光标所在行的最后一个字符处开始输入"；
o：为"在目前光标所在的下一行处输入新的一行"；
O：为在目前光标所在处的上一行输入新的一行。
```
### 命令模式
命令模式也称为底线命令模式，这个模式下可以运行一些命令例如"退出"，“保存”，等动作。
也可以用这个模式来激活一些 Vim 配置，例如语法高亮，显示行号，等。甚至还可以发送一些命令给终端命令行，例如 **ls** 、**cp** 。
为了进入命令模式，首先要进入**交互模式**，再按下冒号键
### 基本操作
#### 跳至行首和行末
```
#交互模式下
行首：将光标定位到一行的开始位置，只需要按下数字键 0 即可
行末：将光标定位到一行的末尾，只需要按下美元符号键 **$** 即可
```
#### 退出文件
```
#命令模式下
正常退出(无修改)：:q
保存并退出：:wq 或 :x 
不保存且退出：:q! 
```
#### 查找
交互模式下，按下 / 键，那么就进入查找模式，输入你要查找的字符串，然后按下回车。光标就会跳转到文件中下一个查找到的匹配处。如果字符串不存在，那么会显示 “pattern not found”
```
n：跳转到下一个匹配项
N：跳转到上一个匹配项
```
### .vimrc
在 Vim 被启动后，可以运行一些指令来激活一些选项参数，但是这些选项参数的配置在退出 Vim 时会被忘记，例如前面讲解的激活行号。如果希望所在的配置是永久性的，那么需要在家目录（ cd ~ ）创建一个 Vim 的配置文件 .vimrc 。

Vim 配置非常丰富，我们可以通过个性化配置把 Vim 打造成属于自己的 IDE 等等。在 github 上也可以搜索到一些强大的 Vim 配置文件
## 十、调试

### strace

strace是一个可用于诊断、调试和教学的Linux用户空间跟踪器

```
strace -tt -f -e trace=process python3 test.py
```

## 十一、终端美化
### 安装 Zsh 与 Oh My Zsh
```bash
# 1. 安装 Zsh
sudo apt update && sudo apt install zsh -y

# 2. 将 Zsh 设为默认 Shell（需要输入密码，重启终端后生效）
chsh -s $(which zsh)

# 3. 安装 Oh My Zsh
sh -c "$(curl -fsSL https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh)"
```
#### 安装 Powerlevel10k 主题
克隆主题仓库到 Oh My Zsh 的指定目录，并在配置文件中启用它
```bash
# 1. 克隆 Powerlevel10k 仓库
git clone --depth=1 https://github.com/romkatv/powerlevel10k.git ${ZSH_CUSTOM:-$HOME/.oh-my-zsh/custom}/themes/powerlevel10k

# 2. 编辑 .zshrc 文件
vim ~/.zshrc
```
在 `.zshrc` 文件中，找到 `ZSH_THEME` 这一行，将其修改为：
```bash
ZSH_THEME="powerlevel10k/powerlevel10k"
```
保存并退出后，执行以下命令让配置生效：
```bash
source ~/.zshrc
```
首次生效时，主题的配置向导会自动启动，引导你一步步设置自己喜欢的提示符样式