---
created: 2025-09-20T18:29
updated: 2026-12-12T11:45
---
使用python新建shell
```
python -c 'import pty;pty.spawn("/bin/bash")'
```
# Autoruns

- 微软官方 Sysinternals 套件，集中展示计划任务、服务、注册表 Run 项、组策略脚本等几乎所有自启动位置。
- **关键操作**：`Options` → 勾选 **Hide Microsoft entries**，过滤微软签名项，暴露第三方/可疑配置。
- 选中条目后可用 **Jump to Entry** 跳转到对应注册表或文件路径。
- 官方版本无内置中文界面，汉化版存在篡改风险，建议使用英文原版。
批量排查时可用 `autorunsc -a` 定向导出，不必逐一手点：

| 类别               | Autoruns 标签页       | `autorunsc -a` 参数 |
| ---------------- | ------------------ | ----------------- |
| 全部               | Everything         | `*`               |
| 登录启动             | Logon              | `l`（默认）           |
| 服务与非禁用驱动         | Services / Drivers | `s`               |
| 计划任务             | Scheduled Tasks    | `t`               |
| WMI 条目           | WMI                | `m`               |
| 映像劫持             | Image Hijacks      | `h`               |
| AppInit DLLs     | AppInit            | `d`               |
| Winlogon 项       | Winlogon           | `w`               |
| Explorer 附加组件    | Explorer           | `e`               |
| 启动执行映像           | Boot Execute       | `b`               |
| LSA 安全提供者        | LSA Providers      | `r`               |
| 打印机监视器 DLL       | Print Monitors     | `p`               |
| Winsock 协议/网络提供者 | Network Providers  | `n`               |

# 注册表相关
## IFEO镜像劫持
IFEO (Image File Execution Options) 是Windows的一个调试机制，可以用来劫持程序执行，当系统启动某个程序时，会检查注册表中的IFEO设置，如果存在对应的调试器设置，则会先启动调试器。
```
注册表位置
HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Image File Execution Options\[程序名]

示例
劫持notepad.exe，使其启动时先执行cmd.exe
```
**排查：**
**Autoruns**：在 `Everything` 中搜索 `Image File Execution Options` 相关条目
## 启动项后门
将恶意程序复制到Windows启动目录，实现系统启动时自动执行。
```
启动目录位置
# 当前用户
%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup
或
win+r: shell:startup
# 所有用户
%PROGRAMDATA%\Microsoft\Windows\Start Menu\Programs\StartUp
```
## 注册表启动项(Run键)后门
通过修改注册表实现程序自启动
```
常见注册表位置
HKCU\Software\Microsoft\Windows\CurrentVersion\Run
HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Run
HKCU\Software\Microsoft\Windows\CurrentVersion\RunOnce
HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\RunOnce

HKLM\Software\Microsoft\Windows\CurrentVersion\RunOnceEx（支持Depend子键，可在登录时加载 DLL）

# 服务启动项注册表
HKCU\Software\Microsoft\Windows\CurrentVersion\RunServices
HKLM\Software\Microsoft\Windows\CurrentVersion\RunServices
HKCU\Software\Microsoft\Windows\CurrentVersion\RunServicesOnce
HKLM\Software\Microsoft\Windows\CurrentVersion\RunServicesOnce
# 基于策略的自启动注册表
HKCU\Software\Microsoft\Windows\CurrentVersion\Policies\Explorer\Run
HKLM\Software\Microsoft\Windows\CurrentVersion\Policies\Explorer\Run

# 启动文件夹注册表
HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer\"User Shell Folders"
HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer\"Shell Folders"
HKLM\Software\Microsoft\Windows\CurrentVersion\Explorer\"User Shell Folders"
HKLM\Software\Microsoft\Windows\CurrentVersion\Explorer\"Shell Folders"

HKCU\Software\Microsoft\Windows NT\CurrentVersion\Windows（load值）
```
### 利用
```
reg add "HKCU\Software\Microsoft\Windows\CurrentVersion\Run" /v "OneDriveSync" /t REG_SZ /d "C:\你的后门路径.exe" /f
```

## 计划任务后门
使用Windows计划任务服务创建定时执行的任务
### 利用
```
schtasks /create /sc minute /mo 5 /tn "Microsoft\Windows\Maintenance\SecurityScan" /tr "C:\malware.exe" /f

schtasks /create /tn "Microsoft\Windows\Maintenance\SecurityScan" /tr "C:\你的后门路径.exe" /sc onstart /ru SYSTEM /f
```
**排查：**
**Autoruns 标签**：`Scheduled Tasks`
## Winlogon后门
修改用户登录初始化程序，在用户登录时执行恶意代码
```
注册表位置
HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon
Userinit值：系统会在用户登录时执行此值指定的程序
```
**排查：**
**Autoruns 标签**：`Winlogon`，`Everything` 中搜索相关条目
## Logon Scripts后门
用户登录 Windows 时，系统会读取环境变量并执行对应的登录脚本；在当前用户环境变量注册表中写入 `UserInitMprLogonScript` 键值，让系统在用户登录时自动执行指定的脚本或程序
```
注册表位置
HKCU\Environment

UserInitMprLogonScript(REG_SZ)值：可执行文件/脚本的完整路径
```
## 文件关联后门
通过篡改特定文件扩展名（如 `.txt`、`.pdf`、`.exe` 等）与默认打开程序之间的映射关系，使用户在双击打开正常文件时，隐蔽地触发恶意负载
```
注册表位置
HKEY_CURRENT_USER\Software\Classes
HKEY_LOCAL_MACHINE\Software\Classes
HKEY_CLASSES_ROOT

例子
用户打开 test.txt -> 系统查询 .txt 对应的类型（如 txtfile） -> 查找 txtfile\shell\open\command 下的默认执行命令 -> 执行被篡改的恶意程序路径（通常会同时拉起正常程序以防用户察觉)
```

