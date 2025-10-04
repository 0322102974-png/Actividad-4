import matplotlib.pyplot as plt

categories = ['A','B','C','D','E',]
values = [5, 10, 15, 20, 25]

colors = ['red', 'blue', 'green', 'orange', 'purple']

plt.bar(categories, values, color=colors)

plt.xlabel('categorias')
plt.ylabel('valor')
plt.title('Grafica de color')
plt.show()