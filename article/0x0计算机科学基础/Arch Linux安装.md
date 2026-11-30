### 1.首先来禁用reflector服务

```
systemctl stop reflector
```

### 2.确保一下我们的确是处在UEFI的引导模式下

```
ls /sys/firmware/efi/efivars
```

### 3.链接网络

### 4.测试网络状态

```
curl www.baidu.com
```

### 5.更新系统时钟

```
timedatectl set-ntp true
```

查看同步后的时钟状态信息

```
timedatectl status
```

### 6.更改软件仓库下载源

```
#/etc/pacman.d/mirrorlist
#添加在最上面
Server = https://mirrors.ustc.edu.cn/archlinux/$repo/os/$arch
Server = https://mirrors.tuna.tsinghua.edu.cn/archlinux/$repo/os/$arch
Server = https://repo.huaweicloud.com/archlinux/$repo/os/$arch
Server = http://mirror.lzu.edu.cn/archlinux/$repo/os/$arch
```

### 7.分区和格盘

查看一下我们当前的磁盘状态

```
lsblk
```

记住我们要操作的盘叫做sda后，接下来我们使用cfdisk来进行磁盘操作，运行命令

```
cfdisk /dev/sda
```

选中gpt回车

![image-20250425171132045](Arch Linux安装_image/image-20250425171132045.png)

之后进入这样的界面

![image-20250425171207408](Arch Linux安装_image/image-20250425171207408.png)

- 第一个New为新建，也就是从某个空间中拿出多少空间作为新建磁盘区。
- 第二个Quit为退出，即退出这个软件
- 第四个Write为写入，即保存修改

我们在Free space（空闲空间）中选择New选项，回车即可弹出左下角的提示信息，这里是在询问我们需要分配多少空间出来，我们首先分一个Swap分区出来，这个分区有点类似于Windows的交换文件，这个分区的大小可以是你运行内存大小的60%左右，这里我是分了4G的运存给虚拟机，所以就是4G*0.6=2.4G，我们首先分2.4G出来，输入2.4G

![image-20250425172005078](Arch Linux安装_image/image-20250425172005078.png)

可以看到这里就分了2.4G出来，名为sda1；但是我们先不管分出来的2.4G，我们继续来分Free space。现在我们还剩77.5G，现在我们要分efi的引导区大小，理论来说efi的引导分区不会用太多空间，这里我有点强迫症，剩下的都分给它吧，我留下一个整的77G。

![image-20250425173319454](Arch Linux安装_image/image-20250425173319454.png)

随后剩下的全分出来

![image-20250425173517019](Arch Linux安装_image/image-20250425173517019.png)

sda1是Swap、sda2是efi引导区、sda3是Linux系统区

这里一定要记住每个分区是干嘛的，后面需要用到这几个名字。捋完之后，我们不要退出，可以看到我们分好磁盘空间之后，下方的选项卡就变了，我继续来说一下我们会用到的选项

- 第一个Delete是删除当前所选磁盘，删除之后，其空间会返回到Free space中，如果分错了可以选择这个删除重新分配
- 第三个Quit是退出，不用多说了
- 第四个Type是调整磁盘类型，一会我们会用到，这里先不展开细说
- 第六个Write为将修改写入磁盘，相当与“保存”功能

了解完成之后，我们继续操作，选择sda1，使用type功能，回车，上移将sda1设置为Linux swap

![image-20250425173912977](Arch Linux安装_image/image-20250425173912977.png)

将sda2设置为EFI system将sda3设置为Linux filesystem，设置完成之后，我们来选择write将操作写入磁盘

![image-20250425174127853](Arch Linux安装_image/image-20250425174127853.png)

可以看到这里有个提示，我们确认无误后输入yes，当下方提示“The partition table has been altered.”后，说明修改成功，我们就可以选择Quit来退出了

![image-20250425174210350](Arch Linux安装_image/image-20250425174210350.png)

确保操作成功，运行命令

```
fdisk -l
```

![image-20250425174311677](Arch Linux安装_image/image-20250425174311677.png)

如果这里显示的和设置的相一致，说明磁盘的分盘就已经完成了。我们可以进行格盘了

格式化efi分区，运行命令

```
mkfs.fat -F32 /dev/sda2
#sda2切换成你的efi分区盘，后面有关硬盘的操作不再强调，请按照你的实际来选择硬盘
```

随后格式化Swap分区

```
mkswap /dev/sda1
```

格式化Btrfs分区（格式化系统分区）

