from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
from model import Node

import pickle
import random
from datetime import datetime, timedelta
import smtplib
from email.mime.text import MIMEText

app = Flask(__name__)
CORS(app)


with open("model.pkl","rb") as f:
    tree, locations, payments = pickle.load(f)

users_df = pd.read_csv("fraud_dataset.csv")[['Name','Email','Password']].drop_duplicates()
otp_store = {}


EMAIL_ADDRESS = "nikkiswift198912@gmail.com"       
EMAIL_APP_PASSWORD = "vuazbawqpzrihyyv"    


def send_email_otp(email, otp):
    msg = MIMEText(f"Your OTP for the transaction is: {otp}")
    msg['Subject'] = "Fraud Detection OTP"
    msg['From'] = EMAIL_ADDRESS
    msg['To'] = email

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(EMAIL_ADDRESS, EMAIL_APP_PASSWORD)
            server.send_message(msg)
            print(f"📩 OTP sent to {email}")
    except Exception as e:
        print(" Error sending OTP:", e)


def send_otp(email):
    otp = str(random.randint(100000,999999))
    expiry = datetime.now() + timedelta(minutes=10)
    otp_store[email] = {"otp":otp, "expiry":expiry}
    
    
    send_email_otp(email, otp)
    
    
    print(f" OTP for {email}: {otp} (expires at {expiry})")
    return otp


def predict_single(node, row):
    if node.value is not None: 
        return node.value
    if row[node.feature] <= node.threshold: 
        return predict_single(node.left, row)
    else: 
        return predict_single(node.right, row)

def predict(tree, X): 
    return [predict_single(tree,row) for row in X]


@app.route("/api/login", methods=["POST"])
def login():
    data = request.json
    user = users_df[(users_df['Name']==data['name']) & (users_df['Password']==data['password'])]
    if not user.empty: 
        return jsonify({"status":"success","email":user.iloc[0]['Email']})
    return jsonify({"status":"fail"}),401

@app.route("/api/check_fraud", methods=["POST"])
def check_fraud():
    data = request.json
    amount = data['amount']
    try:
        location = locations.index(data['location'])
        payment = payments.index(data['payment_method'])
    except ValueError:
        return jsonify({"fraud": True, "message":"Unknown location/payment method"}), 400
    
    X_test = [[amount, location, payment]]
    pred = predict(tree, X_test)[0]
    
    if pred==1:
        otp = send_otp(data['email'])
        return jsonify({"fraud": True, "message":"Fraud detected! OTP sent.", "otp":otp})
    else:
        return jsonify({"fraud": False, "message":"Transaction approved."})

@app.route("/api/verify_otp", methods=["POST"])
def verify_otp():
    data = request.json
    email = data['email']
    otp = data['otp']
    if email in otp_store:
        record = otp_store[email]
        if datetime.now() > record['expiry']: 
            return jsonify({"status":"fail","message":"OTP expired"}),400
        if otp == record['otp']:
            del otp_store[email]
            return jsonify({"status":"success","message":"OTP verified"})
    return jsonify({"status":"fail","message":"Invalid OTP"}),400

if __name__=="__main__":
    app.run(debug=True)
