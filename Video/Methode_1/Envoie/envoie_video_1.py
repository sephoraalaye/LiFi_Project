import numpy as np
from PIL import Image
import serial
import time
import os

# Configurer la connexion série
arduino = serial.Serial('COM14', 9600)  # Remplace 'COM14' par le port correct
time.sleep(5)  # Attendre que la connexion se stabilise

start_sequence = "010"  # Séquence de début
end_sequence = "111"    # Séquence de fin

# Fonction pour envoyer une séquence de bits
def send_sequence(sequence):
    for bit in sequence:
        arduino.write(bit.encode())
        print(f"Sequence: {bit}")
        time.sleep(0.45)  # Délai entre l'envoi de chaque bit

# Dossier contenant les images compressées
image_folder = "Video_frames"



# Paramètres pour la taille des blocs
block_size = 4  # Taille du bloc 4x4


# Ouvrir le fichier de vérification pour écrire
with open('verification_data.txt', 'w') as f_verification:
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

            # Gérer les répétitions et envoyer les données
          
            i = 0
            while i < len(compressed_flat):
                current_value = compressed_flat[i] 
                count = 1
                while (i + 1) < len(compressed_flat) and compressed_flat[i + 1] == current_value:
                    count += 1
                    i += 1
                repeat_data.append((int(current_value), count))
                i += 1

            # Sauter deux lignes pour espacer la lecture
           # f_verification.write(f"{image_file} \n")
            
            # Écrire les données de vérification
            for value, count in repeat_data:
                f_verification.write(f"{value} {count}\n")
            
            # Transmission de la séquence de début
            send_sequence(start_sequence)
            bytes_sent = 0
            # Transmission des données compressées avec répétitions
            for value, count in repeat_data:
                value_binary = format(int(value), '08b')

                # Si le nombre de répétitions dépasse 255, envoyer en blocs de 255
                while count > 255:
                    # Envoyer la valeur compressée
                    for bit in value_binary:
                        arduino.write(bit.encode())
                        time.sleep(0.45)
                    print(f"Pixel {bytes_sent + 1}: {value_binary}")

                    # Envoyer la répétition maximale (255)
                    count_binary = format(255, '08b')
                    for bit in count_binary:
                        arduino.write(bit.encode())
                        time.sleep(0.45)
                    print(f"Repetition: {count_binary}")

                    count -= 255
                    bytes_sent += 1

                # Envoyer la répétition restante
                if count > 0:
                    count_binary = format(count, '08b')
                    for bit in value_binary:
                        arduino.write(bit.encode())
                        time.sleep(0.45)
                    print(f"Pixel {bytes_sent + 1}: {value_binary}")

                    for bit in count_binary:
                        arduino.write(bit.encode())
                        time.sleep(0.45)
                    print(f"Repetition: {count_binary}")

                    bytes_sent += 1

                # Pause après chaque 20 octets
                if bytes_sent % 20 == 0:
                    print(f"Pause après avoir envoyé {bytes_sent} octets.")
                    #time.sleep(2)

            # Transmission de la séquence de fin
            send_sequence(end_sequence)

            print(f"Image {image_file} envoyée.\n")
        
    # Repos entre images  
    print(f"Repos entre images...5 sec") 
   # time.sleep(5)   
            

# Créer le fichier de sortie avec les octets dans l'ordre
with open('verification_compressed_output.txt', 'w') as output_file:
    with open('verification_data.txt', 'r') as received_file:
        for line in received_file:
            byte_value, byte_repeat = line.strip().split()
            # Répéter la valeur compressée selon le nombre de répétitions
            #count = int(byte_repeat, 2)  # Convertir la répétition binaire en entier
            for _ in range(int(byte_repeat)):
                output_file.write(f"{format(byte_value, '08b')}\n")  # Écrire la valeur compressée
                






























































