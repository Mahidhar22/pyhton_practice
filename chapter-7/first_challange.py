student=[['mahi',65],
         ['mhan',98],
         ['hyma',34]
]
print(list(filter(lambda row: row[0].startswith('m'),student)))