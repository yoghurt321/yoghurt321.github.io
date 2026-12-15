---
created: 2025-09-21T16:23
updated: 2026-12-15T10:58
---

> [!NOTE] 常见问题
> 关于中文显示乱码的问题
> 将文件的编码保存为ANSI即可解决

### 例-1
当前路径`%cd%`

```bat
@echo off
set current_dir=%cd%
echo [+] HuaweiOBS正在启动中，请稍后...
"%current_dir%\..\..\Language\Python38\python.exe" "%current_dir%\HuaweiOBS.py"

@echo off：关闭命令回显，让执行的命令不会显示在命令行窗口中
set current_dir=%cd%
 set：这是用来设置或显示环境变量的命令
    current_dir：这是你给这个环境变量起的名字，可以自定义
    %cd%：这是一个系统内置的变量，代表**当前目录**（Current Directory）
echo [+] HuaweiOBS正在启动中，请稍后...：打印文本
%current_dir%\..\..\Language\Python38\python.exe 和 %current_dir%\HuaweiOBS.py：具体的执行命令，加上双引号防止有空格或特殊符号导致出错
```
### 例-2
启动jar程序
```bat
@echo off
REM 设置 javaw8.exe 的路径,也可以使用环境变量
set "java8_path=java8"
set "tool_path=ExploitGUI.jar"
start "" "%java8_path%" -noverify -javaagent:CrackAgent1.jar -javaagent:%tool_path% -jar %tool_path%
```
### 例3-burpsuite的启动脚本
```bat
start "burpsuite" /B "javaw.exe" -XX:+UseG1GC -XX:+UseStringDeduplication -XX:MaxGCPauseMillis=200 -XX:+IgnoreUnrecognizedVMOptions -XX:MaxRAMPercentage=50 -Dfile.encoding=UTF-8 -noverify -javaagent:BurpKeygenCN.jar=loader,hanizfy --add-opens=java.desktop/javax.swing=ALL-UNNAMED --add-opens=java.base/java.lang=ALL-UNNAMED --add-opens=java.base/jdk.internal.org.objectweb.asm=ALL-UNNAMED --add-opens=java.base/jdk.internal.org.objectweb.asm.tree=ALL-UNNAMED --add-opens=java.base/jdk.internal.org.objectweb.asm.Opcodes=ALL-UNNAMED --enable-native-access=ALL-UNNAMED -jar "%~dp0burpsuite_pro.jar" %*
timeout /t 2 >nul
exit

start "burpsuite" /B：
start：windows命令，启动一个新进程(窗口)
"burpsuite"：新窗口的标题
/B：后台运行

# 之后跟的是JVM参数：从-XX到-noverity
# 加载java agent：-javaagent:BurpKeygenCN.ja=loader,hanizfy
loader,hanizfy：是传给该 Agent 的参数，这是破解/注册机专用的加载器，用于绕过 Burp 的正版验证
# --add-opens系列：从--add-opens=java.desktop/javax.swing=ALL-UNNAMED到--enable-native-access=ALL-UNNAMED
这些是Java 9+ 模块化系统的参数，允许 Burp 通过反射访问 JDK 内部 API

#启动主程序：-jar "%~dp0burpsuite_pro.jar" %*
%~dp0：当前批处理文件所在目录
burpsuite_pro.jar：启动的主程序
%*：把用户输入的所有额外参数原样传递给 Burp
timeout /t 2 >nul：等待2秒，隐藏等待提示
exit：：关闭当前命令行窗口
```
