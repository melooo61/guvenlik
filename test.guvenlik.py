from dronekit import connect
import time


connection_string = 'tcp:127.0.0.1:5762'

print("Ucaga bağlaniliyor...")
vehicle = connect(connection_string, wait_ready=True)
print("Bağlanti saglandi. Güvenlik kontrolü başlatiliyor...")


try:
    while True:
        
        is_armed = vehicle.armed
        
        
        if is_armed:
            
            print("!!! UYARI: ARAÇ ARMLI DURUMDA !!!")
        else:
           
            print("Araç Güvenli (DISARMED)")
        
       
        time.sleep(1)

except KeyboardInterrupt:
    print("Program kullanici tarafindan durduruldu.")