# Python 列表与字典笔记

## 列表

### **定义**
使用方括号 `[]` 表示，元素之间用逗号 `,` 分隔。
示例：
```python
heros = ['tony stark', 'thor', 'peter parker', 'natasha']
```
直接 `print(heros)` 会输出整个列表结构，包括方括号。

### **元素操作**

#### **访问元素**
使用列表名加索引：`列表名[索引]`
    返回指定索引处的元素。
    索引从 `0` 开始。
    特殊索引：`-1` 返回最后一个元素。
示例：
```python
print(heros[0])  # 输出 'tony stark'
print(heros[-1]) # 输出 'natasha'
```

#### **修改元素**
通过索引直接赋值：
```python
heros[0] = 'tony stinks'
```

#### **添加元素**
**末尾添加**：使用 `append()` 方法
```python
heros.append('bruce wayne')
```
    可以创建空列表 `[]`，然后通过 `append()` 添加元素。

**指定位置插入**：使用 `insert(索引, 元素)`
```python
heros.insert(0, 'clark kent')
```
    在指定索引位置插入元素，原位置及后续元素后移。

#### **删除元素**
**使用 `del` 语句**：
```python
del heros[3]
```
    删除指定索引处的元素，后续元素自动左移。

**使用 `pop()` 方法**：
```python
popped_hero = heros.pop(索引)
```
    删除指定索引处的元素，并返回该元素的值。
    不指定索引时，默认删除最后一个元素。

**使用 `remove()` 方法**：
```python
heros.remove('thor')
```
    根据值删除元素，仅删除第一次出现的匹配值。
    若需删除所有匹配值，需使用循环。

### **组织列表**
**永久排序**：
```python
heros.sort()  # 按字母顺序排序
heros.sort(reverse=True)  # 按字母倒序排序
```

**临时排序**：
```python
print(sorted(heros))  # 返回排序后的列表，原列表不变
```

**反转列表**：
```python
heros.reverse()  # 反转列表顺序
```

**获取列表长度**：
```python
len(heros)  # 返回列表元素个数
```

### **遍历列表**
使用 `for` 循环：
```python
for hero in heros:
    print(hero)
```

## 字典

### **定义**
存储键值对，格式为 `{键: 值}`。
示例：
```python
hero_0 = {'power': 'flying', 'gender': 'armed helicopter'}
```

### **访问字典**
通过键访问值：
```python
print(hero_0['power'])  # 输出 'flying'
```
    如果键不存在，会抛出错误。

使用 `get()` 方法：
```python
value = hero_0.get('key', '默认值')
```
    如果键不存在，返回指定的默认值。

### **添加键值对**
直接为新键赋值：
```python
hero_0['hometown'] = 'Asgard'
```

### **删除键值对**
使用 `del` 语句：
```python
del hero_0['gender']  # 删除键及其对应的值
```

### **嵌套字典**
字典可以包含其他字典：
```python
heros = {
    'bruce': {'gender': 'male', 'hometown': 'earth', 'power': 'super rich'},
    'clark': {'gender': 'male', 'hometown': 'Krypton', 'power': 'all'}
}
```
访问嵌套字典：
```python
print(heros['bruce']['power'])  # 输出 'super rich'
```
注意：键必须是不可变类型（如字符串、数字、元组），以确保可哈希。

### **遍历字典**
**遍历键值对**：
```python
for k, v in heros.items():
    print(f"Key: {k}, Value: {v}")
```

**遍历键**：
```python
for k in heros.keys():
    print(k)
```

**遍历值**：
```python
for v in heros.values():
    print(v)
```
遍历方法返回的键或值可以视为列表，支持所有列表操作。