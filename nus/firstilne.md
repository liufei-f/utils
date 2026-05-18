
linux 看当前文件夹下每个文件的前两行

```bash
for f in *; do echo "=== $f ==="; head -2 "$f"; done
```


gz文件先解压
```bash
for f in *.gz; do echo "=== $f ==="; zcat "$f" | head -2; done
```

