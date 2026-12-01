# QR CODE PROJECT
import qrcode
qr=qrcode.QRCode(box_size=10,border=5) #for qrcode adjustments
# now taking input url 
qr.add_data("https://www.youtube.com/@GenZreacts_ani")
qr.make(fit=True)
img=qr.make_image(fill_color="#FBA17E",back_color="#F7D794")
img.save("youtube_url.png")
print("QR code created successfully!")




