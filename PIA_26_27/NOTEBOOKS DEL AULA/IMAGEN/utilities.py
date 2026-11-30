# Función auxiliar para mostrar imagenes con Matplotlib
import cv2
import matplotlib.pyplot as plt

import matplotlib.pyplot as plt

def mostrar(*imagenes, titulos=None, tam=5):
    """Muestra una o varias imágenes de OpenCV (BGR) en el notebook."""
    n = len(imagenes)
    titulos = titulos or [''] * n
    fig, axes = plt.subplots(1, n, figsize=(tam * n, tam))
    if n == 1:
        axes = [axes]
    for ax, img, titulo in zip(axes, imagenes, titulos):
        if img.ndim == 2:  # escala de grises
            ax.imshow(img, cmap='gray', interpolation='nearest') # muestra la imagen en escala de grises
        else:              # color: BGR -> RGB
            ax.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB), interpolation='nearest') # el ctvtColor convierte de BGR a RGB. Aquí se muestra la imagen en color
        ax.set_title(titulo)
        ax.axis('off')
    plt.tight_layout()
    plt.show()