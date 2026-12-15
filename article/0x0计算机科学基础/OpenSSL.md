---
created: 2025-08-23T15:27
updated: 2026-12-05T23:26
---
openssl是一个开源的加密工具包，提供了各种加密、解密、签名、验证等功能

```bash
#查看openssl支持的命令
openssl -help
help:
#标准命令
Standard commands
asn1parse         ca                ciphers           cmp
cms               crl               crl2pkcs7         dgst
dhparam           dsa               dsaparam          ec
ecparam           enc               engine            errstr
fipsinstall       gendsa            genpkey           genrsa
help              info              kdf               list
mac               nseq              ocsp              passwd
pkcs12            pkcs7             pkcs8             pkey
pkeyparam         pkeyutl           prime             rand
rehash            req               rsa               rsautl
s_client          s_server          s_time            sess_id
smime             speed             spkac             srp
storeutl          ts                verify            version
x509
#消息摘要命令
Message Digest commands (see the `dgst' command for more details)
blake2b512        blake2s256        md4               md5
rmd160            sha1              sha224            sha256
sha3-224          sha3-256          sha3-384          sha3-512
sha384            sha512            sha512-224        sha512-256
shake128          shake256          sm3
#密码命令
Cipher commands (see the `enc' command for more details)
aes-128-cbc       aes-128-ecb       aes-192-cbc       aes-192-ecb
aes-256-cbc       aes-256-ecb       aria-128-cbc      aria-128-cfb
aria-128-cfb1     aria-128-cfb8     aria-128-ctr      aria-128-ecb
aria-128-ofb      aria-192-cbc      aria-192-cfb      aria-192-cfb1
aria-192-cfb8     aria-192-ctr      aria-192-ecb      aria-192-ofb
aria-256-cbc      aria-256-cfb      aria-256-cfb1     aria-256-cfb8
aria-256-ctr      aria-256-ecb      aria-256-ofb      base64
bf                bf-cbc            bf-cfb            bf-ecb
bf-ofb            camellia-128-cbc  camellia-128-ecb  camellia-192-cbc
camellia-192-ecb  camellia-256-cbc  camellia-256-ecb  cast
cast-cbc          cast5-cbc         cast5-cfb         cast5-ecb
cast5-ofb         des               des-cbc           des-cfb
des-ecb           des-ede           des-ede-cbc       des-ede-cfb
des-ede-ofb       des-ede3          des-ede3-cbc      des-ede3-cfb
des-ede3-ofb      des-ofb           des3              desx
rc2               rc2-40-cbc        rc2-64-cbc        rc2-cbc
rc2-cfb           rc2-ecb           rc2-ofb           rc4
rc4-40            seed              seed-cbc          seed-cfb
seed-ecb          seed-ofb          sm4-cbc           sm4-cfb
sm4-ctr           sm4-ecb           sm4-ofb
```

```bash
#查看openssl的passwd命令的帮助文档
openssl passwd -h
=========================================================================================
用法：passwd [选项] [密码]

一般选项：
-help               显示此摘要
输入选项：
-in infile          从文件中读取密码
-noverify           从终端读取密码时永不验证
-stdin              从标准输入读取密码
输出选项：
-quiet              不显示警告
-table              将输出格式化为表格
-reverse            交换表格列
加密选项：
-salt val           使用提供的盐值
-6                  SHA512基础密码算法
-5                  SHA256基础密码算法
-apr1               MD5基础密码算法，Apache变体
-1                  MD5基础密码算法
-aixmd5             AIX MD5基础密码算法
随机状态选项：
-rand val           将给定的文件加载到随机数生成器中
-writerand outfile  将随机数据写入指定文件
提供者选项：
-provider-path val  提供者加载路径（如果需要，在'provider'参数之前）
-provider val       要加载的提供者（可以多次指定）
-propquery val      获取算法时使用属性查询
参数：
password            要摘要的密码文本（可选）
```

MD5是一种常用的哈希算法，它将任意长度的输入数据转换为固定长度的输出（通常是128位的哈希值）

SHA-256是一种更安全的哈希算法，它生成的哈希值长度为256位；每次对相同的密码进行SHA-256加密时，由于加密过程中通常会引入随机因素（如盐值等），所以每次生成的密文都是不一样的，这增加了密码的安全性，即使获得了密文，也难通过逆向计算得到原始密码。

#### passwd-对字符串进行简单加密

```
openssl passwd -1 123
-1：使用MD5基础密码算法

openssl passwd -5 123
-5：使用SHA256基础密码算法
```

#### genrsa-生成私钥

```
openssl genrsa -aes256 -out xxx.key 2048
-aes256：对私钥进行 AES-256 位加密，默认使用cbc模式
-out xxx.key：指定输出文件的名称和路径
2048：指定RSA密钥长度为2048
```

#### req-生成自签证书

```
openssl req -x509 -nodes -days 365 -newkey rsa:2048 -keyout xxx.key -out xxx.pem

-req: 创建一个新的证书签名请求
-x509: 生成一个自签名证书，而不是证书签名请求（CSR）
-nodes: 不使用密码保护私钥。这使得私钥在脚本或自动化中更易于使用
-days 365: 设置证书的有效期为 365 天
-newkey rsa:2048: 生成一个新的 RSA 私钥，密钥长度为 2048 位
-keyout xxx.key: 指定生成的私钥文件的名称
-out xxx.pem: 指定生成的证书文件的名称
```

#### x509-查看证书内容

```
openssl x509 -in cert.pem -noout -text
```

