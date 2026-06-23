import requests
import uuid

# TheHive Sunucu Adresi ve Senin API Anahtarın
url = 'http://127.0.0.1:9000/api/alert'
api_key = 'J7vlQv5Vm7WDAmSetJ5YKPYkEbI1u99O'

# Bağlantı Başlıkları (Kimlik Doğrulama)
headers = {
    'Authorization': f'Bearer {api_key}',
    'Content-Type': 'application/json'
}

# TheHive'a Gönderilecek Alarmın İçeriği
data = {
    "title": "Suricata: HTTP Trafiği Tespit Edildi",
    "description": "Suricata IDS ağda şüpheli bir HTTP trafiği saptadı. Lütfen Kibana üzerinden logları inceleyin.",
    "type": "Suricata_Alert",
    "source": "Python_SOAR_Script",
    "sourceRef": str(uuid.uuid4())[:6], # Her alarma benzersiz bir ID verir
    "severity": 2, # 1: Düşük, 2: Orta, 3: Yüksek
    "tlp": 2
}

# Paketi Fırlat
print("TheHive'a alarm gönderiliyor...")
response = requests.post(url, headers=headers, json=data)

# Sonucu Kontrol Et
if response.status_code == 201:
    print("Başarılı! TheHive üzerinde yeni bir Vaka (Alert) oluşturuldu.")
else:
    print(f"Hata oluştu! Durum Kodu: {response.status_code}")
    print("Detay:", response.text)