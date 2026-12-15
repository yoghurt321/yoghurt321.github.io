---
created: 2024-12-19T20:59
updated: 2026-12-05T23:26
---
## 一、powershell简介

### 1.1面向对象

编程有两种，一种是面向过程，一种是面向对象

#### 1.1.1面向过程的编程

面向过程编程以过程为中心，将任务分解为步骤按顺序执行

C语言是一种典型的面向过程的编程语言，它本身不直接支持面向对象编程的概念。在C语言中没有类cIss和对象object的语法结构。不过，可以通过一些编程技巧来模拟面向对象的特性；如，通过结构体struct来封装数据，并且使用函数指针来模拟方法。但是这种模拟方式相对比较复杂，而且没有像真正面向对象语言那样直接的继承、多态等特性。

#### 1.1.2面向对象的编程

面向对象编程以对象为中心，对象包含数据和操作数据

c++、java都是支持面向对象，一般的脚本语言是不支持面向对象编程，powershell是面向对象的

- 功能性：绑定了.net平台，基于 .NET Framework 构建，因此可以访问 .NET Framework 中的大部分类和方法

```
$Bytes = [System.Text.Encoding]::Unicode.GetBytes('start C:\Windows\System32\calc.exe')

$EncodedCommand = [System.Convert]::ToBase64String($Bytes)

echo $EncodedCommand

powershell -enc cwB0AGEAcgB0ACAAQwA6AFwAVwBpAG4AZABvAHcAcwBcAFMAeQBzAHQAZQBtADMAMgBcAGMAYQBsAGMALgBlAHgAZQA=
```

`[System.Text.Encoding]` 是一个 .NET 类
`::` 表示调用该类的静态成员
`Unicode.GetBytes` 是 `System.Text.Encoding` 类中的一个静态方法，用于将字符串转换为字节数组
`-enc` 是 `-EncodedCommand` 的缩写，表示后面跟的是经过 Base64 编码的命令

- 兼容性：能够与vbs(基于 Visual Basic 编程语言的简化版本)、cmd之间相互调用
- 拓展性：可以管理一个话动目录(虚拟机的一个虚拟化的产品)，比如虚拟化平台office365都可以借助powershell来管理一些服务、产品、虚拟化的产品

### 1.2单位换算、数学运算、逻辑运算、进制转换

```
#换算1gb为以字节(byte)为单位
1gb
#直接进行数学运算
(8*9+2)/2
#逻辑运算，比较1gb和1mb那个大，返回true
1gb -gt 1mb
#进制转换，16进制转换为10进制
0x7e
```

### 1.3命名规则

动词+名词

```
#获取计算机上服务的相关信息，包括服务名称、显示名称、状态和启动类型等
get-service
```

### 1.4快捷键

```
#自动补齐命令或文件名
Tab
#翻页
PgUp/PgDn
#执行当前命令
Enter
```

```
#清楚命令的历史记录
ALT+F7
#自动补充历史命令至指定字符处
F2
#对话框显示命令行历史记录
F7
#检索包含指定字符的命令行历史记录
F8
#根据命令行的历史记录编号选择命令，历史记录编号可以通过F7查看
F9
```

```
#清空当前命令行
Esc
#从右开始删除输入的命令字符
Del
#从右删除命令行字符
Backspace
#删除命令行至光标右边指定字符处
F4
```

```
#将光标移至当前命令的末尾
End
#光标移至命令最左端
Home
```

### 1.5管道和重定向

powershell是跨平台的，可以在powershell中结合使用linux和windows中的命令

```
ls | format-table Mode,name > a.txt
ls：列出当前目录下的文件和文件夹。
|：管道操作符，用于将一个命令的输出作为另一个命令的输入。
format-table Mode,name：将输入格式化为表格，只显示“Mode”和“name”这两列。
>：重定向操作符，用于将命令的输出重定向到文件中。
a.txt：输出文件的名称。
```

### 1.6PowerShell远程处理

- 允许在单个或多个计算机上运行PowerShell命令的协议(于 PowerShell v2 引入)
- 基于简单对象访问协议(SOAP)
- 防火墙友好(默认放行)
  - 5985 用于 HTTP
  - HTTPS 为 5986
- 提供临时或持久 PSSessions 连接

#### 1.6.1PowerShell远程处理协议

默认流量加密(AES-256对称密钥)

默认 Kerberos 身份验证(提供相互验证；必须指定远程计算机名，非 IP 地址)

#### 1.6.2持久会话

```
#将指定远程主机作为变量
$sess = New-PSSession -ComputerName client

#连接远程计算机，Session是一个持久化的链接，即使exit了也会存在，可以不用在远程窗口中进行一些远程操作
Enter-PSSession -Session $sess
或者直接
Enter-PSSession -ComputerName client -Credential administrator

-ComputerName client：指定要连接的远程计算机的名称或 IP 地址
-Credential administrator：指定凭据
#展示会话的相关信息
$sess
```

