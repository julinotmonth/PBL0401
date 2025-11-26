from flask import Flask, render_template, request, redirect, url_for
import json, requests

app = Flask(__name__)

global appType 

appType = 'Web Service'

@app.route('/')
def index():
    return render_template('index.html', appType=appType)

@app.route('/createcar')
def createcar():
    return render_template('createcar.html', appType=appType)

@app.route('/createcarsave',methods=['GET','POST'])
def createcarsave():
    fName = request.form['carName']
    fBrand = request.form['carBrand']
    fModel = request.form['carModel']
    fPrice = request.form['carPrice']

    datacar = {
        "carname" : fName,
        "carbrand" : fBrand, 
        "carmodel" : fModel,
        "carprice" : fPrice
    }
    
    datacar_json = json.dumps(datacar)

    alamatserver = "http://localhost:5012/cars/"
    
    headers = {'Content-Type':'application/json', 'Accept':'text/plain'}

    kirimdata = requests.post(alamatserver, data=datacar_json, headers=headers)

    return redirect(url_for('readcar'))


@app.route('/readcar')
def readcar():
    alamatserver = "http://localhost:5012/cars"
    datas = requests.get(alamatserver)

    rows = json.loads(datas.text)

    return render_template('readcar.html', rows=rows, appType=appType)

@app.route('/updatecar')
def updatecar():
    alamatserver = "http://localhost:5012/cars"
    datas = requests.get(alamatserver)
    rows = json.loads(datas.text)
    return render_template('updatecar.html', rows=rows, appType=appType)

@app.route('/updatecarsave', methods=['GET','POST'])
def updatecarsave():
    fId = request.form['carId']
    fName = request.form['carName']
    fBrand = request.form['carBrand']
    fModel = request.form['carModel']
    fPrice = request.form['carPrice']

    datacar = {
        "id": fId,
        "carname": fName,
        "carbrand": fBrand,
        "carmodel": fModel,
        "carprice": fPrice
    }
    
    datacar_json = json.dumps(datacar)

    alamatserver = "http://localhost:5012/cars/"
    
    headers = {'Content-Type':'application/json', 'Accept':'text/plain'}

    kirimdata = requests.put(alamatserver, data=datacar_json, headers=headers)

    return redirect(url_for('readcar'))

@app.route('/deletecar')
def deletecar():
    return render_template('deletecar.html', appType=appType)

@app.route('/deletecarsave', methods=['GET','POST'])
def deletecarsave():
    fName = request.form['carName']

    datacar = {
        "carname" : fName
    }
    
    datacar_json = json.dumps(datacar)

    alamatserver = "http://localhost:5012/cars/"
    
    headers = {'Content-Type':'application/json', 'Accept':'text/plain'}

    kirimdata = requests.delete(alamatserver, data=datacar_json, headers=headers)

    return redirect(url_for('readcar'))

@app.route('/searchcar')
def searchcar():
    return render_template('searchcar.html', appType=appType)

@app.route('/searchcarsave', methods=['GET','POST'])
def searchcarsave():
    keyword = request.form['keyword']
    
    # Try alternative endpoint first
    alamatserver = f"http://localhost:5012/search/{keyword}"
    
    try:
        datas = requests.get(alamatserver)
        print(f"Status Code: {datas.status_code}")
        print(f"Response Text: {datas.text}")
        
        rows = json.loads(datas.text)
        print(f"Parsed Rows: {rows}")
        print(f"Number of results: {len(rows)}")
        
    except Exception as e:
        print(f"Error: {e}")
        rows = []
    
    return render_template('searchcar.html', rows=rows, appType=appType, keyword=keyword)

if __name__ == '__main__':
    
    app.run(
        host = '0.0.0.0',
        debug = 'True',
        port=5011
        )