"""import cv2
import os
import numpy as np
from PIL import Image
import serial
import time
from datetime import datetime

# Configurer la connexion série
arduino = serial.Serial('COM11', 9600)  # Remplace 'COM14' par le port correct
time.sleep(5)  # Attendre que la connexion se stabilise

start_sequence = "010"  # Séquence de début
end_sequence = "111"    # Séquence de fin

# Fonction pour envoyer une séquence de bits
def send_sequence(sequence):
    for bit in sequence:
        arduino.write(bit.encode())
        current_time = datetime.now().strftime('%H:%M:%S.%f')[:-3]
        print(f"Sequence: {bit} à {current_time}")  # Afficher chaque bit envoyé
        time.sleep(0.45)  # Délai entre l'envoi de chaque bit

# Chemin vers la vidéo
#video_path = 'C:\\Users\\AGLIKPO Dounicia\\Documents\\Video\\spirit_lead_me.mp4'
video_path = 'C:\\Users\\AGLIKPO Dounicia\\Documents\\Video\\ma_video.mp4'
# Dossier pour enregistrer les images et les frames compressées
output_folder = 'extracted_images'
compressed_folder = 'compressed_frames'
os.makedirs(output_folder, exist_ok=True)
os.makedirs(compressed_folder, exist_ok=True)


# Lire la vidéo
cap = cv2.VideoCapture(video_path)
frame_count = 0

# Paramètres pour la taille des blocs
block_size = 4  # Taille du bloc 4x4

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    # Enregistrer l'image
    frame_path = os.path.join(output_folder, f'frame_{frame_count:04d}.png')
    cv2.imwrite(frame_path, frame)

    # Charger l'image extraite et la convertir en niveaux de gris
    image = Image.open(frame_path).convert('L')
    
    # Redimensionner si nécessaire
    image = image.resize((128, 128))  # Ajuste la taille selon tes besoins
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

    # Gestion des répétitions sur la matrice compressée
    compressed_flat = compressed_matrix.flatten()
    i = 0
    while i < len(compressed_flat):
        current_value = compressed_flat[i]
        count = 1
        while (i + 1) < len(compressed_flat) and compressed_flat[i + 1] == current_value:
            count += 1
            i += 1
        repeat_data.append((int(current_value), count))
        i += 1
     
    # Enregistrer la matrice compressée et les répétitions dans un fichier texte
    compressed_file_path = os.path.join(compressed_folder, f'compressed_frame_{frame_count:04d}.txt')
    with open(compressed_file_path, 'w') as f_compressed:
        for value, count in repeat_data:
            f_compressed.write(f"{value} {count}\n")
    print(f"Frame {frame_count} compressée et répétitions enregistrées sous {compressed_file_path}.")
       
    
    # Transmission de la séquence de début
    send_sequence(start_sequence)

    # Transmission des données compressées avec répétitions
    bytes_sent = 0
    for value, count in repeat_data:
        value_binary = format(int(value), '08b')
        while count > 255:
            # Envoyer la valeur compressée
            for bit in value_binary:
                arduino.write(bit.encode())
                time.sleep(0.45)
            print(f"Pixel {bytes_sent + 1}: {value_binary}")

            # Envoyer la répétition maximale (255)
            count_binary = format(255, '08b')
            for bit in count_binary:
                arduino.write(bit.encode())
                time.sleep(0.45)
            print(f"Repetition: {count_binary}")

            count -= 255
            bytes_sent += 1

        # Envoyer la répétition restante
        if count > 0:
            count_binary = format(count, '08b')
            for bit in value_binary:
                arduino.write(bit.encode())
                time.sleep(0.45)
            print(f"Pixel {bytes_sent + 1}: {value_binary}")

            for bit in count_binary:
                arduino.write(bit.encode())
                time.sleep(0.45)
            print(f"Repetition: {count_binary}")

            bytes_sent += 1

        # Pause après chaque 10 octets pour éviter la surcharge
        if bytes_sent % 10 == 0:
            print(f"Pause après avoir envoyé {bytes_sent} octets.")
            time.sleep(2)

    # Transmission de la séquence de fin (facultatif)
    send_sequence(end_sequence)

    frame_count += 1

cap.release()
print(f'{frame_count} images extraites, compressées et envoyées.')
"""