```
#一对多的远程管理
Ssessions=@()
Ssessions+=New-PSSession -ComputerName client1
Ssessions +New-PSSession -ComputerName Server01

#在两台机器上都执行打印进程信息的命令
Invoke-Command -Session $sessions -Scriptblock {Get-Process}

Invoke-Command -Session $sessions -Scriptblock {Get-Process | Where-Object{$_.Name -like "*calc*"}}
Invoke-Command -Session $sessions -Scriptblock {Get-Process -Name calc}
Invoke-Command -Session $sessions -Scriptblock {Get-Process -Name calc | Stop-Process}
```

#### 1.6.3远程执行脚本 - FilePath

```
#print.psl
Write-Host "Hello World"

#在远程主机上运行脚本
Invoke-Command -FilePath .\print.psl -ComputerName client1

#在多个远程主机上运行脚本
Invoke-Command -FilePath .\print.psl -ComputerName (Get-Content .\computer.txt)
```

`computer.txt`的内容为：

```
client1
offensive-sql1
```

括号中语句的执行结果为：

```
Get-Content .\computer.txt

client1
offensive-sql1
```

#### 1.6.4远程执行方法 - ScriptBlock

无需文件落地，绕过Defender

```
function print {
	Write-Host "Hello world"
}

Invoke-Command -ScriptBlock ${function:print} -ComputerName (Get-Content .\computer.txt)
```

#### 1.6.5远程加载本地脚本 - FilePath + Session

将本地脚本加载到对方内存中

```
$sess = New-PSSession -ComputerName client1
Enter-PSSession $sess
exit
Invoke-Command -FilePath .\function.psl -Session $sess
Enter-PSSession $sess
print
```

## 二、基础命令

### 帮助用法

```
#显示简要的参数列表和说明
Invoke-WebRequest -?

# 查看完整帮助（包含参数说明和示例）
Get-Help Invoke-WebRequest -Full

# 仅查看参数列表
Get-Help Invoke-WebRequest -Parameter *
#若提示“找不到帮助”，需先更新本地帮助文档
Update-Help -Force

#Get-Command 可以直接显示命令的语法结构，包含所有参数及其简写
Get-Command Invoke-WebRequest -Syntax

#包含每个参数的名称、类型、是否必需等元数据
(Get-Command Invoke-WebRequest).Parameters
```

### 2.1 执行策略

#### 2.1.1 查看powershell的版本信息

```
$psversiontable
```

#### 2.1.2 查看当前的执行策略

```
Get-ExecutionPolicy
```

- "Restricted'"：默认策略。此策略阻止所有脚本的运行，包括本地和远程脚本。
- "AllSigned"：要运行脚本，必须先为其签名。否则将无法运行任何脚本。
- "RemoteSigned"：要在远程计算机上运行来自Internet的脚本，必须先为其签名。但是，可以在本地运行未签名的脚本。
- "Unrestricted"：可以在任何计算机上运行任何脚本，包括来自互联网的脚本。但是，建议仅在受信任的环境中使用此策略。
- "Bypass'"：忽略执行策略。这个策略实际上没有执行策略，所有脚本都可以运行，不建议在生产环境中使用此策略。

#### 2.1.3 查看所有范围的执行策略

```
Get-ExecutionPolicy -List

        Scope ExecutionPolicy
        ----- ---------------
MachinePolicy       Undefined		通过组策略为计算机的所有用户设置
   UserPolicy       Undefined		通过组策略为当前用户设置
      Process       Undefined		仅影响当前 PowerShell 会话，存储在环境变量
  CurrentUser    RemoteSigned		仅影响当前用户，存储在用户配置文件
 LocalMachine    RemoteSigned		影响当前计算机上的所有用户
```

#### 2.1.4 更改执行策略

```
Set-ExecutionPolicy -Scope CurrentUser bypass

-Scope CurrentUser：影响当前用户
```

符：绕过 PowerShell 执行策略的 15 种方法

https://www.netspi.com/blog/technical-blog/network-penetration-testing/15-ways-to-bypass-the-powershell-execution-policy/

### 2.3 数据处理

```
#类似于grep、findstr
Select-Srting
```

### 2.5 导入本地脚本

```
Import-Module（ipmo） .\PowerView.psl			#导入PowerView.psl脚本
```

## 三、语法

```
Get-NetOU StudentMachines | %{Get-NetComputer -ADSPath $_}

%{}：这是 PowerShell 的脚本块（script block）语法，用于对输入的每个对象执行括号内的命令
$_：这是一个自动变量，代表管道传递给脚本块的当前对象。在这个上下文中，$_ 将是 Get-NetOU 函数返回的 OU 对象。
```

