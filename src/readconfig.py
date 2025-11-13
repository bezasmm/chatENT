import ast
from pathlib import Path

external_config = "chatent"

# Import values of a default configuration module.
# If there is an external configuration file, replaces the default values.
def load_config() :
    """
    Loads the configuration. If there is no configuration file, uses default values.
    """
    default = {}

    external_file_path = Path(__file__).parent.parent / f"{external_config}.config"
    
    # Overwrite the dictionary with external values if an external file exists
    if external_file_path.exists():
        # Try to import the values from an external file if it exists.
        try:
            external_values = load_config_from_txt(external_file_path)
            # Overwrite defaults with external values
            default.update(external_values)
        except ImportError:
            print(f"Failed to load {external_config}.config.")
    else:
        print(f"{external_config}.config not found. Using default configuration from config.py")

    return default

# Retourne le path du fichier externe à la racine du projet
def path_to_racine():
    # Localiser la racine du projet par rapport à ce fichier
    root_dir = Path(__file__).resolve().parent.parent  # Remonte de 2 niveaux pour atteindre `mon_projet`
    return root_dir

# Create a dictionary from a file .txt
def load_config_from_txt(filename):
    """
    Create a dictionnary from a file .txt
    """
    config_data = {}
    with open(filename, 'r') as file:
        for line in file:
            if line.strip() and not line.startswith("#"):  # Skip empty lines or comments
                key, value = line.split("=", 1)
                key = key.strip()
                value = value.strip()
                
                # Use ast.literal_eval to safely parse the value (e.g., for integers, strings)
                try:
                    config_data[key] = ast.literal_eval(value)
                except Exception as e:
                    config_data[key] = value  # If parsing fails, store it as a string
    return config_data
