import time
import serial
from datetime import datetime
import numpy as np
from PIL import Image


# Variables de suivi
current_bits = ""
bytes_received = 0
total_bytes_to_receive = 70  # Adapte selon la taille de la matrice compressée
receiving_message = False

# Configuration de la connexion série
arduino = serial.Serial('COM11', 9600)  # Remplace 'COM11' par le port série utilisé

# Temps de calibration (en secondes)
calibration_time = 4
print("Calibration de la lumière ambiante...")

# Mesurer la lumière ambiante pendant 4 secondes
start_time = time.time()
ambient_light_level = 0
samples = 0

while time.time() - start_time < calibration_time:
    light_level = int(arduino.readline().decode().strip())
    ambient_light_level += light_level
    samples += 1

# Calculer la moyenne de la lumière ambiante
ambient_light_level /= samples
print(f"Lumière ambiante mesurée: {ambient_light_level}")

# Seuil pour détecter le laser
#laser_threshold = ambient_light_level - 40  # POUR LA PHOTODIODE
laser_threshold = ambient_light_level + 50  # POUR LA PHOTORESISTANCE

# Ouvrir ou créer un fichier pour stocker les bits reçus
with open('received_compressed_data.txt', 'w') as received_file:
    while bytes_received < total_bytes_to_receive:
        try:
            # Lire l'état actuel de la photorésistance
            light_level = int(arduino.readline().decode().strip())
            #is_laser_on = light_level >= laser_threshold  # POUR LA PHOTODIODE
            is_laser_on = light_level < laser_threshold  # POUR LA PHOTORESISTANCE
            
            # Ajouter le bit correspondant à l'état du laser
            current_bit = '1' if is_laser_on else '0'
            current_time = datetime.now().strftime('%H:%M:%S.%f')[:-3]
            current_bits += current_bit

            # Vérification de la séquence de synchronisation
            if not receiving_message:
                if current_bits.endswith("010"):  # Séquence de début
                    start_time = time.time()
                    receiving_message = True
                    print("Synchronisation établie...")
                    current_bits = ""  # Réinitialiser après la synchronisation

            elif receiving_message:
                if len(current_bits) >= 16:  # Attendre 16 bits pour valeur + répétition
                    byte_value = current_bits[:8]  # Les 8 premiers bits pour la valeur
                    byte_repeat = current_bits[8:16]  # Les 8 bits suivants pour la répétition
                    current_bits = current_bits[16:]  # Supprimer les 16 bits lus
                    
                    # Écrire l'octet compressé et sa répétition dans le fichier
                    received_file.write(f"{byte_value} {byte_repeat}\n")
                    bytes_received += 1
                    print(f"Octet reçu {bytes_received}: {byte_value} {byte_repeat} à {current_time}")

                    # Après chaque bloc de 25 octets, faire une pause de 2 secondes
                    if bytes_received % 30 == 0:
                        print(f"Pause après {bytes_received} octets.")
                        arduino.close()  # Fermer la connexion pour forcer un reset
                        time.sleep(1.68)  # Pause de 2 secondes
                        arduino.open()  # Rouvrir la connexion série
                        print("Réinitialisation de l'Arduino.")

        except ValueError:
            continue
        except KeyboardInterrupt:
            print("Interruption du programme.")
            break

end_time = time.time()
print(f"Réception terminée : {bytes_received} octets reçus.")
print(f"Durée : {end_time - start_time} secondes.")

# Créer le fichier de sortie avec les octets dans l'ordre
with open('Opti_compressed_output.txt', 'w') as output_file:
    with open('received_compressed_data.txt', 'r') as received_file:
        for line in received_file:
            byte_value, byte_repeat = line.strip().split()
            # Répéter la valeur compressée selon le nombre de répétitions
            count = int(byte_repeat, 2)  # Convertir la répétition binaire en entier
            for _ in range(count):
                output_file.write(f"{byte_value}\n")  # Écrire la valeur compressée

""" ETAPE 2"""

# Paramètres pour la taille des blocs (utilisés lors de la compression)
block_size = 4  # Taille des blocs 4x4

# Dimensions de l'image compressée
height, width = 128, 128  # Remplace par les dimensions de ton image d'origine

# Matrice compressée initialisée (ce sera une image plus petite)
compressed_matrix = np.zeros((height // block_size, width // block_size))

# Lire les données compressées à partir du fichier Opti_compressed_output.txt
with open('Opti_compressed_output.txt', 'r') as f:
    index = 0
    for line in f:
        # Chaque ligne contient un pixel en binaire
        binary_value = line.strip()
        value = int(binary_value, 2)  # Convertir en entier
        i = index // (width // block_size)
        j = index % (width // block_size)
        compressed_matrix[i, j] = value
        index += 1

# Initialiser la matrice de l'image reconstruite
reconstructed_image = np.zeros((height, width))

# Remplir chaque bloc de l'image reconstruite avec la valeur moyenne du bloc compressé
for i in range(compressed_matrix.shape[0]):
    for j in range(compressed_matrix.shape[1]):
        block_value = compressed_matrix[i, j]
        # Assigner la valeur du bloc à tous les pixels correspondants dans l'image originale
        reconstructed_image[i*block_size:(i+1)*block_size, j*block_size:(j+1)*block_size] = block_value

# Sauvegarder l'image reconstruite
reconstructed_image = reconstructed_image.astype(np.uint8)  # Convertir en entiers 8 bits (0-255)
Image.fromarray(reconstructed_image).save('reconstructed_image.png')

print("Image reconstruite et sauvegardée sous 'reconstructed_image.png'")
