
import qrcode
import os

# Crear el codigo QR
qr = qrcode.QRCode(
    version=1,
    box_size=10,
    border=4
)

# Agregar el enlace de YouTube
qr.add_data("https://www.youtube.com/")
qr.make(fit=True)

# Crear la imagen del QR
img = qr.make_image(
    fill_color="black",
    back_color="white"
)

# Guardar la imagen en la misma carpeta del programa
img.save("mi_qr.png")

print("Codigo QR creado correctamente.")
print("Abriendo la imagen del QR...")

# Mostrar la imagen al ejecutar desde CMD
os.startfile(os.path.abspath("mi_qr.png"))
