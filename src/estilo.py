"""Estilo común para los gráficos del proyecto."""
import matplotlib.pyplot as plt

# Paleta categórica validada (colores distinguibles también con daltonismo), en orden fijo.
AZUL, NARANJA, AQUA, AMARILLO, MAGENTA = '#257de0', '#f47230', '#00b894', '#f2a600', '#ee7fac'
GRIS = '#9a9a9a'
TEXTO, TEXTO_2 = '#191919', '#666666'


def aplicar():
    plt.rcParams.update({
        'figure.figsize': (10, 5),
        'figure.dpi': 110,
        'savefig.dpi': 160,
        'savefig.bbox': 'tight',
        'font.size': 11,
        'axes.titlesize': 14,
        'axes.titleweight': 'bold',
        'axes.titlelocation': 'left',
        'axes.labelcolor': TEXTO_2,
        'axes.edgecolor': '#cccccc',
        'axes.spines.top': False,
        'axes.spines.right': False,
        'axes.grid': True,
        'axes.grid.axis': 'y',
        'axes.axisbelow': True,
        'grid.color': '#ececec',
        'grid.linewidth': 0.8,
        'xtick.color': TEXTO_2,
        'ytick.color': TEXTO_2,
        'lines.linewidth': 2,
        'legend.frameon': False,
    })


def titulo(ax, conclusion, subtitulo):
    """Título con la conclusión y subtítulo con qué se mide."""
    ax.set_title(conclusion, pad=26)
    ax.text(0, 1.02, subtitulo, transform=ax.transAxes, color=TEXTO_2, fontsize=10)


def fuente(fig, texto):
    fig.text(0.01, -0.06, f'Fuente: {texto}. Elaboración propia.', color=TEXTO_2, fontsize=8.5)
