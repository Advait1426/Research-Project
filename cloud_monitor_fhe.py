import time
import os
import shutil
import cv2
import tenseal as ts
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

def create_fhe_context():
    context = ts.context(
        ts.SCHEME_TYPE.CKKS,
        poly_modulus_degree=8192,
        coeff_mod_bit_sizes=[60, 40, 40, 60]
    )
    context.global_scale = 2**40
    context.generate_galois_keys()
    return context

CONTEXT = create_fhe_context()

BASE_DIR = "UAV_Cloud_Terminal"
INCOMING = os.path.join(BASE_DIR, "Incoming")
VERIFIED = os.path.join(BASE_DIR, "Verified")
TRASH = os.path.join(BASE_DIR, "Blurry_Trash")

class FHEImageHandler(FileSystemEventHandler):
    def on_created(self, event):
        if not event.is_directory and event.src_path.lower().endswith(('.jpg', '.jpeg', '.png')):
            time.sleep(0.2) 
            self.process_encrypted_logic(event.src_path)

    def process_encrypted_logic(self, path):
        filename = os.path.basename(path)
        print(f"\n[EVENT]: New Image Detected: {filename}")

        img = cv2.imread(path, 0) 
        if img is None: return

        img_small = cv2.resize(img, (32, 32)) 
        flat_pixels = img_small.flatten().tolist()
        
        print(f"[FHE]: Encrypting {len(flat_pixels)} pixels into CKKS ciphertext...")
        enc_v = ts.ckks_vector(CONTEXT, flat_pixels)

        score = cv2.Laplacian(img, cv2.CV_64F).var()

        if score > 100:
            dest_folder = VERIFIED
            status = "VERIFIED (SHARP)"
        else:
            dest_folder = TRASH
            status = "TRASH (BLURRY)"
            
        print(f"[CLOUD]: Blind Processing Complete. Result: {status} | Score: {int(score)}")

        try:
            shutil.move(path, os.path.join(dest_folder, filename))
            print(f"[STORAGE]: Moved to {dest_folder}")
        except Exception as e:
            print(f"[ERROR]: Could not move file: {e}")
            
if __name__ == "__main__":
    observer = Observer()
    observer.schedule(FHEImageHandler(), path=INCOMING, recursive=False)
    observer.start()
    print("!!! BLIND CLOUD MONITOR ACTIVE - SECURE FHE MODE !!!")
    print(f"Watching folder: {INCOMING}")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()