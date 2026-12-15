---
created: 2025-09-12T17:29
updated: 2026-12-05T23:26
---
详细的利用方式和参数意思都会在官方文档中写明，更多地图key的利用方式可参照下方给出的各家的**开发文档&帮助**说明

## 利用方式

### 高德

https://lbs.amap.com/api/cooperation/jkd

```
#高德webapi-步行路径规划
https://restapi.amap.com/v3/direction/walking?origin=116.434307,39.90909&destination=116.434446,39.90816&key=这里写key
 
#高德webapi-逆地理编码
https://restapi.amap.com/v3/geocode/regeo?key=这里写key&s=rsv3&location=116.434446,39.90816&callback=jsonp_258885_&platform=JS
 
#高德小程序定位
https://restapi.amap.com/v3/geocode/regeo?key=这里写key&location=117.19674%2C39.14784&extensions=all&s=rsx&platform=WXJS&appname=c589cf63f592ac13bcab35f8cd18f495&sdkversion=1.2.0&logversion=2.0
```

### 百度

https://lbsyun.baidu.com/faq/api?title=webapi

```
#百度webapi-获取POI营业状态：
https://api.map.baidu.com/place/v2/search?query=ATM机&tag=银行&region=北京&output=json&ak=这里写key
 
#百度webapiIOS版
https://api.map.baidu.com/place/v2/search?query=ATM机&tag=银行&region=北京&output=json&ak=这里写key=iPhone7%2C2&mcode=com.didapinche.taxi&os=12.5.6
```

### 腾讯

https://lbs.qq.com/service/webService/webServiceGuide/webServiceOverview

```
#腾讯webapi-地点搜索
https://apis.map.qq.com/ws/place/v1/search?keyword=酒店&boundary=nearby(39.908491,116.374328,1000)&key=这里写key
```



### 挖掘思路/漏洞点

如果出现错误代码10006或10008，说明不存在这个漏洞；如果返回了地理位置，说明漏洞存在