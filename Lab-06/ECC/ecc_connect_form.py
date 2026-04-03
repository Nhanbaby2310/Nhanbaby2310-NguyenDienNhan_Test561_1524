import sys
import requests
from PyQt5 import QtWidgets
from ui.ecc import Ui_Dialog  # Đảm bảo file chuyển đổi từ .ui là ecc.py

class ECCApp(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        
        # Kết nối các nút bấm dựa trên Object Name của bạn
        self.ui.btn_G.clicked.connect(self.generate_keys) # Nút Generate Keys
        self.ui.btn_S.clicked.connect(self.sign)          # Nút Sign
        self.ui.btn_V.clicked.connect(self.verify)        # Nút Verify

    # 1. Gọi API Tạo khóa
    def generate_keys(self):
        url = "http://127.0.0.1:5000/api/ecc/generate_keys"
        try:
            res = requests.get(url)
            if res.status_code == 200:
                QtWidgets.QMessageBox.information(self, "Thông báo", res.json()['message'])
        except:
            QtWidgets.QMessageBox.critical(self, "Lỗi", "Chưa bật Server (api.py)!")

    # 2. Gọi API Ký số
    def sign(self):
        msg = self.ui.txt_In.toPlainText() # txt_In: Ô nhập nội dung
        url = "http://127.0.0.1:5000/api/ecc/sign"
        payload = {"message": msg}
        
        try:
            res = requests.post(url, json=payload)
            if res.status_code == 200:
                self.ui.txt_S.setPlainText(res.json()['signature']) # txt_S: Ô hiển thị chữ ký
                QtWidgets.QMessageBox.information(self, "Thông báo", "Đã ký thành công!")
        except Exception as e:
            print(f"Error: {e}")

    # 3. Gọi API Xác thực
    def verify(self):
        msg = self.ui.txt_In.toPlainText()
        sign_hex = self.ui.txt_S.toPlainText()
        url = "http://127.0.0.1:5000/api/ecc/verify"
        payload = {"message": msg, "signature": sign_hex}
        
        try:
            res = requests.post(url, json=payload)
            if res.status_code == 200:
                is_valid = res.json()['is_verified']
                if is_valid:
                    QtWidgets.QMessageBox.information(self, "Kết quả", "Chữ ký hợp lệ!")
                else:
                    QtWidgets.QMessageBox.warning(self, "Kết quả", "Chữ ký KHÔNG hợp lệ!")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = ECCApp()
    window.show()
    sys.exit(app.exec_())