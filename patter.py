head ="""<!DOCTYPE html>
<html lang="cn">
<head>
    <meta charset="UTF-8">
    <title>steve</title>
    <style>
        .head1{
            color: orange;
        }
    </style>
</head>"""
table="""<!DOCTYPE html>  
<html lang="en">  
<head>  
    <meta charset="UTF-8">  
    <meta name="viewport" content="width=device-width, initial-scale=1.0">  
    <title>file</title>  
    <link rel="stylesheet" href="static/styles.css"> <!-- 引入CSS样式表 -->  
</head>  
<body>  
    <input type="text" id="search-input" onkeyup="filterTable()" placeholder="搜索名称"> 
    <!-- 搜索框 --> 
    <table id="data-table">  
        <thead>  
            <tr>  
                <th>name</th>  
                <th>data</th>  
            </tr>  
        </thead>  
        <tbody id="table-body">  
        {data}
        </tbody>  
    </table>  
  
</body>  """
table2="""<!DOCTYPE html>  
<html lang="en">  
<head>  
    <meta charset="UTF-8">  
    <meta name="viewport" content="width=device-width, initial-scale=1.0">  
    <title>file</title> 
    <link rel="stylesheet" href="{host}get/static/styles.css">
</head>  
<body>  
    <thead>  
            <tr>  
                <th>当前位置:{current}</th>  
            </tr>  
    <input type="text" id="search-input" onkeyup="filterTable()" placeholder="搜索名称"> 
    <!-- 搜索框 --> 
    <table id="data-table">  
        <thead>  
            <tr>  
                <th>name</th>  
                <th>data</th>  
            </tr>  
        </thead>  
        <tbody id="table-body">  
        {data}
        </tbody>  
    </table>  
    <a href ="{download}" target ="_blank" class = my-btn >
    下载当前目录全部
    </a>
  
</body>  """
a1 = """ <thead>  
            <tr>  
                <th>
                	<a href="{address}" target="_blank">{name}
                	</a>
                	</th>  
                <th>{big}b</th>  
            </tr>  
        </thead>  """
        