"""_summary_
    Ce code calcul le taux d'erreur binaire à la réception de la video 
        en se basanr sur: un fichier de référence: verification_binary_output.txt
        et le fichier de pixel cmpressé reçu 'Opti_compressed_output.txt'.
    C'est le meilleur du moment.
    Il a été réalisé par AGLIKPO Dounicia au CAP le 24/10/2024 à 20h31.    
    
"""


def load_bits_from_file(filename):
    """Charge les bits d'un fichier texte sous forme de chaîne de bits."""
    with open(filename, 'r') as file:
        data = file.read()
        # Suppression des espaces et retour à la ligne pour ne garder que les bits
        bit_sequence = ''.join(data.split())
    return bit_sequence

def calculate_ber(reference_bits, received_bits):
    """Calcule le taux d'erreur binaire (BER) entre deux séquences de bits."""
    # Assurer que les deux séquences ont la même longueur pour la comparaison
    min_length = min(len(reference_bits), len(received_bits))
    errors = sum(1 for i in range(min_length) if reference_bits[i] != received_bits[i])
    ber = errors / min_length
    return ber, errors, min_length

# Chargement des séquences de bits depuis les fichiers
#reference_bits = load_bits_from_file('verification_binary_output.txt')
#received_bits = load_bits_from_file('Opti_compressed_output.txt')

#reference_bits = load_bits_from_file('verif_Z6.txt')
reference_bits = load_bits_from_file('verif_Z6copie.txt')
received_bits = load_bits_from_file('Opti_compressed_outputZ6_1_2_5.txt')

#reference_bits = load_bits_from_file('verif_I1.txt')
#received_bits = load_bits_from_file('Opti_compressed_outputI1_1_2_5.txt')


# Calcul du BER
ber, errors, total_bits = calculate_ber(reference_bits, received_bits)

# Affichage des résultats
print(f"Taux d'erreur binaire (BER) : {ber}")
print(f"Nombre d'erreurs : {errors}")
print(f"Nombre total de bits comparés : {total_bits}")
