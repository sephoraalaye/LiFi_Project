"""
    Ce code permet la reconstitution de la vidéo à partir des images reconstruites
        se trouvant dans le dossier "img_rec" avec une transistion de 1 img/secondes.
    La vidéo est enrégistrer sous le nom de "output_video.mp4"
    C'est le meilleur du moment.
    Il a été réalisé par AGLIKPO Dounicia au CAP le 24/10/2024 à 20h23.
"""

import cv2
import os

# Chemin du dossier contenant les images
img_folder = "img_rec"

# Chemin et nom de la vidéo de sortie
output_video = "output_video.mp4"

# Taille fixe de 128x128
frame_size = (128, 128)

# Récupérer la liste des fichiers d'images triée par nom
images = [img for img in os.listdir(img_folder) if img.endswith(".png") or img.endswith(".jpg")]
images.sort()  # Tri par ordre alphabétique

# Lire la première image pour obtenir les dimensions
first_image_path = os.path.join(img_folder, images[0])
frame = cv2.imread(first_image_path)
height, width, layers = frame.shape

# Initialiser l'objet vidéo
#fourcc = cv2.VideoWriter_fourcc(*'XVID')  # Codec vidéo
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
video = cv2.VideoWriter(output_video, fourcc, 1, (width, height))

# Ajouter chaque image à la vidéo
for image in images:
    img_path = os.path.join(img_folder, image)
    frame = cv2.imread(img_path)
    video.write(frame)
    
    # Redimensionner l'image si nécessaire
    frame = cv2.resize(frame, frame_size)
    
    video.write(frame)

# Libérer l'objet vidéo
video.release()

print(f"Vidéo reconstituée et sauvegardée sous le nom {output_video}")

# Lire la vidéo
cap = cv2.VideoCapture('output_video.mp4')

while(cap.isOpened()):
    ret, frame = cap.read()
    if not ret:
        break
    
    # Afficher l'image de la vidéo
    cv2.imshow('Video', frame)
    
    # Quitter si la touche 'q' est pressée
    if cv2.waitKey(1000) & 0xFF == ord('q'):
        break

# Libérer les ressources
cap.release()
cv2.destroyAllWindows()



# Exécuter le script pour reconstruire la vidéo
with open('C:\\Users\\AGLIKPO Dounicia\\Documents\\Video\\Methode_1\\Recoie\\BER.py', 'r') as f:
    code = f.read()
    exec(code)
