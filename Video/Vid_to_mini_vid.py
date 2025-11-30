""" 
#Si tu utilises ceci la vidéo sera découpé juste en une mini vidéo/portion de 5 secondes

from moviepy.video.io.ffmpeg_tools import ffmpeg_extract_subclip
import os

# Définir le chemin de la vidéo et les segments
video_path = 'C:\\Users\\AGLIKPO Dounicia\\Documents\\Video\\spirit_lead_me.mp4'
output_folder = 'segments'
os.makedirs(output_folder, exist_ok=True)

# Découper la vidéo en segments de 5 secondes
duration = 5  # secondes
for start_time in range(0, int(duration), duration):
    end_time = start_time + duration
    output_path = os.path.join(output_folder, f'segment_{start_time}.mp4')
    ffmpeg_extract_subclip(video_path, start_time, end_time, targetname=output_path)
    print(f'Segment {output_path} créé.')
    """


from moviepy.video.io.ffmpeg_tools import ffmpeg_extract_subclip
import os

# Chemin vers la vidéo source
video_path = 'C:\\Users\\AGLIKPO Dounicia\\Documents\\Video\\spirit_lead_me.mp4'
# Dossier de sortie pour les segments
#output_folder = 'C:\\Users\\AGLIKPO Dounicia\\Documents\\Video\\segments'
output_folder = 'segments'


# Créer le dossier de sortie s'il n'existe pas
os.makedirs(output_folder, exist_ok=True)

# Durée totale de la vidéo
duration = 60  # Remplacez par la durée réelle de votre vidéo en secondes

# Durée de chaque segment
segment_duration = 10  # Durée de chaque segment en secondes

# Calculer le nombre de segments
num_segments = int(duration / segment_duration) + (1 if duration % segment_duration > 0 else 0)

# Extraire les segments
for i in range(num_segments):
    start_time = i * segment_duration
    end_time = min((i + 1) * segment_duration, duration)  # Pour éviter de dépasser la durée totale
    segment_output_path = os.path.join(output_folder, f'segment_{i}.mp4')
    
    # Extraire le segment
    ffmpeg_extract_subclip(video_path, start_time, end_time, targetname=segment_output_path)
    print(f"Segment extrait avec succès : {segment_output_path}")
