def parse_and_convert_to_binary(filename, output_filename):
    """Lit les données, convertit en binaire, et écrit chaque valeur répétée ligne par ligne."""
    
    with open(filename, 'r') as file:
        data = file.read().split()  # Lit tout le contenu et sépare chaque nombre
    
    # Ouvrir le fichier de sortie pour y écrire chaque ligne
    with open(output_filename, 'w') as output_file:
        # Parcours des données deux par deux (valeur, répétition)
        for i in range(0, len(data), 2):
            value = int(data[i])       # Première valeur de la paire
            repeat = int(data[i + 1])  # Deuxième valeur de la paire (nombre de répétitions)

            # Conversion de la valeur en une chaîne binaire de 8 bits
            binary_value = format(value, '08b')
            
            # Écrire chaque répétition du binary_value sur une nouvelle ligne
            for _ in range(repeat):
                output_file.write(binary_value + '\n')

# Utilisation du script
filename = 'verification_data.txt'
output_filename = 'verification_binary_output.txt'
parse_and_convert_to_binary(filename, output_filename)
