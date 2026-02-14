class whatsappV1:

    def textmsg(self):
        print("Whatsapp V1")

class whatsappV2(whatsappV1):
    def Calling(self):
        print("whtsapp V2")

class whatsappV3(whatsappV2):

    def videocalling(self):
        print("whtsapp V3")

class whatsappV4(whatsappV3):
    def status(self):
        print("whatsapp V4")

v4=whatsappV4()
v4.textmsg()
v4.Calling()
v4.videocalling()
v4.videocalling()
v4.status()

