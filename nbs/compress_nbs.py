import os
import seaborn as sns
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm
from ase.io import read
import dstyle
import warnings
from mpl_toolkits.axes_grid1.inset_locator import inset_axes

# Ignore all warnings
warnings.filterwarnings("ignore")

plt.style.use("paper")
dstyle.utils.set_dpi(300)

# COLORS = {
#    "kmeans": 'green',
#    "mfps": 'orange',
#    "msc": 'blue',
#    "random": 'red',
# }
COLORS = {
    "kmeans": "#8ecae6",
    "mfps": "#2a9d8f",
    "msc": "#023047",
    "random": "#e76f51",
}

GAP20_LABELS = {
    "Fullerenes": "Fu",
    "Graphene": "Gr",
    "Nanotubes": "NT",
}
METHOD_LABELS = {
    "random": "Random",
    "mfps": "Mean FPS",
    "kmeans": "k-means",
    "msc": "MSC (ours)",
}

GAP20_DATASETS = ["Fullerenes", "Nanotubes", "Graphene"]
COMPRESSION_METHODS = ["random", "mfps", "kmeans", "msc"]
SIZES = [10, 25, 50, 75]
