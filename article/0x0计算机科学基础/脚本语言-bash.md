---
created: 2024-11-15T22:55
updated: 2026-12-05T23:26
---
### 一、shell脚本编写与执行

##### 1、新建文本文件

```bash
vim 1.sh
```

##### 2、代码<1.sh>

脚本解释器，不管选择哪种最后调用的还是/bin/dash
#! /bin/bash
#! /bin/dash
#! /bin/sh

```bash
echo longyusec.com
ls
```

赋予1.sh文件可执行权限

```bash
chmod +x 1.sh
chmod 777 1.sh
```

##### 3、执行

a.赋权后执行

```bash
./1.sh
```

b.使用脚本解释器执行，输出不带颜色

```bash
sh 1.sh
bash 1.sh
dash 1.sh
```

c.使用命令source执行，相较于b方式的输出会带有颜色

```bash
souce 1.sh
```

### 二、变量

##### 1、变量声明和定义

变量由数字、下划线和字符串组成
注意：变量不能以数字开头，如`1name`，变量中间不能有空格，如`long yu`，但可以用`long_yu`

```bash
name="xiaoyu"
```

##### 2、输出变量

```bash
echo $name
```

可以同时输出多个变量

```bash
name="xiaoyu"
age="27"
echo my name is $name.and my age is $age years old
echo "my name is $name.and my age is $age years old"	#不加或加双引号效果一样
echo 'my name is $name.and my age is $age years old'	#使用单引号会将内容当做字符串输出

=========================================================================
my name is xiaoyu.and my age is 27 years old
my name is xiaoyu.and my age is 27 years old
my name is $name.and my age is $age years old
```

变量用`双引号`或`花括号`包裹做区分

```bash
echo my name is $name.and my age is "$age"years old
echo my name is $name.and my age is {$age}years old

=========================================================================
my name is xiaoyu.and my age is 27years old
my name is xiaoyu.and my age is 27years old
```

##### 3、查看定义的变量

```bash
set
set | grep name	#查看与name相关的变量
unset name #删除变量name
```

##### 4、常见变量查看

```bash
echo $HOME	#当前用户的目录
which --a ls #查看ls命令脚本的所在路径
echo $PATH	#查看环境变量
```

### 三、环境变量

$PATH：环境变量，定义了系统在哪些目录下寻找可执行程序，如输入`ls`，系统会在环境变量中所指定的目录顺序调用`/usr/bin/ls`程序运行

1、可以将脚本保存到环境变量中的目录下，后在任意目录中

```bash
/
vim 1.sh
/
mv 1.sh /usr/bin/	#将1.sh从当前目录/移动到/usr/bin/目录下
/
1.sh	#执行脚本
```

2.1、也可以将/root/目录添加到环境变量中，让整个目录的文件都可以直接执行（临时的）

```bash
export PATH=/root:PATH	#将/root目录添加到原有PATH变量值的最前面
```

2.2、刚才的export只是设置了临时变量，只有写入配置文件才能永久生效

```bash
vi .bashrc
export PATH=/root:PATH
source		#变量生效，或者重启生效
```

### 四、参数传递和数学运算

##### 参数传递

```bash
echo 执行的文件名是：$0
echo 第一个参数是：$1
echo 传递的参数作为一个字符串显示：$*
echo 传递的参数独立作为每个字符串显示：$@
echo 传递到脚本的参数个数是：$?
echo 脚本运行的当前进程ID是：$$

=========================================================================
#指定一个参数后运行脚本
bash test.sh name
执行的文件名是：test.sh
第一个参数是：name
传递的参数作为一个字符串显示：name
传递的参数独立作为每个字符串显示：name
传递到脚本的参数个数是：0	#0表示程序正常运行
脚本运行的当前进程ID是：30790
```

##### 数学运算

```bash
#加法
expr 5 + 10
#减法
expr 12 - 6
#乘法
expr 20 /* 10
#除法
expr 20 / 10
#取余
expr 20 % 10
```

### 五、字符串相关操作

打印字符串的长度

```bash
str="hello world"
echo ${#str}
```

只打印第0、1、2个字符

```bash
echo ${str:0:3}
```

##### 运算符和逻辑运算符

```bash
str1="hello"
str2="hell0"

if [ "$str1" = "$str2" ]; then		#[ 和 ]之间要有空格
        echo "True"
else
        echo "False"
fi	#fi是if判断结束的关键字
```

```bash
str1="hello"
str2="hell0"

if [ -z $str1 ]; then		#-z 检查字符创长度是否为零，反之为-n
        echo "True"
else
        echo "False"
fi
```

##### 布尔运算

```bash
num1=9
num2=19
if [ $num1 != 9 ]; then
        echo num1不等于9
else
        echo num1等于9
fi
```

##### 与运算

```bash
num1=9
num2=19
#使用 -a 作为逻辑与运算符来正确连接两个条件，并给变量加上双引号确保正确，-a 俩个条件都满足，-o只需满足一个条件
if [ "$num1" != 9 -a "$num2" -lt 20 ]; then	#-lt "less than"（小于）的缩写
        echo num1不等于9
else
        echo num1等于9
fi
```

### 六、脚本与用户交互