```
mkfs.btrfs -L arch /dev/sda3

-L arch：自定义一个名字，名字将作为分区的LABLE，这里我以arch这个名字作为分区的LABLE
```

![image-20250425185657293](Arch Linux安装_image/image-20250425185657293.png)

### 8.操作Btrfs分区

挂载Btrfs分区（系统分区）到/mnt下

```
mount -t btrfs -o compress=zstd /dev/sda3 /mnt
```

检查挂载情况

```
df -h
```

![image-20250425185849786](Arch Linux安装_image/image-20250425185849786.png)

挂载完成之后，继续来创建Btrfs子卷，依次运行命令

```
btrfs subvolume create /mnt/@
btrfs subvolume create /mnt/@home
```

检查子卷状态，运行命令

```
btrfs subvolume list -p /mnt
```

子卷创建成功后，我们就可以卸载/mnt，挂载子卷了，卸载/mnt命令

```
umount /mnt
```

![image-20250425190052374](Arch Linux安装_image/image-20250425190052374.png)

### 9.挂载

注意，我们的挂载是有顺序的，请按照下面的命令和提示依次运行命令挂载分区

```
mount -t btrfs -o subvol=/@,compress=zstd /dev/sda3 /mnt     #挂载根目录，请使用Linux文件系统盘(我的是sda3)
mkdir /mnt/home
mount -t btrfs -o subvol=/@home,compress=zstd /dev/sda3 /mnt/home      #挂载/home用户家目录，请使用Linux文件系统盘(我的是sda3)
mkdir -p /mnt/boot
mount /dev/sda2 /mnt/boot      #挂载/boot启动引导区，请使用efi盘(我的是sda2)
swapon /dev/sda1        #挂载/swap交换分区，请使用swap盘(我的是sda1)
```

![image-20250425190945751](Arch Linux安装_image/image-20250425190945751.png)

### 10.安装系统

安装基础包，安装时间很长很长，如果晚上安装，那直接睡吧，等明天起来再看

```
pacstrap /mnt base base-devel linux linux-firmware btrfs-progs
```

![image-20250426115040598](Arch Linux安装_image/image-20250426115040598.png)

安装一下其他必要的工具，运行命令安装vim、sudo、zsh和zsh-completions

```
pacstrap /mnt networkmanager vim sudo zsh zsh-completions
```

### 11.生成fstab文件

fstab文件时用来定义硬盘分区的重要文件，是必不可少的文件之一。由于我们之前已经挂载了重要的磁盘分区sda1、sda2和sda3，这里我们可以使用genfstab命令来根据挂载情况自动生成并且写入fstab文件，运行命令

```
genfstab -U /mnt > /mnt/etc/fastab
```

运行之后如果没有返回任何信息，说明执行成功，由于是自动生成，为了确保无误，我们来看一下fastab中的信息，运行命令

```
cat /mnt/etc/fastab
```

![image-20250426115658180](Arch Linux安装_image/image-20250426115658180.png)

### 12.切换工作区域

在说切换之前，我这里先声明好，一切操作都不需要重启

我们使用arch-chroot命令来切换到我们安装好的Arch系统环境中，运行命令

```
arch-chroot /mnt
```

当我们运行之后，shell会变成如上样式，此时的/mnt目录其实就相当于我们新安装系统的根目录/

进入完成之后，我们即可进行下一步的配置操作

### 13.设置系统的主机名和时区

首先我们来设置主机名，运行命令，在其中写你喜欢的主机名即可，注意不要特殊字符，写完保存即可，这里我给主机起名叫Arch了

```
vim /etc/hostname
```

接下来设置hosts文件，运行命令

```
vim /etc/hosts

127.0.0.1 localhost
::1 localhost
127.0.0.1 arch.localdomain arch
```

