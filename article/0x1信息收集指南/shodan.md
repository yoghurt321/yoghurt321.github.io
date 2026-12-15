---
created: 2024-11-22T11:58
updated: 2026-12-12T16:49
---
### 一、kali系统中安装shodan

```
#下载shodan
git clone https://github.com/achillean/shodan-python.git
#切换到shodan-python文件夹
cd shodan-python
#安装
python setup.py install
#初始化shodan
shodan init api_key
```

### 二、shodan帮助使用文档

```
shodan -h
========================================================================
用法：shodan [选项] 命令 [参数]...

选项：
-h, --help  显示此消息并退出。

命令：
alert       管理您账户的网络警报
convert     将给定的输入数据文件转换成不同的格式。
count      返回搜索结果的数量
data       批量访问Shodan数据
domain      查看域名的所有可用信息
download   下载搜索结果并将其保存为压缩文件...
honeyscore  检查IP是否为蜜罐。
host        查看IP地址的所有可用信息
info        显示关于您账户的一般信息
init        初始化Shodan命令行
myip        打印您的外部IP地址
org         管理您的组织对Shodan的访问
parse      从压缩的JSON文件中提取信息。
radar      实时地图显示Shodan发现的一些结果。
scan        使用Shodan扫描IP/网块。
search      搜索Shodan数据库
stats      提供关于搜索查询的汇总信息
stream      实时流式传输数据。
trends      搜索Shodan历史数据库
version     打印此工具的版本。
```

##### 国家代码

国家代码(ISO 3166-1)，用来标志国家的一组缩写或符号

```
中国：CN
美国：US
日本：JP
```

### 三、具体命令

#### search&&host

##### country搜索

查找特定国家的10个IP地址服务

```
#--limit显示信息数量
#country筛选国家
shodan search --limit 10 country:jp
```

筛选只查看IP字段

```
#--field过滤ip信息
shodan search --limit 10 --fields ip_str country:jp
```

筛选查看IP和端口

```
shodan search --limit 10 --fields ip_str,port country:jp
```

```
shodan search --limit 10 --fields ip_str port 80 country:jp
```

```
#--cilor深色表示
#city筛选城市
shodan search --color --limit 10 --fields ip_str port:3389 country:cn city:shenzhen
```

其它参数

```
#漏洞
has_vuln:True
#设备：摄像头
device:webcam
#设备：路由器
device:router
#web端的一些设备
tp-link
```

##### 根据特征查询漏洞

将漏洞`CVE-2019-0708`的特征码转编为十六进制格式进行搜索（类似于指纹的方式搜素）

```
shodan search --limit 10 --fields ip_str,port '"\x03\x00\x00\x0b\x06\xd0\x00\x00\x124\x00"'
```

![image-20241124160103371](image_shodan/image-20241124160103371.png)

单独对每一个IP进行检测

```
shodan host <ip>
```

![image-20241124160536456](image_shodan/image-20241124160536456.png)

用windows远程连接检测有无漏洞，使用弱口令Administrator/Administrator

##### 批量漏洞检测

也可以用metasploit进行批量检测

```
#将收集的ip导入文件0708.txt
vim 0708.txt
#在msf中使用windows/rdp/cve_2019_0708_bluekeep_rce模块
use windows/rdp/cve_2019_0708_bluekeep_rce
#将检测的ip文件导入
set rhosts file:'/path/to/0708.txt'
#启动检测
check
```

![image-20241124161828380](image_shodan/image-20241124161828380.png)

#### parse&&download

download选项的帮助文档

```
shodan download -h
========================================================================
使用说明：shodan download [选项] <文件名> <搜索查询>

下载搜索结果并将它们保存在一个压缩的JSON文件中。

选项：
--fields 文本    指定要下载的属性列表，而不是获取完整的横幅信息
--limit 整数    你想要下载的结果数量。-1表示下载尽可能多的数据。
-h, --help       显示此消息并退出。
```

下载10个`CVE-2019-0708`漏洞有关的IP、端口信息

```
#给下载的文件命名为0708
shodan download 0708 --limit 10 '"\x03\x00\x00\x0b\x06\xd0\x00\x00\x124\x00"'
```

![image-20241124163027360](image_shodan/image-20241124163027360.png)

parse选项的帮助文档

```
shodan parse -h
========================================================================
使用说明：shodan parse [选项] <文件名>

从压缩的JSON文件中提取信息。

选项：
--color / --no-color
--fields 文本         要输出的属性列表。
-f, --filters 文本    使用键值对过滤特定值的结果。
-O, --filename 文本   将过滤后的结果保存在指定的文件中（如果文件存在，则追加）。
--separator 文本      搜索结果属性之间的分隔符。
-h, --help           显示此消息并退出。
```