```bash
read -p "请输入你的姓名：" name	#-p prompt提示，指定一个字符串作为输入提示

read -t 10 -p "请输入你的姓名：" name	#-t 指定时间
#10秒内没有输入会自动退出程序

read -n 3 -t 10 -p "请输入你的姓名：" name	#-n 限制输入字符串的个数
#限制字符串输入为3个
```

示例

```bash
read -p "请输入您的姓名：" name
echo "您输入的姓名是：$name，请您确认！"
```

### 七、选择结构与循环结构

##### 关系运算符

```
-eq	#等于
-lt	#小于
-gt	#大于
-ne	#不等于
```

##### if条件判断

```bash
a=10
b=19
if [ "$a" -eq "$b" ]; then
        echo "a=b"
elif [ "$a" -gt "$b" ]; then
        echo "a>b"
else
        echo "没有符合上述条件"
fi
```

##### case语句

```bash
read -p "input your number:" num
case $num in
        1)echo your number is 1
        ;;
        2)echo your number is 2
        ;;
        *)echo your number is other
        ;;
esac
```

##### for循环结构

```bash
for num in 1 2 3 4 5
do		#do是循环开始的关键字
        echo "The number is $num"
done	#done是循环结束的关键字

=========================================================================
The number is 1
The number is 2
The number is 3
The number is 4
The number is 5
```

也可以输出字符串

```bash
for num in "Hello World"
do
        echo "The number is $num"
done
                                                                         =========================================================================
The number is Hello World
```

#输出数字1-100

~~~bash
#例1
for i in `seq 1 100`	#seq 命令可以生成从起始值到结束值的整数序列，步长默认为1
do
        echo $i
done
`````````````````````````````````````````````````````````````````````````
#例2
for i in $(seq 1 100)
do
		echo $i
done
`````````````````````````````````````````````````````````````````````````
#例3
#for((初始化; 条件; 执行代码))
for ((i=1; i<100; i++))
do
        echo $i
done
~~~

##### while循环结构

输出数字1-100

~~~bash
#例1
i=1
#while((条件))
while (($i <= 100))
do
		echo $i
		#((执行代码))
		((i++))
done
`````````````````````````````````````````````````````````````````````````
#例2
i=1
while (($i <= 100))
do
		echo $i
		let "i++"
#let 是一个内建命令，用于执行算术运算。它可以用来对变量进行加、减、乘、除等算术操作。
#let expression
done
~~~

##### until循环结构

```bash
i=0
until [ ! $i -lt 10 ]
do
        echo $i
        ((i++))
done
```

### 八、函数的基本创建调用

```bash
#创建一个函数，名为DemoFunc，函数会输出字符串"Hello World!"和第一个参数
DemoFunc() {
	echo "hello World!"
	echo "First parameter is $1"
}
#调用函数，传递参数test
DemoFunc test
========================================================================
hello World!
First parameter is test
```

### 九、重定向和脚本相互调用

##### 脚本间调用

~~~bash
#例1-一个脚本调用另一个脚本
>vim test-1.sh
echo "Hello world!"
>vim test-2.sh
. test-1.sh
>bash test-2.sh

========================================================================
Hello world!
````````````````````````````````````````````````````````````````````````
#例子2-一个脚本调用另一个脚本的参数
>vim test-1.sh
name="xiaoyu"
age=18
>vim test-2.sh
source test-1.sh
echo "My name is $name, and i am "$age"years old."

========================================================================
My name is xiaoyu, and i am 18years old.
~~~

##### 输出重定向

将原本要显示的内容输出到一个文本文件当中

```bash
#显示当前目录下的内容并将输出结果保存到1.txt文件当中
ls > 1.txt
#追加内容
ls >> 1.txt
```

##### 输入重定向

将文本文件中的内容输入作为命令原本要输出的对象后输出内容

```bash
#dirs.txt是一些路径和目录
>vim dirs.txt
/home/user/Documents
/home/user/Pictures
/home/user/Music
#将dirs.txt中的内容作为当前目录输出结果
>ls -l < dirs.txt
```

##### 文件描述符

```
0	标准输入
1	标准输出
2	错误输出
```

~~~bash
#如果输出正确，则输出到test1.txt中
ls > test1.txt 2> test2.txt
cat test1.txt

=========================================================================
Downloads/     Pictures/	Templates/	Desktop/		Public/             test1.txt   	Videos/		Documents/    Music/           test2.txt
`````````````````````````````````````````````````````````````````````````
#如果输出错误，则错误结果输出到test2.txt中
#假设要输入ls命令但输入了一个不存在的指令
lsa > test1.txt 2> test2.txt
cat test2.txt

========================================================================
找不到命令 “lsa”，您的意思是：
  “lsd” 命令来自 Debian 软件包 lsd
  “lsw” 命令来自 Debian 软件包 suckless-tools
  “lsc” 命令来自 Debian 软件包 livescript
  “gsa” 命令来自 Debian 软件包 gwenhywfar-tools
  “lsar” 命令来自 Debian 软件包 unar
  “lqa” 命令来自 Debian 软件包 lqa
  “sa” 命令来自 Debian 软件包 acct
  “tlsa” 命令来自 Debian 软件包 hash-slinger
  “ls” 命令来自 Debian 软件包 coreutils
  “fsa” 命令来自 Debian 软件包 fsa
尝试 apt install <deb name>
~~~

