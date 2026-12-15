---
created: 2026-11-25T12:08
updated: 2026-12-15T13:05
---
连接设备
```
adb connect <ip>:<port>
```
如何把电脑上的文件或文件夹传到设备里面？
```
adb push f:/东京热.avi /mnt/avi/
```
如何把设备里面的文件或文件夹传到电脑上？
```
adb pull /mnt/avi/苍老师.avi f:/avi/
```
安装APK
```
adb install d:\qq.apk
```
卸载APK
```
adb uninstall 包名
```

### PM包命令
获取设备所有包名
```
adb shell pm list packages

获取设备所有包名并且包括APK路径
adb shell pm list packages -f

# 获取包名对应的APK路径
adb shell pm path packageName

# 清理应用数据
adb shell pm clear packageName

# 启动应用
adb shell am start -n 包名/Activity类名

# 启动应用宝：
adb shell am start -n com.tencent.android.qqdownloader/com.tencent.assistant.activity.SplashActivity

# 指定设备启动动应用宝：
adb -s 127.0.0.1:5555 shell am start -n com.tencent.android.qqdownloader/com.tencent.assistant.activity.SplashActivity

# 关闭应用
adb shell am force-stop 包名

# 模拟输入
adb shell input text 字符串(不支持中文)

# 模拟按键
adb shell input keyevent 键值

# 模拟鼠标点击
adb shell input tap X Y

# 模拟鼠标滑动
adb shell input swipe X1 Y1 X2 Y2

# 截屏
adb shell screencap -p /sdcard/screencap.png

# 设置手机IMEI/IMSI/手机号/SIM卡序列号(1.7之后版本)
adb shell setprop phone.imei 865166023949731
adb shell setprop phone.imsi 460000000000000
adb shell setprop phone.linenum 13800000000
adb shell setprop phone.simserial 89860000000000000000
```
