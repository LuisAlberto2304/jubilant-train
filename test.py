import qrcode

mitexto = input("Ingrese el texto o enlace para el codigo QR: ")
img = qrcode.make(mitexto)
miimagen = input("Ingrese el nombre del archivo para guardar el QR: ") 
img.save(miimagen + ".png")