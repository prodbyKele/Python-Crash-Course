#print("Languages:\n\tPython\n\tC++\n\tJava")

#para remover el whitespace a la derecha temporalmente. No lo remueve del string original
rigt_whitespace = 'right whitespace '
print(rigt_whitespace)
print(rigt_whitespace.rstrip())

#para remover el whitespace a la derecha temporalmente. No lo remueve del string original
left_whitespace = ' left whitespace'
print(left_whitespace)
print(left_whitespace.lstrip())

#Para remover el whitespace a la derecha permanentemente
permanent_right_whitespace = 'permanent right whitespace '
print(permanent_right_whitespace)
permanent_right_whitespace = permanent_right_whitespace.rstrip()
print(permanent_right_whitespace)

#Para remover el whitespace a la izquierda permanentemente
permanent_left_whitespace = ' permanent left whitespace '
print(permanent_left_whitespace)
permanent_left_whitespace = permanent_left_whitespace.lstrip()
print(permanent_left_whitespace)

#Para remover el whitespace de ambos lados permanentemente
both_sides_whitespace = ' both sides whitespace '
print(both_sides_whitespace)
both_sides_whitespace = both_sides_whitespace.strip()
print(both_sides_whitespace)