
import scapy.all as scapy
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout
from collections import deque
import time
import threading

# ---------------------------------
# 1️⃣ FEATURE EXTRACTION FUNCTION
# ---------------------------------
def extract_features(packet):
    """ Extract key features from network packets """
    try:
        src_ip = packet[scapy.IP].src if packet.haslayer(scapy.IP) else "0.0.0.0"
        dst_ip = packet[scapy.IP].dst if packet.haslayer(scapy.IP) else "0.0.0.0"
        protocol = packet.proto if packet.haslayer(scapy.IP) else 0
        length = len(packet)

        return [protocol, length]
    except Exception as e:
        print(f"Error extracting features: {e}")
        return [0, 0]

# ------------------------------
# 2️⃣ REAL-TIME PACKET CAPTURE
# ------------------------------
packet_queue = deque(maxlen=500)  # Store last 500 packets for processing

def packet_sniffer():
    """ Capture live network packets """
    def process_packet(packet):
        features = extract_features(packet)
        packet_queue.append(features)
    
    print("[🔍] Sniffing network packets...")
    scapy.sniff(prn=process_packet, store=False)

# -------------------------------
# 3️⃣ AUTOENCODER-BASED ANOMALY DETECTION
# -------------------------------
def build_autoencoder():
    """ Build a deep learning autoencoder for anomaly detection """
    model = Sequential([
        Dense(32, activation="relu", input_shape=(2,)),  # 2 input features
        Dense(16, activation="relu"),
        Dense(8, activation="relu"),
        Dense(16, activation="relu"),
        Dense(32, activation="relu"),
        Dense(2, activation="sigmoid")  # Output layer same as input shape
    ])
    
    model.compile(optimizer="adam", loss="mse")
    return model

autoencoder = build_autoencoder()

# ---------------------------
# 4️⃣ TRAINING THE AUTOENCODER
# ---------------------------
def train_autoencoder():
    """ Train the autoencoder with normal traffic """
    print("[📊] Training autoencoder with normal traffic...")
    normal_data = np.random.rand(1000, 2)  # Simulate normal network traffic
    autoencoder.fit(normal_data, normal_data, epochs=50, batch_size=32, verbose=1)

train_autoencoder()

# ------------------------------
# 5️⃣ LIVE ANOMALY DETECTION
# ------------------------------
def detect_intrusion():
    """ Detect network anomalies using the trained autoencoder """
    print("[🚨] Monitoring network for intrusions...")

    while True:
        if len(packet_queue) >= 10:  # Process every 10 packets
            batch = np.array(list(packet_queue))
            reconstructions = autoencoder.predict(batch)
            loss = np.mean(np.abs(batch - reconstructions), axis=1)
            
            threshold = 0.2  # Define anomaly threshold
            anomalies = loss > threshold
            
            if np.any(anomalies):
                print("[⚠️ ALERT] Possible Intrusion Detected! 🚨")
        
        time.sleep(1)

# -------------------------------
# 6️⃣ STARTING LIVE IDS SYSTEM
# -------------------------------
if __name__ == "__main__":
    # Start packet sniffer in a separate thread
    sniffer_thread = threading.Thread(target=packet_sniffer, daemon=True)
    sniffer_thread.start()

    # Start anomaly detection
    detect_intrusion()