import threading
import time

# Threading (เหมาะกับงาน I/O เช่น อ่าน/เขียนไฟล์)
def write_file(filename):
    print(f"[Thread] กำลังจำลองการเขียนไฟล์: {filename}...")
    time.sleep(2) # จำลองว่าใช้เวลาเขียนไฟล์ 2 วินาที
    print(f"[Thread] เขียนไฟล์ {filename} เสร็จแล้ว!")

def test_threading():
    print("--- เริ่มทดสอบ Threading ---")
    threads = []
    
    # สร้าง Thread 3 ตัว ทำงานพร้อมกัน
    for i in range(1, 4):
        t = threading.Thread(target=write_file, args=(f"file_{i}.txt",))
        threads.append(t)
        t.start()
        
    # รอให้ทุก Thread ทำงานเสร็จ
    for t in threads:
        t.join()
    print("--- จบการทดสอบ Threading ---\n")

if __name__ == '__main__':
    test_threading()