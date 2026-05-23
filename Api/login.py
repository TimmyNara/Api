from Config import *

@app.route('/login', methods=['get'])
def get_data():
    try:
        print('test')
        print('test')
        print('test')
        print('test')
        print('test')
        result = {"status":"ok","message":"complete"}
    except Exception as e:
        result = {
            "status":"ER",
            "errorMessage":str(e)
        }
    return jsonify(result)

@app.route("/query-data",methods=["POST"])
def query_data():
    try:
        data = request.json
        print('---------')
        print(data)
        print('---------')
        result = {"status":"OK","message":"query success"}
    except Exception as e:
        result = {
            "status":"ER",
            "errorMessage":str(e)
        }
    return jsonify(result)

@app.route("/update-data",methods=["PUT"])
def update_data():
    try:
        data = request.json
        print('---------')
        print(data)
        print('---------')
        result = {"status":"OK","message":"update success"}
    except Exception as e:
        result = {
            "status":"ER",
            "errorMessage":str(e)
        }
    return jsonify(result)

@app.route("/delete_data",methods=["DELETE"])
def delete_data():
    try:
        data = request.json
        print('---------')
        print(data)
        print('---------')
        result = {"status":"OK","message":"delete success"}
    except Exception as e:
        result = {
            "status":"ER",
            "errorMessage":str(e)
        }
    return jsonify(result)