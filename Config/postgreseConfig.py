import psycopg2
import psycopg2.extras

from Config import *


def ConnectToDB():
    connectionToDB = 'dbname=mydatabase user=admin password=password123 host=127.0.0.1 port=5432 application_name=DataBaseTimmy'
    print(connectionToDB)
    try:
        return psycopg2.connect(connectionToDB)
    except:
        result = {"status":"ER","errorMessage":"Can't connect to Datebase"}
        return jsonify(result)