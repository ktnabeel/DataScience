from flask import Flask,jsonify, request
import util


app = Flask(__name__)
'''
@app.route('/Hello')
def hello():
    return 'Hello, World!'

@app.route("/location_names")
def getLocationNames():
    response = jsonify({
    'locations':util.getLocationNames()
    })
    response.headers.add('Access-Control-Allow-origin','*')
    return response
'''
@app.route('/get_location_names', methods=['GET'])
def get_location_names():
    response = jsonify({
        'locations': util.get_location_names()
    })
    response.headers.add('Access-Control-Allow-Origin', '*')

    return response

@app.route('/predict_home_price', methods=['GET', 'POST'])
def predict_home_price():
    total_sqft = float(request.form['total_sqft'])
    location = request.form['location']
    bhk = int(request.form['bhk'])
    bath = int(request.form['bath'])

    response = jsonify({
        'estimated_price': util.get_estimated_price(location,total_sqft,bhk,bath)
    })
    response.headers.add('Access-Control-Allow-Origin', '*')

    return response


if __name__ == '__main__':
    print("Starting Python Flask Server For Home Price Prediction...")
    util.load_saved_artifacts()
    app.run()    
    #app.run(debug=True, host='0.0.0.0')

