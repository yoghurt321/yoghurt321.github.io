---
created: 2025-03-20T09:07
updated: 2026-12-12T16:47
---
### 安装

```
用法：git [-v | --version] [-h | --help] [-C <路径>] [-c <名称>=<值>]
 [--exec-path[=<路径>]] [--html-path] [--man-path] [--info-path]
 [-p | --paginate | -P | --no-pager] [--no-replace-objects] [--no-lazy-fetch]
 [--no-optional-locks] [--no-advice] [--bare] [--git-dir=<路径>]
 [--work-tree=<路径>] [--namespace=<名称>] [--config-env=<名称>=<环境变量>]
 <命令> [<参数>]

这些是在各种情况下常用的 Git 命令：

开始工作区（另见：git help tutorial）
- clone：将一个仓库克隆到一个新目录。
- init：创建一个新的空 Git 仓库，或重新初始化一个已存在的仓库。

处理当前更改（另见：git help everyday）
- add：将文件内容添加到暂存区。
- mv：移动或重命名文件、目录或符号链接。
- restore：恢复工作树中的文件。
- rm：从工作树和暂存区中删除文件。

查看历史记录和状态（另见：git help revisions）
- bisect：使用二分查找法找出引入错误的提交。
- diff：显示提交之间、提交与工作树之间的变化等。
- grep：打印匹配模式的行。
- log：显示提交日志。
- show：显示各种类型的对象。
- status：显示工作树的状态。

扩展、标记和调整你的公共历史记录
- backfill：在部分克隆中下载缺失的对象。
- branch：列出、创建或删除分支。
- commit：将更改记录到仓库中。
- merge：合并两个或多个开发历史。
- rebase：在另一个基础分支上重新应用提交。
- reset：将当前 HEAD 重置为指定状态。
- switch：切换分支。
- tag：创建、列出、删除或验证用 GPG 签名的标签对象。

协作（另见：git help workflows）
- fetch：从另一个仓库下载对象和引用。
- pull：从另一个仓库或本地分支获取并整合。
- push：更新远程引用及其关联的对象。
```

### 常用命令
#### 本地身份配置

```
# 查看本地git配置情况
git config list

# 提交代码前要进行的操作，绑定用户信息(加--global时表示全局配置，不加时只对当前仓库生效)
git config --global user.name "用户名"
git config --global user.email "邮箱"
```
#### 仓库管理

##### 克隆仓库
适合本地没有代码的情况
```
git clone https://github.com/xxx/xxx.git
```
##### 从零开始
1. github上创建仓库
![image-20250320090815741](image_Git/image-20250320090815741.png)
2. 初始化仓库
```
git init   
```
3. 绑定远程仓库
```
git remote add origin https://github.com/username/repository.git

origin(默认)：远程别名(理解为远程仓库起的“本地代号”)，可以修改成任意其他内容
username: 用户名
repository: 仓库名

#移除现有的远程仓库地址
git remote remove origin
```

#### 处理当前更改
```
#将代码提交到暂存区
git add . 或者 git add *
#完成提交
git commit -m "写几句备注内容"
```
#### 推送
```
#将本地代码推送到对应库的对应分支
git push origin master
git push [远程别名] [本地分支名:远程分支名]
```
#### 回退版本
```
# 指定git log中对应的commit回退版本
git reset --hard fa2f5a7a6f1b58aa07dc6eabc3f51f87972aeaa1
```

### 身份验证
Settings → Developer settings → Personal access tokens
#### HTTPS+PAT令牌创建
![image-20250320103018481](image_Git/image-20250320103018481.png)
![image-20250320103102874](image_Git/image-20250320103102874.png)
用复制的内容替代密码即可
![image-20250320103321832](image_Git/image-20250320103321832.png)
在第一次推送代码时根据提示填入
#### SSH链接+密钥
```
#本地生成rsa密钥对
ssh-keygen -t ed25519 -C <邮箱>
```
将生成的公钥上传到github进行绑定即可
### 开发
#### 普通 Fork 流程
1. 在网页上 Fork 仓库
2. 克隆（Clone）你自己的复制品
```
   git clone https://github.com/你的用户名/别人的仓库名.git
```
3. 本地新建一个分支
```
   # 切换分支，没有的话会自动创建
   git checkout -b fix-bug
```
4. 修改代码并提交（本地流程不变）
```
   git add .
   git commit -m "修复了某个Bug"
```
5. 提交后，推送到你自己的仓库
```
   git push origin fix-bug
```
6. 发起 Pull Request（PR）
代码推到你自己的仓库后，回到 GitHub 网页。在你的仓库页面上，通常会出现一个绿色的 **“Compare & pull request”** 按钮。点击它，写清楚你改了什么，然后提交给原作者。
原作者收到通知后，会审查你的代码，如果他觉得没问题，点击 Merge（合并），你的代码就真正进入了他的仓库。
##### 保持代码同步
```
# 添加原作者的仓库作为 upstream
git remote add upstream https://github.com/原作者/原仓库名.git

# 拉取原作者的最新代码
git fetch upstream

# 把原作者的最新代码合并到你的本地 main
git checkout main
git merge upstream/main

# 最后再推到你自己的 GitHub 仓库
git push origin main
```
```
# 合并代码
git merge develop
```
#### 如果你是 Collaborator（合作者）
不需要Fork，直接clone原仓库，然后继续上面流程
