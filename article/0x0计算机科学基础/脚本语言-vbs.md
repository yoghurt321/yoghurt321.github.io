---
created: 2025-09-24T22:57
updated: 2026-12-05T23:26
---
### 不显示命令行窗口执行命令

```vbscript
Set WshShell = CreateObject("WScript.Shell")
WshShell.Run "your_script.bat", 0, false
Set WshShell = Nothing

Set WshShell = CreateObject("WScript.Shell")：创建一个WScript.Shell对象，你可以把这个对象想象成一个“控制台”或者“工具箱”，它提供了许多功能，比如运行程序、操作注册表、创建快捷方式等，对象名字为WshShell
WshShell.Run "your_script.bat", 0, false：调用WshShell的Run方法，意思是运行一个程序或脚本，后面是三个参数
  "your_script.bat"：要运行的脚本的名称
    0：运行时的窗口状态(0是隐藏窗口；1是正常显示窗口；7是最小化显示窗口)
    false：是否等待程序执行完毕(false是不等待，默认值；true是等待)
Set WshShell = Nothing：当对象不再需要时，使用 Nothing 关键字来释放它所占用的内存资源作为一个脚本的结束
```

```vbscript
Set shell = CreateObject("WScript.Shell")
shell.Run "cmd /c "your_bat_commands"", 0, false

shell.Run "cmd /c "your_bat_commands"", 0, false：执行具体命令的另一种写法
  /c：执行完后面的命令后就自动关闭
```

```vbscript
Set ws = CreateObject("Wscript.Shell")
ws.run "cmd /c xxx.bat",vbhide

ws.run "cmd /c xxx.bat",vbhide：执行命令的第三种写法
  vbhide：是VBScript内置的一个常量，它的值等于数字0
```

### WeiXin消息并发

#### 只发送剪切板第一行内容的脚本

```vbscript
set WS= WScript.CreateObject("WScript.Shell")
WS.AppActivate "weixin"
for i=1 to 20
WScript.Sleep 100
WS.SendKeys "^v"
WS.SendKeys "%s"
Next
```

- WS.AppActivate "weixin"：尝试激活(即把焦点切换到最前面)标题栏包含 "weixin" 文本的窗口，可以使用`VS的Spy++的窗口搜索`功能查找标题
- for i=1 to 20：开始一个循环，重复执行下面的代码块 20 次(i 的值从 1 递增到 20)
- WS.SendKeys "^v"：模拟按下 **Ctrl + V** 组合键，粘贴`剪切板`中第一行的内容
- WS.SendKeys i：模拟输入当前循环变量 i 的值（即数字 1 到 20）
- WS.SendKeys "%s"：模拟按下 **Alt + S** 组合键，在微信中，这个快捷组合通常被设置为发送消息的快捷键
- Next： 结束循环，返回到 for 语句开始下一次循环，直到 i 达到 20

#### 发送特定文本字典的脚本

```vbscript
set WS = WScript.CreateObject("WScript.Shell")
set MessagesDict = CreateObject("Scripting.Dictionary")

MessagesDict.Add "Msg1", "这是第一条灵活的消息文本"
MessagesDict.Add "Msg2", "第二条消息,随时可以增加或删除"
MessagesDict.Add "Msg3", "第三条现在增加文本只需添加一行.Add即可"
MessagesDict.Add "Msg4", "第四条消息可以很长很详细"

WS.AppActivate "shadow"

For Each messageText In MessagesDict.Items()
    
    WS.Run "cmd /c echo " & messageText & " | clip", 0, True
    
    WS.SendKeys "^v"
    WS.SendKeys "%s"
Next

Set MessagesDict = Nothing
Set WS = Nothing
```

