from flask import Flask, render_template, url_for

myapp = Flask(__name__)
products = [
    {   "id": 1,
        "name": "Wiress Headphone",
        "price": 2590,
        "description": "หูฟังไร้สาย คุณภาพสูง",
        "image": "image/headphone.png",
        "category": "Accessory",
        "stock": 15,
        "detail": "หูฟังไร้สายพร้อมระบบตัดเสียงรบกวน"
    },
    {
        "id": 2,
        "name":  "Laptop ASUS",
        "price": 25900,
        "description": "โน๊ตบุ๊กสำหรับทำงาน ประสิทธิภาพสูง",
        "image": "image/notebook.png",
        "category": "Computor",
        "stock": 20,
        "detail": "โน๊ตบุ๊กสำหรับทำงานเอกสาร กราฟิก และการเรียนออนไลน์"
    },
    {
        "id": 3,
        "name": "Smartphone Samsung",
        "price": 18900,
        "description": "สมาร์ทโฟนรุ่นใหม่ กล้องคมชัด",
        "image": "image/smartphone.png",
        "category": "Mobile",
        "stock": 0,
        "detail": "สมาร์ทโฟนหน้าจอคุณภาพสูง เหมาะสำหรับการใช้งานทั่วไป",   
    },
    ]

@myapp.route('/')
def index():

    return render_template('index.html', products=products)
if __name__ =='__main__':
    myapp.run(debug=True)