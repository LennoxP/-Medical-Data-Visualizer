# Para testar o código acima:
from medical_data_visualizer import draw_cat_plot, draw_heat_map

# Salvar os gráficos
cat_plot = draw_cat_plot()
cat_plot.savefig("catplot.png")

heat_map = draw_heat_map()
heat_map.savefig("heatmap.png")
