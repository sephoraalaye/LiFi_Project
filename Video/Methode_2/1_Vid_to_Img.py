"""
    Ce code a été réalisé par Dounicia AGLIKPO 
        au CAP le 24/10/2024.
    Il permet de segmenter en images une video de manière 
        manuelle (càd que je peux indiquer le nombre d'imaages à 
        extraire par seconde: ce qui est fait ici c'est 1 img/sec).
    Les images sont enrégistrées dans le dossier "video_frames".
    Il fonctionne correctement, c'est le best en sa matière.
"""
    
    
import cv2
import os

def video_to_images(video_path, output_folder, images_per_second):
    # Créer le dossier de sortie s'il n'existe pas
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    # Charger la vidéo
    cap = cv2.VideoCapture(video_path)

    # Obtenir les informations de la vidéo
    fps = int(cap.get(cv2.CAP_PROP_FPS))  # Frame rate (images par seconde)
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))  # Nombre total de frames
    duration = total_frames / fps  # Durée de la vidéo en secondes

    print(f"FPS de la vidéo : {fps}")
    print(f"Nombre total de frames : {total_frames}")
    print(f"Durée de la vidéo : {duration:.2f} secondes")

    frame_interval = int(fps / images_per_second)  # Intervalle de frames entre chaque image extraite

    frame_count = 0
    image_count = 0

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        # Extraire l'image à intervalles réguliers
        if frame_count % frame_interval == 0:
            image_filename = os.path.join(output_folder, f"frame_{image_count:04d}.png")
            cv2.imwrite(image_filename, frame)
            print(f"Image enregistrée : {image_filename}")
            image_count += 1

        frame_count += 1

    cap.release()
    print(f"Extraction terminée, {image_count} images sauvegardées dans le dossier {output_folder}")

# Chemin de la vidéo d'entrée
video_path = "C:\\Users\\AGLIKPO Dounicia\\Documents\\Video\\ma_video.mp4"

# Dossier de sortie pour enregistrer les images
output_folder = "Video_frames"

# Nombre d'images à extraire par seconde
images_per_second = 1  # Par exemple, 2 images par seconde

# Appel de la fonction pour extraire les images
video_to_images(video_path, output_folder, images_per_second)



# Exécuter le script pour reconstruire la vidéo
with open('C:\\Users\\AGLIKPO Dounicia\\Documents\\Video\\Methode_1\\Envoie\\envoie_video_1.py', 'r') as f:
    code = f.read()
    exec(code)




"""
    Ce code a été réalisé par Dounicia AGLIKPO 
        au CAP le 24/10/2024.
    Il permet de segmenter en images une video de manière 
        automatique.
    Les images sont enrégistrées dans le dossier "extracted_images_auto".
    Il fonctionne correctement, c'est le best en sa matière.
"""

"""import cv2
import os

# Chemin vers la vidéo
video_path = 'C:\\Users\\AGLIKPO Dounicia\\Documents\\Video\\ma_video.mp4'
# Dossier pour enregistrer les images
output_folder = 'extracted_images_auto'

# Créer le dossier si n'existe pas
os.makedirs(output_folder, exist_ok=True)

# Lire la vidéo
cap = cv2.VideoCapture(video_path)
frame_count = 0

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break
    # Enregistrer l'image
    cv2.imwrite(os.path.join(output_folder, f'frame_{frame_count:04d}.png'), frame)
    frame_count += 1

cap.release()
print(f'{frame_count} images extraites.') """



