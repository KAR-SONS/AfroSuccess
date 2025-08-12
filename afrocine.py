import os
from flask import Flask, render_template_string

app = Flask(__name__)

@app.route('/payment_successful')
def payment_successful():
    return render_template_string('''
        <html>
        <head><title>Payment Successful</title></head>
        <body style="font-family:sans-serif; text-align:center; padding:50px;">
            <h1>Payment Successful! ✅</h1>
            <p style="font-size:30px; font-weight:600;">You can now go back to Telegram and type <b>/done</b> for the admin to confirm your payment.</p>
        </body>
        </html>
    ''')

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
# This code is a simple Flask application that serves a payment success page.