### 直接修改注册表键值  
修改特定后缀对应的 shell\open\command 默认值。例如将原本的 notepad.exe "%1" 替换为恶意脚本或木马启动器，并在后台静默打开原文件
[Windows文件关联劫持深度解析与根治方案](https://blog.csdn.net/weixin_29327525/article/details/166062147)
### 命令行工具修改  
利用系统自带的 assoc（修改扩展名关联）和 ftype（修改文件类型打开命令）命令快速修改关联配置（需管理员权限）
### 劫持 UserChoice（现代 Windows 常见）  
在 Windows 8/10/11 中，用户手动设置的默认程序受 UserChoice 键下的hash保护。高级恶意软件会通过逆向算法伪造该哈希值，直接接管常用格式（如 .pdf、.jpg）的默认打开方式
### 特殊对象关联（Junction Folders / Library Files）  
通过创建特殊的文件夹扩展名或库文件（.library-ms），将其关联到注册表 CLSID 下的恶意 COM 组件（DLL），从而在用户浏览目录时触发执行。 [1](https://3gstudent.github.io/%E6%B8%97%E9%80%8F%E6%8A%80%E5%B7%A7-Junction-Folders%E5%92%8CLibrary-Files%E7%9A%84%E5%90%8E%E9%97%A8%E5%88%A9%E7%94%A8)
## 屏幕保护程序后门
Windows 屏保文件本质上也是可执行文件（PE 结构），当系统闲置达到设定时间后会自动运行指定的屏保路径；通过篡改屏幕保护程序配置或恶意 `.scr` 文件，在用户离开电脑、系统闲置超时触发屏保时自动执行恶意代码
```
注册表位置
# 默认屏保路径
HKEY_CURRENT_USER\Control Panel\Desktop
SCRNSAVE.EXE值：指向恶意 .scr 或可执行程序
# 相关的键名和键值
ScreenSaveActive：开启/关闭屏保
ScreenSaverTimeout：闲置等待时间，单位为秒
```
### 利用
```
# 1. 为屏幕保护创建一个注册表项并插入后门
reg add "HKEY_CURRENT_USER\Control Panel\Desktop" /v "SCRNSAVE.EXE" /t REG_SZ /d "C:\\windows\\system32\\notepad.exe" /f
# 2. 再创建一个注册表项设置屏幕保护的超时时间决定什么时候启动屏幕保护程序(设置超时时间为10秒)
reg add "HKEY_CURRENT_USER\Control Panel\Desktop" /v "ScreenSaveTimeOut" /t REG_SZ /d "10" /f
```
## 隐藏注册表键值
利用原生 API(NtSetValueKey) 创建以 `null` 字节开头的键名。目的是在 `regedit` 或 Autoruns 中隐身，常配合其他注册表后门使用
```
HKCU\SOFTWARE\Microsoft\Windows\CurrentVersion\Run
HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Run
```
## WMI远程执行
```
wmic /node:targethost process call create "cmd.exe /c powershell -enc JABz..."
```
## WMI无文件后门
使用Windows Management Instrumentation (WMI) 创建事件过滤器，实现无文件持久化；创建WMI事件过滤器和消费者，当特定事件发生时自动执行恶意程序

**排查：**
- 使用 Sysinternals **Autoruns**（关注 WMI 项）或通过 PowerShell 查询 `root\subscription` 命名空间下的 `__EventFilter`、`__EventConsumer`、`__FilterToConsumerBinding` 实例
- Sysmon 事件 19/20/21（filter / consumer / binding）；`scrcons.exe` 异常创建；`WMI-Activity` 事件 ID 5857
## Bitsadmin后门
BITS Job **跨重启持久化**，且 `SetNotifyCmdLine` 可在 BITS 任务失败时自动执行指定命令行。创建一个“注定失败”的 BITS Job，把通知命令行设为拉起目标程序，每次 Job 失败都会触发一次执行，不涉及服务、计划任务或 Run 键。
**排查：**
`bitsadmin /list /allusers /verbose` 中带 `NotifyCmdLine` 的 Job；非系统来源的 BITS 传输任务。
## 服务后门
由服务控制管理器（SCM）管理，可在用户登录前随系统启动，生命周期从开机到关机，适合长时间持续运行的后台程序
```
注册表位置
HKLM\System\CurrentControlSet\Services
```
**排查：**
- **Autoruns 标签**：`Services`
## AppInit DLLs
配置在注册表中的 AppInit DLL 会被加载到几乎所有加载了 `User32.dll` 的进程中。通常用于注入代码，理论上也可附带执行保活逻辑。
**排查：**
**Autoruns**：在 `Everything` 中留意相关条目

## 驱动
```
注册表位置
HKLM\SYSTEM\CurrentControlSet\Services\<DriverName>
Start值决定加载阶段，可早于任何用户态服务甚至登录界面。Start=0（boot）或 Start=1（system）的非微软驱动指向不明路径时，优先级应高于普通用户态服务。
```
**排查：**
**Autoruns 标签**：`Drivers`，或 `autorunsc -a s`（自动启动服务和非禁用驱动）
## COM 劫持
Windows 解析 COM 类时，`HKCU\Software\Classes\CLSID` 的优先级高于 `HKLM`，而 `HKCU` 普通用户可写。
```
注册表位置
HKCU\Software\Classes\CLSID
```
### InprocServer32 劫持
在高频加载的 COM CLSID 下，于 `HKCU` 创建同名 `InprocServer32` 指向恶意 DLL；受信任进程加载该 COM 对象时，DLL 在其上下文中执行，无需管理员权限。
### 计划任务 COM 触发器
枚举计划任务中 `Actions.ClassId` 指向 COM CLSID 的任务，在 `HKCU` 补建缺失的注册，使恶意 DLL 在下次登录触发任务时加载。**任务本身正常，被劫持的是它调用的 COM 组件**。
### TreatAs + ScriptletURL
通过 `HKCU\...\CLSID\{victim}\TreatAs` 将稳定 CLSID 重定向到基于 `scrobj.dll` 的脚本组件，执行 `.sct` 脚本，**完全不落地常规 PE**。
**排查：**
`HKCU\Software\Classes\CLSID` 下是否存在与 `HKLM` 同名 CLSID 但 `InprocServer32` 指向非系统路径的项；计划任务中 `ClassId` 非空的任务，其对应 CLSID 是否在 `HKCU` 中“额外”存在


# 其它
## $符号账户
使用`net user`列出用户时是看不到以 `$` 结尾的用户名的用户的
### 利用
```
net user admin$ YourPassword /add
net localgroup administrators admin$ /add
```
**排查：**
打开“计算机管理”里的“本地用户和组”进行查看
## 影子账户
```
注册表位置
HKEY_LOCAL_MACHINE\SAM\SAM\Domains\Account\Users
```
## powershell配置文件后门
```
# 1. 创建profile.ps1,
echo "c:\windows\system32\calc.exe" > profile.ps1
# 2. 配置路径(如果windowspoweshell不存在就自己创建一个)
%HOMEPATH%"\documents"\windowspowershell
# 3. 放入对应的配置文件目录
move profile.ps1 %HOMEPATH%"\documents"\windowspowershell
# 4. 运行powershell
```
## 进程注入
向目标进程注入shellcode，实现代码执行。
**常用注入技术**:
- VirtualAllocEx + WriteProcessMemory + CreateRemoteThread
- SetWindowsHookEx
- QueueUserAPC
DLL劫持检测
创建恶意DLL
删除服务
进程列表
查找进程

# 关联项目
[awesome-malware-persistence](https://github.com/Karneades/awesome-malware-persistence)
Go
https://github.com/Maikefee/Windows-Persistence-Tool
https://github.com/wgpsec/CreateHiddenAccount
C++
https://github.com/S12cybersecurity/RatInject
C#
https://github.com/outflanknl/SharpHide (隐藏注册表键值)

# 排查注意事项与实战盲区

- **避免无限重启死循环**：服务/任务的恢复设置中通常有“重置失败计数”（如 1 天）及逐步延长重启间隔的设定，防止程序一启动就崩溃被无限拉起。
- **优先保证工具可靠性**：排查保活配置时建议使用官方英文版 Autoruns，避免汉化版篡改风险。
- **重点核查对象**：非微软的、指向不明路径的 Winlogon 通知、WMI 订阅、IFEO 配置、AppInit DLL 条目、COM CLSID 劫持、BITS `NotifyCmdLine`、`Start=0/1` 的非微软驱动。
- **服务 `ImagePath` 的“寄生参数”**：路径合法不代表加载的 DLL 也合法。`svchost.exe -k netsvcs` 这类 `ImagePath` 需要进一步核实其 `ServiceDll` 子项是否指向非系统 DLL。
- **“已禁用”不等于“不会运行”**：一个服务或任务显示为禁用，可能被另一个保活机制在运行时重新启用（如计划任务脚本执行 `sc config <svc> start= auto` 后再 `sc start`）。发现可疑项的“禁用”状态时，应确认是否有其他条目会修改其启动配置，而不是直接跳过。
- 顽固保活配置可能**同时注册服务 + 计划任务看门狗 + WMI 订阅**，需多位置交叉检查。
- 在 Autoruns 的 `Everything` 标签页直接搜索进程名，可一次性查看该进程是否利用多种方式保活。