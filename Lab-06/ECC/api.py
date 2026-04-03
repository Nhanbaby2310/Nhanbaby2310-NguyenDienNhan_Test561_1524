from flask import Flask, request, jsonify
from flask_cors import CORS

from ecc_cipher import ECCCipher

app = Flask(__name__)
CORS(app)


ecc_cipher = ECCCipher()


# ===============================
# ECC CIPHER API (Đã đưa lên trên dòng __main__)
# ===============================
@app.route('/api/ecc/generate_keys', methods=['GET'])
def ecc_generate_keys():
    ecc_cipher.generate_keys()
    return jsonify({'message': 'ECC Keys generated successfully'})

@app.route('/api/ecc/sign', methods=['POST'])
def ecc_sign_message():
    data = request.json
    message = data['message']
    private_key, _ = ecc_cipher.load_keys()
    signature = ecc_cipher.sign(message, private_key)
    return jsonify({'signature': signature.hex()})

@app.route('/api/ecc/verify', methods=['POST'])
def ecc_verify_signature():
    data = request.json
    message = data['message']
    signature_hex = data['signature']
    _, public_key = ecc_cipher.load_keys()
    try:
        signature = bytes.fromhex(signature_hex)
        is_verified = ecc_cipher.verify(message, signature, public_key)
        return jsonify({'is_verified': is_verified})
    except Exception as e:
        return jsonify({'is_verified': False, 'error': str(e)})

# LUÔN ĐỂ PHẦN NÀY Ở DƯỚI CÙNG
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)