import matplotlib.pyplot as plt #save the trouble spelling
import test


fig, ax = plt.subplots()

print(fig,type(fig)) #一个640*480的图片
print(ax,type(ax)) #图片中的具体图表，也就是坐标系
"""结果为：
Figure(640x480) <class 'matplotlib.figure.Figure'>
Axes(0.125,0.11;0.775x0.77) <class 'matplotlib.axes._axes.Axes'>"""
# 入口就是这两个变量，所有变量往fig和ax里传

# # test 1 传入一个数组
ax.plot([1,3,2,4])
# 结果：横坐标从0开始([0,1,2,3],纵坐标依靠传入数组)

# test 2 传入处理好的其他数组

# plot-折线图
ax.plot(test.dates, test.highs, c="red", alpha=0.6)
ax.plot(test.dates, test.lows, c="blue", alpha=0.6)
ax.fill_between(test.dates, test.highs, test.lows, facecolor='blue', alpha=0.1) #颜色，透明度

# scatter-散点图
# ax.scatter(test.dates, test.highs, c="red")
# ax.scatter(test.dates, test.lows, c="blue")

# 横轴标注
'方式1'
ax.axes.xaxis.set_ticks(range(0,365,60))
ax.axes.xaxis.set_ticklabels(['2024-01','2024-03','2024-05','2024-07','2024-09','2024-11','2025-01'])

'方式2'
# ax.axes.xaxis.set_ticks(
#     range(0,365,60),
#     ['2024-01','2024-03','2024-05','2024-07','2024-09','2024-11']
# )

'方式3'
# plt.xticks(
#     range(0,365,60),
#     ['2024-01','2024-03','2024-05','2024-07','2024-09','2024-11']
# )

fig.autofmt_xdate()  #将x轴的标注斜过来，免得太挤不便于阅读

plt.rcParams['font.sans-serif'] = ['microsoft YaHei'] #默认不支持中文
ax.set_title('2024 California daily temps', fontsize=16)
ax.set_xlabel('date', fontsize=10)
ax.set_ylabel('temp', fontsize=10)
ax.tick_params(axis='both', which='major', labelsize=10)



plt.show()
