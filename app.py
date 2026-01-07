from  flask import  Flask,send_from_directory,send_file
import  os
import  sys

HOST = '127.0.0.1'
PORT='5000'
#HOST ="192.168.1.6"
host = 'http://' + HOST + ":"+PORT +"/"

def getlocalurl():#获取app.py的绝对路径
	return os.path.dirname(os.path.realpath(__file__))
	
	
sys.path.append(getlocalurl()+'/static')
import  patter
import zipmake
app = Flask(__name__)

WORKDIR = 'workplace/'#app.py下的工作路径
DIR = getlocalurl()+'/'+ WORKDIR
        
def address_make(name,file):
	if file == 'file':
		return host + "download/"+name
	else:	
		return host +'files/'+name
	
def abspath(dir):
	if dir =='':
		return DIR
	return DIR +dir+"/"
	
def getdirsize(dir):
    size = 0
    for root, dirs, files in os.walk(dir):
      size += sum([os.path.getsize(os.path.join(root, name)) for name in files])
    print("计算大小dir",dir,":",size)
    return size

def isfile(dir):
	if os.path.isfile(dir):
		return 'file'
	else:return 'notfile'
	
	
def fileindex(dir=''):
    if dir !='':
        absp = abspath(dir)
    else:absp = DIR
    print("进入目录",dir,":",absp)
    names= os.listdir(absp)
    isornotfile = list()
      #print(name)
      #print('1')
    isornotfile= {os.path.join(dir,name):isfile(os.path.join(absp,name)) for name in names}
    print("判断目录",absp,":",isornotfile)
    return  isornotfile
      
      
def download_make(name):
	url =host+'download/'+name
	if name == '':
		return url + '$'
	else:
		return  url
	
	
	
def index_make(url = ''):
	li = list()
	isornotfile = fileindex(url)
	for name,boold in isornotfile.items():
		if boold == 'file':
			print("计算文件大小",name)
			li.append((name,os.path.getsize(abspath(name)[:-1])))
		else:
			print("计算文件夹大小",abspath(name))
			li.append((name,getdirsize(abspath(name)[:-1])))
	print('查看文件夹url',li)
	a= ''
	for name,big in li:
		#print(name,big)
		#address = address_make(name,isornotfile[name])
		a += patter.a1.format(address =address_make(name,isornotfile[name]),name=name,big=big)
	#print(a)
	show = patter.table2.format(current=abspath(url),download=download_make(url),host=host,data=a)
	#print(show)
	return show
			
			
@app.route("/")
def index():
	files =index_make()
	return  files

@app.route('/files/<path:paths>')
def files(paths):
	print("调用file->",paths)
	files = index_make(paths)
	return files

@app.route("/download/<path:paths>")
def download(paths=''):
	if paths=='$':
		paths= ''
	print("download",paths)
	path =abspath(paths)[:-1]
	if isfile(path) == "file":
		print("isfile")
		return send_file(path,path.encode('utf-8').decode('latin1'),as_attachment=True)
	else:
		resp = app.make_response(zipmake.pack_up(path))
		resp.headers['Content-Disposition']='attachement; filename=export.zip'
		resp.headers['Content-Type'] = 'application/zip'
		return resp
		
		
	
	
@app.route("/get/static/<path:filename>")
def statics(filename):
	return app.send_static_file(filename=filename)
	
if __name__ == '__main__':
	app.run(host=HOST,port=PORT)