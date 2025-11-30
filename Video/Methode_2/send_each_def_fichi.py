"""
    C'est un code une partition de 'envoie_video_1.py'.
    Il envoie chaque fichier 'def_fichi_y1.png.txt' et etc précédemment sauvegarder par le code
        python 'create_each_def_fichi.py' enregister sous:
        C:\\Users\\AGLIKPO Dounicia\\Documents\\Video\\Methode_2\\create_each_def_fichi.py' de la 
        video à envoyer.
        
    Le code a été réalisé par Dounicia AGLIKPO au CAP le 30/10/2024 à 18h26.
    Il fonctionne correctement et bien.
    
    Ce code à cette étape peut être décodé par le code recois.py sur le PC de Bosco.
"""

import serial
import time
import os

# Configurer la connexion série
arduino = serial.Serial('COM14', 9600)  # Remplacez 'COM14' par le port correct
time.sleep(5)  # Attendre que la connexion se stabilise

# Séquences de début et de fin
start_sequence = "010"
end_sequence = "111"

# Fonction pour envoyer une séquence de bits
def send_sequence(sequence):
    for bit in sequence:
        arduino.write(bit.encode())
        print(f"Sequence: {bit}")
        time.sleep(0.45)  # Délai entre chaque bit

# Transmission des données pour chaque image du dossier
image_folder = 'extracted_images'
for image_file in os.listdir(image_folder):
    if image_file.endswith('.png'):
        # Transmission de la séquence de début
        send_sequence(start_sequence)
        bytes_sent = 0

        # Ouvrir le fichier correspondant à l'image actuelle (déjà compressé et converti en binaire)
        file_path = os.path.join(image_folder, f"def_fichi_{image_file}.txt")  # Exemple de fichier spécifique à l'image
        with open(file_path, 'r') as f_definitive:
            for line in f_definitive:
                value_binary, count_binary = line.strip().split()
                
                # Envoyer chaque bit de la valeur en binaire
                for bit in value_binary:
                    arduino.write(bit.encode())
                    time.sleep(0.45)
                print(f"Pixel {bytes_sent + 1}: {value_binary}")

                # Envoyer chaque bit de la répétition en binaire
                for bit in count_binary:
                    arduino.write(bit.encode())
                    time.sleep(0.45)
                print(f"Répétition envoyée : {count_binary}")

                bytes_sent += 1

                # Pause après chaque 20 octets
                if bytes_sent % 20 == 0:
                    print(f"Pause après avoir envoyé {bytes_sent} octets.")
                    time.sleep(2)

        # Transmission de la séquence de fin
        send_sequence(end_sequence)

        print(f"Image {image_file} envoyée.")

        # Pause de 5 secondes entre chaque image
        print("Repos entre images...5 sec")
        time.sleep(5)
