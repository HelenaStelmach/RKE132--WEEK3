# programm palub kasutajaö siestada arvu. Kasutaja sisestab arvu
#Programm määrab, kas arv on paaris või paaritu ja annab avastava tagasiside

#Modulus (%) - mis näitab jääki jagamisel

# print(12 % 4)

n = int(input("Sisesta täisarv: "))
# if n % 2 == 0:
#     print("Arv on paaris")
# else:
#     print("Arv on paaritu")

#ternary operator saab kasutada kui on ainult 2 valikut. kolmikoperaator. tingimus on keskel ja kontrollime kas on true või false. 
#print("Arv on paaris" if n % 2 == 0 else "Arv on paaritu")

#match case

match n % 2:
    case 0:
        print("Arv on paaris")
    case 1:
        print("Arv on paaritu")