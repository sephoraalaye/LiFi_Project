"""
    C'est un code une partition de 'envoie_video_1.py'.
    Dans code je charge; compresse et compte les répétitions du fichier compressé de chaque
        image du dossier image segmentée ('extracted_images') de la vidéo que je sauvegarde 
        dans les fichier 'def_fichi_y1.png.txt' et etc en fonction du nom de l'image du dossier.
        
    Les fichier def_fichi_y... sont aussi sauvegarder dans 'extracted_images' pour usage ultérieur
        par le code python 'send_each_def_fichi.py' enregistrer sous: 
        C:\\Users\\AGLIKPO Dounicia\\Documents\\Video\\Methode_2\\send_each_def_fichi..py'.
        
    Le code a été réalisé par Dounicia AGLIKPO au CAP le 30/10/2024 à 18h26.
    Il fonctionne correctement et bien.
    
    Il pourrait être sujet de modification/complétition dans l'optique d'insérer un correcteur d'erreur 
        selon la méthode dans les fichiers def_fichi_...avant envoie.
"""

import numpy as np
from PIL import Image
import os

# Dossier contenant les images compressées
image_folder = 'extracted_images'
#image_folder = 'some_images'

# Paramètres pour la taille des blocs
block_size = 4  # Taille du bloc 4x4

# Parcourir chaque image dans le dossier
for image_file in os.listdir(image_folder):
    if image_file.endswith('.png'):
        # Charger l'image et la convertir en niveaux de gris
        image_path = os.path.join(image_folder, image_file)
        image = Image.open(image_path).convert('L')  
        image_matrix = np.array(image)

        # Taille de l'image
        height, width = image_matrix.shape

        # Initialisation de la matrice compressée
        compressed_matrix = np.zeros((height // block_size, width // block_size))

        # Compression par blocs et gestion des répétitions
        repeat_data = []
        for i in range(0, height, block_size):
            for j in range(0, width, block_size):
                block = image_matrix[i:i+block_size, j:j+block_size]
                block_average = np.mean(block)  # Calcul de la moyenne du bloc
                compressed_matrix[i // block_size, j // block_size] = block_average

        compressed_flat = compressed_matrix.flatten()

        # Gérer les répétitions et les limiter à 255
        i = 0
        while i < len(compressed_flat):
            current_value = compressed_flat[i] 
            count = 1
            while (i + 1) < len(compressed_flat) and compressed_flat[i + 1] == current_value:
                count += 1
                i += 1
            repeat_data.append((int(current_value), count))
            i += 1

        # Créer le fichier définitif pour l'image actuelle
        #output_file = f"def_fichi_{image_file}.txt"
        output_file = os.path.join(image_folder, f"def_fichi_{image_file}.txt")
        with open(output_file, 'w') as f_definitive:
            for value, count in repeat_data:
                # Diviser en blocs de répétition de 255 maximum
                while count > 255:
                    value_binary = format(value, '08b')   # Convertir la valeur en binaire (8 bits)
                    count_binary = format(255, '08b')     # Répétition max en binaire (8 bits)
                    f_definitive.write(f"{value_binary} {count_binary}\n")
                    count -= 255

                # Écrire la dernière portion de répétitions
                if count > 0:
                    value_binary = format(value, '08b')
                    count_binary = format(count, '08b')
                    f_definitive.write(f"{value_binary} {count_binary}\n")

        print(f"Fichier {output_file} créé pour l'image {image_file}.")

"""
# Envoie par le canal de transmission les informations de chaque def_fichi
with open('C:\\Users\\AGLIKPO Dounicia\\Documents\\Video\\Methode_2\\send_each_def_fichi.py', 'r') as f:
    code = f.read()
    exec(code)"""
