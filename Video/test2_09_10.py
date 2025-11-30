import numpy as np
from PIL import Image
import serial
import time
from datetime import datetime

# Configurer la connexion série
arduino = serial.Serial('COM14', 9600)  # Remplace 'COM14' par le port correct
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

# Charger l'image et la convertir en niveaux de gris
image = Image.open('C:\\Users\\AGLIKPO Dounicia\\Documents\\Image complete_emis\\Emis\\y2.png').convert('L')  
#image = Image.open('C:\\Users\\AGLIKPO Dounicia\\compress_image.png').convert('L') 
image_matrix = np.array(image)

# Paramètres pour la taille des blocs
block_size = 4  # Taille du bloc 4x4

# Taille de l'image
height, width = image_matrix.shape

# Initialisation de la matrice compressée
compressed_matrix = np.zeros((height // block_size, width // block_size))

# Compression par blocs et gestion des répétitions
with open('compressed_data.txt', 'w') as f:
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

    # Sauvegarder les répétitions
    for value, count in repeat_data:
        f.write(f"{value} {count}\n")


"""# Transmission du nombre de groupes de pixels en binaire
num_groups = len(repeat_data)
num_groups_binary = format(num_groups, '08b')

# Envoyer le nombre total de groupes de pixels en binaire
for bit in num_groups_binary:
    arduino.write(bit.encode())
    time.sleep(0.45)
print(f"Nombre total de groupes de pixels (en binaire): {int(num_groups_binary,2)}")"""



# Transmission de la séquence de début
send_sequence(start_sequence)

# Transmission des données compressées avec répétitions
with open('binary_compressed_data.txt','w') as f_binary:
    with open('compressed_data.txt', 'r') as f_compressed:
        bytes_sent = 0
        for line in f_compressed:
            value, count = line.strip().split()
            value_binary = format(int(value), '08b')
            
            count = int(count)

            # Si le nombre de répétitions dépasse 255, on envoie par blocs de 255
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
                f_binary.write(f"{value_binary} {count_binary} ")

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
                f_binary.write(f"{value_binary} {count_binary} ")

                bytes_sent += 1

            # Pause après chaque 20 octets
            if bytes_sent % 25 == 0:
                print(f"Pause après avoir envoyé {bytes_sent} octets.")
                time.sleep(2)
            
            """
            count_binary = format(int(count), '08b')

            # Envoyer la valeur compressée
            for bit in value_binary:
                arduino.write(bit.encode())
                time.sleep(0.45)
            print(f"Pixel {bytes_sent + 1}: {value_binary}")

            # Envoyer le nombre de répétitions
            for bit in count_binary:
                arduino.write(bit.encode())
                time.sleep(0.45)
            f_binary.write(f"{value_binary} {count_binary} ")
            print(f"Repetition: {count_binary}")

            bytes_sent += 1

            # Pause après chaque 20 octets
            if bytes_sent % 20 == 0:
                print(f"Pause après avoir envoyé {bytes_sent} octets.")
                time.sleep(2)
                """

# Transmission de la séquence de fin
send_sequence(end_sequence)

# Fermer la connexion série
arduino.close()

# Reconstruction de l'image compressée à partir des données reçues
reconstructed_matrix = np.zeros_like(compressed_matrix)

with open('compressed_data.txt', 'r') as f:
    index = 0
    for line in f:
        value, count = line.strip().split()
        value = int(value)
        count = int(count)

        for _ in range(count):
            if index < len(compressed_flat):
                i = index // (width // block_size)
                j = index % (width // block_size)
                reconstructed_matrix[i, j] = value
                index += 1

# Reconstruction complète de l'image
reconstructed_image = np.zeros((height, width))

for i in range(compressed_matrix.shape[0]):
    for j in range(compressed_matrix.shape[1]):
        block_value = reconstructed_matrix[i, j]
        reconstructed_image[i*block_size:(i+1)*block_size, j*block_size:(j+1)*block_size] = block_value

# Sauvegarder l'image reconstituée
Image.fromarray(reconstructed_image.astype(np.uint8)).save('reconstructed_image.png')