从下载的0708文件中提取ip地址

```
shodan parse --fields ip_str 0708
#导入0708.txt文件
shodan parse --fields ip_str 0708 > 0708.txt
```

如果有高级账号也可以直接用以下方式批量刷洞

```
shodan search vuln:cve-2019-0708
```

#### count&&honeyscore

查看`CVE-2019-0708`相关的结果个数

```
shodan count '"\x03\x00\x00\x0b\x06\xd0\x00\x00\x124\x00"'
```

##### 蜜罐检测

判断一个ip地址是不是蜜罐

```
shodan honeyscore <IP>
```

判断蜜罐的网址

https://honeyscore.shodan.io/

##### 历史数据查询

查看一个IP的历史数据

```
shodan host <IP> --history
```

##### vnc空密码

```
#根据特征（关键字、开放端口）查找可能存在漏洞的IP
shodan search --limit 30 --fields ip_str "authentication disabled" port:5900
#下载数据
shodan download --limit 100 "authentication disabled" port:5900
#提取IP地址
shodan parse --fields ip_str '/path/to/file' > vnc.txt
```

#### myip

查询自己的出口IP

```
shodan myip
```

##### http.title搜索

查看已经被黑的网站

```
#通过查看网页头部标题关键字寻找
shodan search --limit 10 --fields ip_str,port http.title:hacked by
#也可以查询其它类型的网址，如：棋牌、后台、mysql等关键字眼
```

##### 返回内容搜索

搜索弱口令设备

```
shodan search --limit 10 --fields ip_str,port "cisco -authorired port:23"
#搜索可能存在弱口令的思科设备
username:admin/cisco
password:cisco
```

##### 网段|组织|主机名|WAF|关键字|设备|产品

```
#搜索特定网段
#美国安全局官方网站(www.nsa.gov)
shodan search --limit 10 --fields ip_str,port net:208.88.84.0/24

#按组织搜索
shodan search --limit 10 --fields ip_str,port org:nsa has_vuln:True

#按主机名搜索
shodan search --limit 10 --fields ip_str,port hostname:google

#按waf类型搜索
shodan search --limit 10 --fields ip_str,port http.waf:safedog

#按html页面里的关键字搜索
shodan search --limit 10 --fields ip_str,port country:jp http.html:login

#检索html前端页面中包含某些关键字的IP
#Mongodb未授权登录数据库
shodan search --limit 10 --fields ip_str "Mongodb server information -authentication" port:27017

#jenkins
shodan search --limit 10 --fields ip_str "X-Jenkins" OR "Set-cookie:JSESSIONID" http.title:"Dashboard"

#搜索产品Apache
shodan search --limit 10 --fields ip_str,port http.product:Apache httpd
产品列表信息 https://www.shodan.io/search/facet?query=webcam&facet=product
```

#### info&&domain

```
#查询shadon账号的查询次数
shodan info
#查询域名信息
shodan domain
```

#### scan&&stats

```
shodan scan -h
========================================================================
使用方式：shodan scan [选项] 命令 [参数]...
使用Shodan扫描一个IP/网络块。
选项：
-h, --help  显示此消息并退出。
命令：
internet   使用Shodan扫描互联网上特定端口和协议...
list       显示最近启动的扫描
protocols  列出您可以使用Shodan扫描的协议。
status     检查按需扫描的状态。
submit     使用Shodan扫描一个IP/网络块。
```

##### 使用shodan实时扫描

```
shodan scan submit <IP>
#查看扫描信息
shodan scan list
```

```
shodan stats -h
========================================================================
使用方式：shodan stats [选项] <搜索查询>
提供关于搜索查询的汇总信息
选项：
--limit INTEGER      返回结果的数量。
--facets TEXT       获取统计信息的facets列表。
-O, --filename TEXT  将结果保存在提供的名称的CSV文件中。
-h, --help           显示此消息并退出
```

```
#统计中国使用了ssl的IP，并用版本做一个统计
shodan stats --facets ssl.version country:cn has_ssl:true http
```

##### 常见端口对应的服务

```
mysql	3306
http	80
https	443
ftp		21
ssh		22
smtp	25
pop3	110
IMAP	143
DNS		53
Postgresql	5432
RDP		3389
TFTP	69
NetBIOS	137-139
DHCP	67-68
```

##### has_screenshot:true cisco

截图搜索参数
