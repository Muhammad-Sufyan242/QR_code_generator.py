# qrcode_generater_project
# ***********************************************************************
# 1_open any ide.
# 2_open terminal.
# 3_install the module "qrcode" by using the command
#             "pip install qrcode[pil]".

# ***********************************************************************
import qrcode as qr
img= qr.make("https://github.com/Muhammad-Sufyan242")
img.save("output.png")