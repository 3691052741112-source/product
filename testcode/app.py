from flask import Flask, render_template 

#กำหนดตัวแปร ใช้งานคลาส Flask
myapp = Flask(__name__)


@myapp.route('/')
def index():
    return render_template('admin.html')

@myapp.route('/about')
def profile():
    return render_template('PROFILE.html')

@myapp.route('/product')
def sell():
    return render_template('product.html')


#เริ่มต้นให้โปรแกรมทำงาน
myapp.run(debug=True, port=5001)