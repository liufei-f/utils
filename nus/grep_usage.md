
```bash
grep -rl "关键词" .
```
-r 递归搜索子目录
-l 只显示文件名，不显示匹配的行

只搜索当前目录（不含子目录）：
```bash
grep -l "关键词" *
```

搜索特定类型的文件：
```bash
grep -rl "关键词" . --include="*.txt"
grep -rl "关键词" . --include="*.py"
```
忽略大小写：
```bash
grep -ril "关键词" .
```