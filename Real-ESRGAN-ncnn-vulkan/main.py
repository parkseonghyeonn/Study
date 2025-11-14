import subprocess
import time

exe_path = r"C:\study\Real-ESRGAN-ncnn-vulkan\realesrgan-ncnn-vulkan-20210901-windows\realesrgan-ncnn-vulkan.exe"
input_img = r"C:\study\Real-ESRGAN-ncnn-vulkan\realesrgan-ncnn-vulkan-20210901-windows\a0002.jpg"
output_img = r"C:\study\Real-ESRGAN-ncnn-vulkan\realesrgan-ncnn-vulkan-20210901-windows\result.jpg"

cmd = [
    exe_path,
    "-i", input_img,
    "-o", output_img,
    "-n", "realesrgan-x4plus",
    "-s", "4",
    "-g", "0", "-v"  
]
start_time = time.time()
try:
    subprocess.run(cmd, check=True)
    end_time = time.time()
    result_time = end_time - start_time
    print(f"실행 시간: {result_time:.2f}초")
except:
    pass
print("done")

