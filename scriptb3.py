# Script prueba n°1, b3, acls
acl = int(input("dime un n° de acl: "))
if (acl >=1 and acl <=99):
    print("el n° que me das es una acl estandar")
elif (acl >=100 and acl <=199):
    print("el n° que me das es una acl extendida")
else:
    print("el n° que me das no esta dentro de los rangos de una acl estandar o extendida")

