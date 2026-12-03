import json
estudiante = [
    {"estudiante" : "ana", "notas" : [4.5, 4.6, 4.3]},
    {"estudiante": "leo","notas":[4.3,5,3.2]}
]
with open ("datos.jason","w") as archivo:
    json.dump(estudiante, archivo , indent=4)