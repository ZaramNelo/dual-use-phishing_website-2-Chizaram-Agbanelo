start time:2:00
End time:6:13


OUTLIER - SSL/TLS SIGN-UP APP
================================

QUICK SETUP:
-----------
1. Install: pip install flask flask-cors
2. Generate SSL: openssl req -x509 -newkey rsa:4096 -nodes -out cert.pem -keyout key.pem -days 365
   (Enter "localhost" as Common Name)
3. Run: python app.py
4. Open: https://localhost:5000
   (Click "Advanced" → "Proceed" for security warning)

FILES NEEDED:
------------
app.py
index.html
.gitignore
README.txt (this file)

SSL IMPLEMENTATION:
------------------
Flask's ssl_context enables HTTPS:
app.run(debug=True, port=5000, ssl_context=('cert.pem', 'key.pem'))

Frontend uses HTTPS fetch:
fetch('https://localhost:5000/signup', {...})

SECURITY NOTES:
--------------
- Self-signed certs = DEVELOPMENT ONLY
- Production = use Let's Encrypt
- NEVER commit: cert.pem, key.pem, users.json

TESTING:
--------
- Enter email → Click Continue → Toast confirmation
- Or click "Continue with Google" (demo)
- View users: https://localhost:5000/users
- Check users.json file for stored data

TROUBLESHOOTING:
---------------
- Port 5000 busy? Change port in app.py and index.html
- CORS error? pip install flask-cors
- Certificate missing? Run OpenSSL command

================================
STATUS: ✅ Ready for submission
================================