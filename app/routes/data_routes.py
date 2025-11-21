from flask import Blueprint, jsonify
import json
import os

# Blueprint ini berfungsi sebagai modul terpisah yang berisi route khusus untuk data
data_bp = Blueprint('data_bp', __name__)

@data_bp.route('/json', methods=['GET'])
def load_json():
    # Menentukan lokasi file DataPasienTK.json secara dinamis agar tidak hardcode
    file_path = os.path.join(os.getcwd(), "data", "DataPasienTK.json")
    # Membuka file JSON dan memuat isinya ke dalam variabel 
    with open(file_path, 'r') as file:
        data = json.load(file)

    # Kembalikan isi dataPasien saja
    return jsonify(data["dataPasien"])
