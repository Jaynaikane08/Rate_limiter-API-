from flask import Flask,jsonify,request
import time

app=Flask(__name__)

requests={}
max_request=5
max_time=10
def rate_limit(ip):
    now=time.time()
    if ip not in requests:
        requests[ip]=[now]
        return False
    else:
        value=requests[ip]
        if len(value)<max_request:
            value.append(now)
            return False
        else:
            while True:
                if (now-value[0])>max_time:
                    value.pop(0)
                else:
                    break
            if len(value)<max_request:
                value.append(now)
                return False
            else:
                return True
@app.route("/request",methods=["GET"])
def get_request():
    return requests
@app.route("/request/<int:ip>",methods=["POST"])
def data(ip):
    if rate_limit(ip):
        return jsonify({"error":"Too many requests, try again later"})
    return jsonify({"message":"Here is your data"})
    

if __name__=="__main__":
    app.run(debug=True)