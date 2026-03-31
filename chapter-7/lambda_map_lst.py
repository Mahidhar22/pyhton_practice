price=['$45.76','$58.65','$56','$68.6','$9.89','$12.3','$234.5','$235.2']
print(list(map(lambda p:float(p.replace('$','')),price)))
