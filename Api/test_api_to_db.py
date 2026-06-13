from Config import *
from Config.postgreseConfig import *

@app.route("/register_login", methods=['POST'])
def register_loging():
    try:
        data = request.json
        username = data.get('username')
        password = data.get('password')
        user_role = data.get('role')
        conn = ConnectToDB()
        print(conn)
        cursor = conn.cursor()
        print(cursor)
        sql = "INSERT INTO login (username,password,role) VALUES (%s,%s,%s)"
        print(sql)
        cursor.execute(sql,(username,password,user_role))
        conn.commit()

        result = {"status":"OK","message":"insert data login complete"}
        
    except Exception as e:
        result = {
            "status":"ER",
            "errorMessage":str(e)
        }
    return jsonify(result)