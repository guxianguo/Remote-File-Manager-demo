import  zipfile
import  io
import os
from concurrent.futures import  ThreadPoolExecutor



def openth(data,file):
	try:
		fp = open(file,"rb")
		d = fp.read()
		if not d:
			data.append()
	except BaseException as er:
		print(er.with_traceback())
		pass
def pack_up(dir):
    paths = files_in_folder(dir)
    _io = io.BytesIO()	# 创建zip文件在内存中对应的二进制IO对象
    zf = zipfile.ZipFile(_io, 'w', zipfile.ZIP_DEFLATED)	# 将上面的IO对象作为参数初始化ZipFile对象, 'w'表示写入, 第三个参数为压缩算法
    # 下面是用writestr()方法添加文件,注意无论是文本内容还是二进制内容都要用这个方法
    print(paths)
    data =[]
    try:
        with ThreadPoolExecutor(max_workers=10) as pool:
            for i in paths:
                pool.submit(openth,data,i)
        print(list(i[:20] for i in data)) 		
    except:
        zf = zipfile.ZipFile(_io, 'w', zipfile.ZIP_DEFLATED)
        for path in paths:
            zf.writestr(path,open(path,"rb").read())
    
    # zf.filelist	# 可以查看当前创建的ZipFile对象中已经添加好4个文件的信息

    zf.close()

    # 如果需要扔给Flask的话, 可以在路由的函数中用下面方法手工创建Response返回给客户端(这里省略了引入,只做思路提示):
    return _io.getvalue()
    #resp = make_response(_io.getvalue())
    #resp.headers['Content-Disposition'] = 'attachement; filename=export.zip'
    #resp.headers['Content-Type'] = 'application/zip'
    #return resp
    
    
    
def files_in_folder(dir_path):
    file_paths=list()
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_paths.append(os.path.join(root, file))
    print(file_paths)
    return file_paths

#files_in_folder("/storage/emulated/0/pyhere/新建文件夹/")

if __name__=="__main__":
	pack_up("[榎宫佑].NO GAME NO LIFE 游戏人生")