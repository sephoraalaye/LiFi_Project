"""
    Recois les pixels compressé + répéttions qu'il stocke dans des fichirs 'received_image_....txt'.
    Ces fichirs sont retranscrites sans répétitions dans 'Opti_compressed_output_1.txt' pour usage 
        ultérieur par le code python 'pixel_compress_img.py' save sous: 
        'C:\\Users\\AGLIKPO Dounicia\\Documents\\Video\\Methode_1\\Recoie\\pixel_compress_img.py'.
     Il a été réalisé par AGLIKPO Dounicia au CAP le 24/10/2024 à 20h31.
        
    """

import time
import serial
from datetime import datetime

# Configuration de la connexion série
arduino = serial.Serial('COM11', 9600)  # Remplace 'COM11' par le port série utilisé

# Informations sur les images (nombre d'octets à recevoir pour chaque image)
image_sizes = [50, 73, 50, 58]  # Tailles des images en octets
current_image_index = 0  # Index de l'image actuelle
bytes_received = 0  # Octets reçus pour l'image actuelle

receiving_message = False  # Indicateur pour savoir si on reçoit une image
current_bits = ""  # Stockage temporaire des bits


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
#laser_threshold = ambient_light_level - 40      # POUR LA PHOTODIODE
laser_threshold = ambient_light_level + 50      # POUR LA PHOTORESISTANCE

# Fonction de réception pour une seule image
def receive_image(image_size):
    global bytes_received, receiving_message, current_bits
    
    with open(f'received_image_{current_image_index}.txt', 'w') as received_file:
        while bytes_received < image_size:
            try:
                # Lire l'état actuel de la photorésistance
                light_level = int(arduino.readline().decode().strip())
                is_laser_on = light_level < laser_threshold  # POUR LA PHOTORESISTANCE
                #is_laser_on = light_level >= laser_threshold  # POUR LA PHOTOdiode
                
                # Ajouter le bit correspondant à l'état du laser
                current_bit = '1' if is_laser_on else '0'
                current_bits += current_bit

                # Vérification de la séquence de synchronisation
                if not receiving_message:
                    if current_bits.endswith("010"):  # Séquence de début
                        receiving_message = True
                        current_bits = ""  # Réinitialiser après la synchronisation
                        print(f"Synchronisation perfect..........")

                elif receiving_message:
                    if len(current_bits) >= 16:  # Attendre 16 bits pour valeur + répétition
                        byte_value = current_bits[:8]  # Les 8 premiers bits pour la valeur
                        byte_repeat = current_bits[8:16]  # Les 8 bits suivants pour la répétition
                        current_bits = current_bits[16:]  # Supprimer les 16 bits lus

                        # Écrire l'octet compressé et sa répétition dans le fichier
                        received_file.write(f"{byte_value} {byte_repeat}\n")
                        bytes_received += 1
                        print(f"Octet reçu {bytes_received}/{image_size}: {byte_value} {byte_repeat}")

                        # Après chaque bloc de 25 octets, faire une pause de 2 secondes
                        if bytes_received % 5 == 0:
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



# Boucle pour recevoir toutes les images
for image_size in image_sizes:
    bytes_received = 0
    receiving_message = False
    current_bits = ""
    
    print(f"Réception de l'image {current_image_index + 1}...")
    receive_image(image_size)
    print(f"Image {current_image_index + 1} reçue...pause 4 secondes")
    
    current_image_index += 1
    # Pause de 4 secondes apres reception de chaque image
    arduino.close()  # Fermer la connexion pour forcer un reset
    time.sleep(4)  # Pause de 4 secondes
    arduino.open()  # Rouvrir la connexion série
    print("Réinitialisation de l'Arduino.")

# Créer le fichier de sortie final avec tous les octets dans l'ordre
with open('Opti_compressed_output_1.txt', 'w') as output_file:
    for image_index in range(len(image_sizes)):
        with open(f'received_image_{image_index}.txt', 'r') as received_file:
            for line in received_file:
                byte_value, byte_repeat = line.strip().split()
                # Répéter la valeur compressée selon le nombre de répétitions
                count = int(byte_repeat, 2)  # Convertir la répétition binaire en entier
                for _ in range(count):
                    output_file.write(f"{byte_value}\n")  # Écrire la valeur compressée

print("Toutes les images ont été reçues et enregistrées.")

# Exécuter le script pour reconstruire les images
with open('C:\\Users\\AGLIKPO Dounicia\\Documents\\Video\\Methode_1\\Recoie\\pixel_compress_img.py', 'r') as f:
    code = f.read()
    exec(code)

