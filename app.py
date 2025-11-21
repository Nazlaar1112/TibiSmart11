from app import create_app

 # Memanggil fungsi create_app() untuk membuat instance Flask
app = create_app()


with app.app_context():
    print("\n=== Daftar Route Flask ===")
    for rule in app.url_map.iter_rules():
        print(rule.methods, rule.rule)
    print("==========================\n")


# Cek apakah file ini dijalankan langsung (bukan di-import)
if __name__ == '__main__':

     # Menjalankan server Flask dalam mode debug (otomatis reload & tampilkan error)
    app.run(debug=True)