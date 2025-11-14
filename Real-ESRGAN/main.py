import subprocess
import time

cmd = [
    "python",
    r"C:\study\Real-ESRGAN\Real-ESRGAN\inference_realesrgan.py",
    "-n", "realesr-general-x4v3",
    "-i", r"C:\study\Real-ESRGAN\Real-ESRGAN\input\a0002.jpg",
    "--model_path", r"C:\study\Real-ESRGAN\Real-ESRGAN\weights\realesr-general-x4v3.pth",
    "--denoise_strength", "1",
    "-o", r"C:\study\Real-ESRGAN\Real-ESRGAN\results"  
]
start_time = time.time()

try:
    subprocess.run(cmd, check=True)
    end_time = time.time()
    result_time = end_time - start_time
    print(f"실행 시간: {result_time:.2f} 초")
except Exception as e:
    print("에러 발생", e)
print("done")
