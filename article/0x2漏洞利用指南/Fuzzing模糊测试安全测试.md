---
created: 2025-08-13T23:17
updated: 2026-12-05T23:26
---
# 利用方式

模糊测试

本质上就是对系统中可能包含的接口、路径、参数、功能点等进行“遍历”，使用对应的字典测试对应的漏洞点，所以重点是字典，而是否有漏洞则取决于测试思路，找到一处测试点结合对应的字典才是模糊测试的精髓。

## 一、api接口路径

根据程序员写代码的习惯，尝试用“user”、“info”、“getname”、“id”、“username”之类的获取用户信息的关键词拼接生成api接口路径的字典对网站进行`信息泄露`的模糊测试，如：

```
/user/getid
/user/getActiveUsers
/user/getInactiveUsers
/user/getinfo
/user/getNormalUsers
/user/listActive
/user/getActive
/user/listInactive
/user/getInactive
```

