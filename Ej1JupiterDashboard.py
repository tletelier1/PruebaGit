import ipywidgets as widgets
from IPython.display import display

slider = widgets.IntSlider(
    value=5,
    min=1,
    max=10,
    step=1,
    description='Valor:'
)

display(slider)