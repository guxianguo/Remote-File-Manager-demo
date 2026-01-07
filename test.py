from  flask import  Flask


app = Flask(__name__)

HOST = '0.0.0.0'
PORT='5243'

@app.route("/")
def index():
    return "服务器繁忙"

if __name__ == '__main__':
	app.run(host=HOST,port=PORT)