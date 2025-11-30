import cv2
import os

# Chemin vers la vidéo
video_path = 'C:\\Users\\AGLIKPO Dounicia\\Documents\\Video\\spirit_lead_me.mp4'
# Dossier pour enregistrer les images
output_folder = 'extracted_images'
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
    frame_path = os.path.join(output_folder, f'frame_{frame_count:04d}.png')
    cv2.imwrite(frame_path, frame)
    
    # Lire l'image pour la binariser
    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    _, binary_frame = cv2.threshold(gray_frame, 127, 255, cv2.THRESH_BINARY)
    
    # Sauvegarder l'image binarisée (facultatif)
    binary_image_path = os.path.join(output_folder, f'binary_frame_{frame_count:04d}.png')
    cv2.imwrite(binary_image_path, binary_frame)

    # Ici, vous pouvez ajouter le code d'envoi via FSO après la binarisation
    # envoyer_image(binary_frame)  # Pseudocode, remplacer par votre fonction d'envoi FSO

    frame_count += 1

cap.release()
print(f'{frame_count} images extraites et binarisées.')
sr