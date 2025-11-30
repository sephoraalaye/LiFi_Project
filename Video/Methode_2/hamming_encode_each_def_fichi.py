import numpy as np
from PIL import Image
import serial
import time
import os


def hamming_encode(data_bits):
    # data_bits : une chaîne de 4 bits
    d1, d2, d3, d4 = [int(bit) for bit in data_bits]

    # Calcul des bits de parité
    p1 = (d1 + d2 + d4) % 2  # Parité pour bits d1, d2, d4
    p2 = (d1 + d3 + d4) % 2  # Parité pour bits d1, d3, d4
    p3 = (d2 + d3 + d4) % 2  # Parité pour bits d2, d3, d4

    # Construction du code Hamming
    # bits : p1 p2 d1 p3 d2 d3 d4
    return f"{p1}{p2}{d1}{p3}{d2}{d3}{d4}"

# Dossier contenant les fichiers def_fichi
image_folder = 'extracted_images'

# Créer un nouveau fichier pour les données codées avec Hamming
for image_file in os.listdir(image_folder):
    if image_file.endswith('.txt') and 'def_fichi_' in image_file:
        input_file_path = os.path.join(image_folder, image_file)
        output_file_path = os.path.join(image_folder, f"hamming_{image_file}")

        with open(input_file_path, 'r') as f_in, open(output_file_path, 'w') as f_out:
            for line in f_in:
                value_binary, count_binary = line.strip().split()

                # Découper en blocs de 4 bits (si possible)
                for i in range(0, len(value_binary), 4):
                    data_bits = value_binary[i:i+4].ljust(4, '0')  # Compléter avec des zéros si nécessaire
                    hamming_code = hamming_encode(data_bits)
                    f_out.write(f"{hamming_code} {count_binary}\n")

        print(f"Fichier Hamming {output_file_path} créé pour {image_file}.")
