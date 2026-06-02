Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#Indexing
#1.Positive Indexing
a="vijayawada"
a.[1]
SyntaxError: invalid syntax
a[1]
'i'
a[5]
'a'
a[9]
'a'
a[11]
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    a[11]
IndexError: string index out of range
a[1]+a[2]+a[3]+a[4]+a[5]
'ijaya'
b="i am in a class"
b[10]+b[11]+b[12]+b[13]+b[14]+b[15]
Traceback (most recent call last):
  File "<pyshell#10>", line 1, in <module>
    b[10]+b[11]+b[12]+b[13]+b[14]+b[15]
IndexError: string index out of range
b[10]+b[11]+b[12]+b[13]+b[14]
'class'
#2.Negative Indexing
b="python is a easy language"
b[-8]+b[-7]+b[-6]+b[-5]+b[-4]+b[-3]+b[-2]+b[-1]
'language'
b[-18]+b[-17]
'is'
b[-18]+b[-17]+b[-16]+b[-15]+b[-14]+b[-8]+b[-7]+b[-6]+b[-5]+b[-4]+b[-3]+b[-2]+b[-1]
'is a language'
>>> #slicing
>>> #1.Positive slicing
>>> s="i am a pytghon learner"
>>> s[0]+s[1]+s[2]+s[3]+s[4]+s[5]+s[6]
'i am a '
>>> s[8:13]
'ytgho'
>>> d="codegnan"
>>> d[0:3]
'cod'
>>> d[0:4]
'code'
>>> d[4:8]
'gnan'
>>> d[:4]
'code'
>>> d[4:]
'gnan'
>>> #2.Negative slicing
>>> r="vjijayawada is a city"
>>> r[-4:]
'city'
>>> r[-4:-1]
'cit'
>>> r[-4:0]
''
>>> r[:-11]
'vjijayawad'
>>> r[:-10]
'vjijayawada'
