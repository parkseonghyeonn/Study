from PySide6.QtWidgets import QApplication, QWidget, QFileDialog
from form_ui import Ui_Form
import cv2, numpy as np, matplotlib.pyplot as plt
import time, os, subprocess

exe_path = r"C:\study\SuperResolution_GUI2\realesrgan-ncnn-vulkan-20210901-windows\realesrgan-ncnn-vulkan.exe"


class MainApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("app")
        self.setGeometry(100, 100, 300, 200)
        self.ui = Ui_Form()
        self.ui.setupUi(self)

        # 버튼 연결
        self.ui.pushButton_2.clicked.connect(self.upload_img)
        self.ui.pushButton.clicked.connect(self.perspective_transform)

    def upload_img(self):
        path, _ = QFileDialog.getOpenFileName(self, "이미지 선택", "", "Image Files (*.png *.jpg *.bmp)")
        if path:
            self.img_path = path
            self.ui.textEdit.setHtml(f'<img src="{self.img_path}" width="400">')

            img = cv2.imread(self.img_path)
            h, w, _ = img.shape
            self.size = w * h
            print(f"해상도: {w}x{h} ({self.size:,} pixels)")

    def perspective_transform(self):

        img_path = self.img_path
        img = cv2.cvtColor(cv2.imread(img_path), cv2.COLOR_BGR2RGB)

        plt.figure(figsize=(8, 6))
        plt.imshow(img)
        plt.title("좌상→우상→우하→좌하 순서로 4점 클릭 후 Enter")
        pts = plt.ginput(4, timeout=-1)
        plt.close()

        src = np.float32(pts)
        W, H = 400, 200
        dst = np.float32([[0, 0], [W, 0], [W, H], [0, H]])

        M = cv2.getPerspectiveTransform(src, dst)
        rectified = cv2.warpPerspective(cv2.cvtColor(img, cv2.COLOR_RGB2BGR), M, (W, H))

        input_dir = r"C:\study\SuperResolution_GUI2\inputs"
        os.makedirs(input_dir, exist_ok=True)
        filename = f"{int(time.time())}_rectified.png"
        rectified_path = os.path.join(input_dir, filename)
        cv2.imwrite(rectified_path, rectified)

        print(f"원근 변환 완료: {rectified_path}")
        self.show_img(rectified_path, self.size)
        return rectified_path

    def realesrgan(self, img_path, output_img):
        cmd = [
            "python",
            r"C:\study\SuperResolution_GUI2\Real-ESRGAN\inference_realesrgan.py",
            "-n", "realesr-general-x4v3",
            "-i", img_path,
            "--model_path", r"C:\study\SuperResolution_GUI2\Real-ESRGAN\weights\realesr-general-x4v3.pth",
            "--denoise_strength", "1",
            "-o", output_img,
        ]
        start = time.time()
        try:
            subprocess.run(cmd, check=True)
            print(f"실행시간: {time.time() - start:.2f}초")
        except Exception as e:
            print(f"실행 오류: {e}")

    def realesrgan_ncnn_vulkan(self, exe_path, img_path, output_img):
        cmd = [
            exe_path,
            "-i", img_path,
            "-o", output_img,
            "-n", "realesrgan-x4plus",
            "-s", "4",
            "-g", "1", "-v",
        ]
        start = time.time()
        try:
            subprocess.run(cmd, check=True)
            print(f"실행시간: {time.time() - start:.2f}초")
        except Exception as e:
            print(f"실행 오류: {e}")

    def show_img(self, img_path, size):
        output_path = r"C:\study\SuperResolution_GUI2\results"
        os.makedirs(output_path, exist_ok=True)
        filename = f"{int(time.time())}_output.png"
        output_path = os.path.join(output_path, filename)

        if size > 1_000_000:
            self.realesrgan(img_path, output_path)
        else:
            self.realesrgan_ncnn_vulkan(exe_path, img_path, output_path)

        self.ui.textEdit_2.setHtml(f'<img src="{output_path}" width="400">')


if __name__ == "__main__":
    app = QApplication([])
    window = MainApp()
    window.show()
    app.exec()
