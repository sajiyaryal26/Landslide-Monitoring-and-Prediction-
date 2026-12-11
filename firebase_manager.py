import pyrebase
import os
firebaseConfig = {
  'apiKey' : os.getenv("FIREBASE_API_KEY"),
  'authDomain' : "landslide-project-6bec7.firebaseapp.com",
  'databaseURL' : "https://landslide-project-6bec7-default-rtdb.firebaseio.com",
  'projectId' : "landslide-project-6bec7",
  'storageBucket' : "landslide-project-6bec7.firebasestorage.app",
  'messagingSenderId' : "49181180419",
  'appId' : "1:49181180419:web:79a72a54943bfab64d4436",
  'measurementId' : "G-DJH83KX5T0"
}
firebase = pyrebase.initialize_app(firebaseConfig)
db = firebase.database()
def read_data():
    return db.child("landslides").get().val()
def create_data(report_id , report):
    db.child("landslides").child(report_id).set(report)
def update_status(report_id, status):
    db.child("landslides").child(report_id).update({
        "status": status
    })
