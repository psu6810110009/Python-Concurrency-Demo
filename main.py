import threading
import time
import multiprocessing

#=========================================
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

# ==========================================
# Process Pool (เหมาะกับงานคำนวณหนักๆ CPU Bound)
def calculate_heavy_math(number):
    print(f"[Process] กำลังคำนวณผลรวมของ 0 ถึง {number}...")
    result = sum(i * i for i in range(number)) # คำนวณหนักๆ
    print(f"[Process] คำนวณเลข {number} เสร็จแล้ว!")
    return result

def test_process_pool():
    print("--- เริ่มทดสอบ Process Pool ---")
    numbers_to_process = [5000000, 6000000, 7000000] # เลขเยอะๆ เพื่อให้ CPU ทำงานหนัก
    
    # ใช้ Process Pool สร้าง Worker มาช่วยคำนวณ
    with multiprocessing.Pool(processes=3) as pool:
        pool.map(calculate_heavy_math, numbers_to_process)
        
    print("--- จบการทดสอบ Process Pool ---\n")


#=================================
# เรียกใช้งาน
if __name__ == '__main__':
    test_threading()
    test_process_pool()