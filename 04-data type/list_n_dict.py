#列表
heros = ['tony stark','thor','peter parker','natasha']
heros.append('bruce wayne')
heros.insert(0,'clark kent')

print(heros)

del heros[3]
print(heros[3]) #删除元素后 右侧元素自动左移


# 字典
DC_heros = {
		'bruce': {'gender':'male', 'hometown':'earth', 'power':'super rich'},
		'clark': {'gender':'male', 'hometown':'Krypton', 'power':'all'}
	}

kv = DC_heros.items()
k = DC_heros.keys()
v = DC_heros.values()
print(type(kv)) #<class 'dict_items'>
print(type(k)) 
print(type(v)) 