---
created: 2026-06-07T16:34
updated: 2026-12-05T23:26
---
云真机伪装
```cmd
# OEM启动
emulator.exe -avd "Pixel_9_Pro" -writable-system -no-snapshot-load
设置系统语言，手动在设备管理器关闭，再重复以上命令启动
adb root
adb remount
# 写入指纹(Pixel 9 Pro)
adb shell "echo 'ro.product.model=Pixel 9 Pro' >> /system/build.prop && echo 'ro.product.brand=google' >> /system/build.prop && echo 'ro.product.name=caiman' >> /system/build.prop && echo 'ro.product.device=caiman' >> /system/build.prop && echo 'ro.build.type=user' >> /system/build.prop && echo 'ro.build.tags=release-keys' >> /system/build.prop && echo 'ro.build.fingerprint=google/caiman/caiman:15/AP3A.240905.001.A2/12345678:user/release-keys' >> /system/build.prop && echo 'ro.serialno=R58N9Pro2025X' >> /system/build.prop"
# Pixel4的指纹
adb shell "echo 'ro.product.model=Pixel 4' >> /system/build.prop && echo 'ro.product.brand=google' >> /system/build.prop && echo 'ro.product.name=flame' >> /system/build.prop && echo 'ro.product.device=flame' >> /system/build.prop && echo 'ro.build.type=user' >> /system/build.prop && echo 'ro.build.tags=release-keys' >> /system/build.prop && echo 'ro.build.fingerprint=google/flame/flame:13/TQ3A.230901.001/12345678:user/release-keys' >> /system/build.prop && echo 'ro.serialno=4R58N4Device2025X' >> /system/build.prop"
#
adb reboot
adb root
adb remount
adb shell getprop ro.product.model
adb shell getprop ro.build.fingerprint
# 删除root痕迹
adb shell "rm -f /system/bin/su /system/xbin/su /sbin/su /vendor/bin/su"
adb shell "which su"
```