注意这里的Arch.localdomain Arch中的Arch为你的主机名，请根据实际情况更改(主机名区分大小写，注意添加的条目前面不要有#)

主机名处理完毕后我们来更改系统的时区，运行命令

```
ln -sf /usr/share/zoneinfo/Asia/Shanghai /etc/localtime
```

### 14.设置硬件时间

有点计算机知识的同志应该清楚，主板是有BIOS的，主板中本身就有时间，我们设置硬件时间就是为了让BIOS硬件时间和操作系统所同步（个人理解）；运行命令

```
hwclock --systohc
```

### 15.设置地区偏好

我们知道每个地区都有自己看时间的习惯，我们习惯使用年/月/日，但是有的地方不以这种方式；同样的，还有字符集ASCII和UTF-8等等问题，这里我们为了让操作系统适合我们自己来使用，需要设置一下地区偏好，运行命令

```
vim /etc/locale.gen
```

去掉en_US.UTF-8 UTF-8和zh_CN.UTF-8 UTF-8前面的#，随后保存，运行命令

```
locale-gen
```

![image-20250426120318652](Arch Linux安装_image/image-20250426120318652.png)

当出现如上提示，就说明命令运行成功了，随后继续运行

```bash
echo 'LANG=en_US.UTF-8' > /etc/locale.conf
```

### 16.设置root密码、安装微码和设置引导程序

```
passwd root
```

输入密码的时候会让你输入两次，一次为输入，一次为验证，且输入的时候不会显示信息，成功修改之后会显示如下提示信息

![image-20250426120531496](Arch Linux安装_image/image-20250426120531496.png)

root密码设置完毕之后，我们可以继续安装微码了，运行下面的命令可以安装对应芯片制造商的微码，根据实际情况选择即可

```
pacman -S intel-ucode   #Intel微码
pacman -S amd-ucode     #AMD微码
```

跑完之后我们就可以来安装引导程序了，运行如下命令来安装引导程序

```bash
pacman -S grub efibootmgr os-prober
```

跑完之后将GRUB安装到EFI分区，运行命令

```bash
grub-install --target=x86_64-efi --efi-directory=/boot --bootloader-id=ARCH
```

![image-20250426121139711](Arch Linux安装_image/image-20250426121139711.png)

如果出现No error reported，恭喜，GRUB此时已经成功安装到EFI磁盘分区了。最后我们做一下启动的优化小操作，使用vim编辑/etc/default/grub文件，运行命令

```bash
vim /etc/default/grub
```

修改`GRUB_CMDLINE_LINUX_DEFAULT`一行，将末尾的`quite`去掉，添加`nowatchdog`，并且修改`loglevel=5`。修改后的图如下

![image-20250426121309138](Arch Linux安装_image/image-20250426121309138.png)

随后保存，保存完毕之后运行命令

```bash
grub-mkconfig -o /boot/grub/grub.cfg
```

![image-20250426121711068](Arch Linux安装_image/image-20250426121711068.png)

至此，引导制作完成

### 17.最后的最后，完成安装

如果你到了这一步，恭喜你，安装已经进入尾声了

运行命令

```bash
exit
```

退出安装环境

![image-20250426121822984](Arch Linux安装_image/image-20250426121822984.png)

如上就已经成功退出了安装环境，随后卸载/mnt分区，运行命令

```bash
umount -R /mnt
```

最后的最后，我们来运行此次安装要执行的最后命令

```bash
reboot
```

重启**进行完毕关机操作之后**记得将CD文件断开连接，VMware的右下角右键CD图标可以直接断开连接

![image-20250426122005608](Arch Linux安装_image/image-20250426122005608.png)

### 18.结束安装与连接网络

重启之后我们就可以正常引导进入Arch系统了，如果重启完毕之后显示了如下的界面，那么恭喜你，成功的安装了ArchLinux，接下来输入账户名回车，密码回车即可进入操作系统啦~

![image-20250426122052875](Arch Linux安装_image/image-20250426122052875.png)

启动一下Arch的networkmanager服务，否则Arch是没有网络的

```
systemctl start NetworkManager \#启动NetworkManager
systemctl enable NetworkManager \#将NetworkManager设置为开机自启
```

或者直接运行这一条

```bash
systemctl enable --now NetworkManager \#立即启动NetworkManager并将其设置为开机自启
```

我们curl一下网站看看有没有网络

![image-20250426122320130](Arch Linux安装_image/image-20250426122320130.png)

随后我们来安装fastfetch吧，使用pacman安装，运行命令

```
pacman -S fastfetch
```

随后运行

```
fastfetch
```

![image-20250426122513582](Arch Linux安装_image/image-20250426122513582.png)

自此，你的ArchLinux就彻彻底底的安装完毕了，恭喜你走到了这一步！

## 后期维护

选择在国内的最快镜像源

```
reflector --verbose --country 'China' -l 200 -p https --sort rate --save /etc/pacman.d/mirrorlist
```

Arch Linux 中文社区仓库

```
#/etc/pacman.conf

[archlinuxcn]
Server = https://repo.archlinuxcn.org/$arch

#需要在本地信任 farseerfc 的 GPG key：
sudo pacman-key --lsign-key "farseerfc@archlinux.org"
```

```
pacman -Syu
```

```
pacman -S archlinuxcn-keyring
```

