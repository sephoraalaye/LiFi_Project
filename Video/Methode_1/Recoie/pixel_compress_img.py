"""
    Ce code permet la reconstitution des images dans l'ordre dans le dossier "img_rec"
        à partir des données contenues dans le fichier 'Opti_compressed_output.txt' (fichier
        renfermant la totalité des pixels compressés de toutes les images à reconstruires
        qu'il y ait des erreurs ou pas).
    Après reconstitution, il appel et exécute le code seg_img_vid.py pour la reconstitution de la vidéo
    C'est le meilleur du moment.
    Il a été réalisé par AGLIKPO Dounicia au CAP le 24/10/2024 à 20h31.
"""


import numpy as np
from PIL import Image
import os

# Paramètres de l'image
image_size = 128  # Taille de l'image 128x128
block_size = 4  # Taille des blocs 4x4
num_pixels_per_image = (image_size // block_size) ** 2  # 1024 pixels compressés par image
couleur_grise = 128  # Couleur des pixels manquants

# Lecture du fichier Opti_compressed_output.txt
with open('Opti_compressed_output.txt', 'r') as f:
    lines = f.readlines()

# Nombre total de pixels dans le fichier
total_pixels = len(lines)

# Nombre total d'images dans le fichier (on ne considère que les images complètes)
num_images = total_pixels // num_pixels_per_image

if total_pixels % num_pixels_per_image != 0:
    num_images += 1    
    #print(f"{num_images} a reconstituer")

# Création du dossier de sortie
output_dir = 'img_rec'
os.makedirs(output_dir, exist_ok=True)

# Reconstitution des images
for image_index in range(num_images):
    # Créer une matrice vide pour l'image
    image_matrix = np.zeros((image_size, image_size), dtype=np.uint8)
    
    # Extraire les pixels compressés pour cette image
    start = image_index * num_pixels_per_image
    end = start + num_pixels_per_image
    pixels_compressed = lines[start:end]
    
    # Si le nombre de pixels est inférieur à 1024, compléter avec des pixels gris
    if len(pixels_compressed) < num_pixels_per_image:
        print(f"Image {image_index + 1} incomplète, complétion avec des pixels gris.")
        pixels_compressed += [f'{couleur_grise:08b}\n'] * (num_pixels_per_image - len(pixels_compressed))

    # Reconstruction de l'image bloc par bloc
    for i, pixel_compressed in enumerate(pixels_compressed):
        byte_value = int(pixel_compressed.strip(), 2)  # Conversion binaire en valeur de pixel
        
        # Calcul de la position du bloc dans l'image
        row = (i // (image_size // block_size)) * block_size
        col = (i % (image_size // block_size)) * block_size
        
        # Remplissage du bloc 4x4 avec la même valeur de pixel
        image_matrix[row:row+block_size, col:col+block_size] = byte_value
    
    # Conversion en image PIL et sauvegarde
    img = Image.fromarray(image_matrix)
    img.save(f"{output_dir}/image_{image_index + 1}.png")

print(f"Toutes les images ont été reconstituées et sauvegardées dans le dossier '{output_dir}'.\n")


# Exécuter le script pour reconstruire la vidéo
with open('C:\\Users\\AGLIKPO Dounicia\\Documents\\Video\\Methode_1\\Recoie\\seg_img_vid.py', 'r') as f:
    code = f.read()
    exec(code)

























"""
Le code-ci fait pareil mais ça ne prend pas en compte les pixels restants.

import numpy as np
from PIL import Image
import cv2
import os

# Paramètres de l'image
image_size = 128  # Taille de l'image 128x128
block_size = 4  # Taille des blocs 4x4
num_pixels_per_image = (image_size // block_size) ** 2  # 1024 pixels compressés par image

# Lecture du fichier Opti_compressed_output.txt
with open('Opti_compressed_output.txt', 'r') as f:
    lines = f.readlines()

# Nombre total d'images dans le fichier
total_pixels = len(lines)
num_images = total_pixels // num_pixels_per_image

# Création du dossier de sortie
output_dir = 'reconstituted_images'
os.makedirs(output_dir, exist_ok=True)

# Reconstitution des images
for image_index in range(num_images):
    # Créer une matrice vide pour l'image
    image_matrix = np.zeros((image_size, image_size), dtype=np.uint8)
    
    # Extraire les 1024 pixels compressés pour cette image
    start = image_index * num_pixels_per_image
    end = start + num_pixels_per_image
    pixels_compressed = lines[start:end]
    
    # Reconstruction de l'image bloc par bloc
    for i, pixel_compressed in enumerate(pixels_compressed):
        byte_value = int(pixel_compressed.strip(), 2)  # Conversion binaire en valeur de pixel
        
        # Calcul de la position du bloc dans l'image
        row = (i // (image_size // block_size)) * block_size
        col = (i % (image_size // block_size)) * block_size
        
        # Remplissage du bloc 4x4 avec la même valeur de pixel
        image_matrix[row:row+block_size, col:col+block_size] = byte_value
    
    # Conversion en image PIL et sauvegarde
    img = Image.fromarray(image_matrix)
    img.save(f"{output_dir}/image_{image_index + 1}.png")

print(f"Toutes les images ont été reconstituées et sauvegardées dans le dossier '{output_dir}'.\n")

if total_pixels % num_pixels_per_image != 0:
    print(f"Attention : '{total_pixels % num_pixels_per_image }' pixels ont été perdus ou des erreurs de réception sont survenues.")"""

