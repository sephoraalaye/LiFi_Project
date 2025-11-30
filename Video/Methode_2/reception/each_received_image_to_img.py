"""_summary_
    Ce code a été pensé pour limité les dégats en matière d'erreur.
    Au lieu de stocker les répétitions des pixels compressés dans le 
        fichier 'Opti_compressed_output.txt' comme fait précédemment 
        avec le code 'recois.py' de la méthode 1: nous faisons individuel
        -lement pour chaque fichier ''received_image_{image_index}.txt' générer
        le code 'recois_video.py'. Cette opération est enrégistrée dans chaque
        fichier 'full_received_compress_image_{image_index}.txt' que nous utilisons 
        pour décompresser et regénérer les images enregistrer dans le dossier 'img_rec'
    Dans la dernière partie nous appelons à exécution le code python 'seg_img_vid.py' 
        qui se charge de reconstituer la vidéo.
    Il marche très bien,c'est le 
    Ce code a été réalisé par AGLIKPO Dounicia au CAP le 31/10/2024 à 15h23.  
    """

import numpy as np
from PIL import Image
import os

# Paramètres de l'image
image_size = 64  # Taille de l'image 128x128
block_size = 4  # Taille des blocs 4x4
num_pixels_per_image = (image_size // block_size) ** 2  # 1024 pixels compressés par image
couleur_grise = 64   # Couleur des pixels manquants

# Dossier de sortie pour les images reconstruites
output_dir = 'vie_img_rec1_75'
os.makedirs(output_dir, exist_ok=True)

# Reconstitution des images à partir des fichiers received_image_{index}.txt
image_index = 0
while True:
    # Chemin pour chaque fichier reçu
    received_file_path = f'received_image_1_75metre{image_index}.txt'
    
    # Vérifier l'existence du fichier received_image_{index}.txt
    if not os.path.exists(received_file_path):
        print(f"Le fichier {received_file_path} n'existe pas. Arrêt de la reconstitution.")
        break
    
    # Lire les pixels compressés et leurs répétitions depuis le fichier
    with open(received_file_path, 'r') as received_file:
        pixels_with_repetitions = received_file.readlines()
    
    # Créer le fichier complet avec les répétitions appliquées
    full_received_path = f'full_received_compress_image_1_75metre{image_index}.txt'
    with open(full_received_path, 'w') as full_file:
        for line in pixels_with_repetitions:
            byte_value, byte_repeat = line.strip().split()
            repeat_count = int(byte_repeat, 2)  # Convertir la répétition en entier
            full_file.write((f"{byte_value}\n") * repeat_count)  # Écrire chaque valeur répétée

    # Lecture des pixels du fichier full_received_compress_image pour reconstruire l'image
    with open(full_received_path, 'r') as full_file:
        pixels_compressed = full_file.readlines()

    # Compléter avec des pixels gris si le nombre est insuffisant
    if len(pixels_compressed) < num_pixels_per_image:
        print(f"Image {image_index} incomplète, ajout de pixels gris pour compléter.")
        pixels_compressed += [f'{couleur_grise:08b}\n'] * (num_pixels_per_image - len(pixels_compressed))

    # Reconstitution de l'image bloc par bloc
    image_matrix = np.zeros((image_size, image_size), dtype=np.uint8)
    for i, pixel_compressed in enumerate(pixels_compressed[:num_pixels_per_image]):
        byte_value = int(pixel_compressed.strip(), 2)  # Conversion binaire en valeur de pixel
        
        # Calcul de la position du bloc dans l'image
        row = (i // (image_size // block_size)) * block_size
        col = (i % (image_size // block_size)) * block_size
        
        # Remplissage du bloc 4x4 avec la même valeur de pixel
        image_matrix[row:row+block_size, col:col+block_size] = byte_value

    # Conversion en image PIL et sauvegarde
    img = Image.fromarray(image_matrix)
    img.save(f"{output_dir}/image_{image_index}.png")
    print(f"Image {image_index} reconstituée et sauvegardée dans {output_dir}.")

    # Passer à l'image suivante
    image_index += 1

print(f"Toutes les images ont été reconstituées et sauvegardées dans le dossier '{output_dir}'.\n")


# Envoie par le canal de transmission les informations de chaque def_fichi
with open('C:\\Users\\AGLIKPO Dounicia\\Documents\\Video\\Methode_2\\reception\\seg_img_vid.py', 'r') as f:
    code = f.read()
    exec(code)
