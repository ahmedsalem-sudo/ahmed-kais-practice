import pandas as pd
import numpy as np
df = pd.read_csv('C:\\Users\\User\\Downloads\\Tunisair_flights_dataset.csv', sep=',')  # ou ',' selon ton fichier
print(df.shape)
print(df.head())
from ydata_profiling import ProfileReport
import pandas as pd
from IPython.display import IFrame

# Charger ton dataset
df = pd.read_csv('C:\\Users\\User\\Downloads\\Tunisair_flights_dataset.csv', sep=',')

# Générer rapport en mode léger (plus stable)
profile = ProfileReport(df,
                        title="Rapport Dataset",
                        explorative=True,
                        minimal=True)

# Sauvegarder en HTML
profile.to_file("rapport.html")

# Afficher dans Colab
IFrame("rapport.html", width=1000, height=600)