#by using flask modules we can serven python servies and http request 
#Normally, Python runs scripts locally (in your terminal or Jupyter). But what if you want your Python code (like your trained model) to be accessible through the internet?
#That’s where Flask comes in:
#It lets you wrap Python code in a web server.
#You can then send a request (from a browser, app, or another program), and Flask will run your Python code and send back a response.

#🖥️ Example :-
#Imagine you trained a house price prediction model.
#With Flask, you can make an API endpoint like:
#http://localhost:5000/predict?area=1500
#When someone visits that link:
#Flask takes the input (area=1500)
#Runs your ML model (from your pickle file)
#Sends back the prediction (e.g., Price = $120,000).

#🎯 Why is Flask used with ML?
#You can deploy your model as an API.
#Others (or your frontend app) can send inputs and get predictions.
#Makes your ML project usable in the real world.


#flask created 1 web server for handling user request 
#after creating a server we will got the url from flask 
#when we request for example hello then it will return "this is Ansh"

'''
1. What happens when you run Flask?
When you run your Python file with Flask, it creates a mini web server on your machine (by default at http://127.0.0.1:5000/).
A web server is just a program that can listen for requests (from the browser, Postman, etc.) and send back responses (like text, HTML, JSON, images…).
2. What is a URL like http://127.0.0.1:5000/hello?
http:// → protocol (rules for communication).
127.0.0.1 → your computer (localhost).
:5000 → port number (the entry gate for Flask).
/hello → the route/path inside your app that you defined with @app.route("/hello").
So basically, Flask says:
“If someone visits /hello, I’ll run the hello() function and return its result.”
3. What is @app.route?
Think of it like a doorway (entry point).
Example:
@app.route('/hello')
def hello():
    return "This is Ansh"
When the browser “knocks” on http://127.0.0.1:5000/hello 🚪
Flask opens this doorway, runs hello(), and sends back "This is Ansh" to the browser.
4. Button click example 🖱️
Imagine you create a simple HTML page with a button.
When the user clicks the button → it sends a request to Flask (/hello).
Flask → runs the function → returns some text (or JSON, or even another HTML page).
Browser → shows that result.
✅ So yes, your understanding is correct:
Flask = web server.
URL = where server is listening.
@app.route = which function to run when a user visits that URL.
Response = what user sees (text, HTML, JSON, etc.).


🌐 Breaking http://127.0.0.1:5000/hello
http://
Protocol → defines how communication happens (here: HTTP).
Just like a language both sides (browser & server) agree to use.
127.0.0.1
This is localhost → it means "your own computer".
When you access 127.0.0.1, you’re talking to a server running on your own machine.
:5000
This is the port number.
Think of your computer like a big office building (with many doors).
Each port is a door → only through the correct door (5000 here) you reach the Flask server.
Default Flask runs on port 5000, unless you change it.
/hello
This is a route (path), not a file.
Flask is told (with @app.route('/hello')) →
“When someone visits /hello, run this function.”
In your case:
@app.route('/hello')
def hello():
    return "This is Ansh"
So Flask does:
User types http://127.0.0.1:5000/hello
Flask looks at your routes → finds /hello
Runs the hello() function
Sends "This is Ansh" as response to browser
'''

from flask import Flask, request, jsonify    #imorting flask 
import util

app = Flask(__name__)   #created the flask server

@app.route('/hello')   # when you visit http://127.0.0.1:5000/hello
def hello():
    return "This is Ansh"

@app.route('/get_location_names') #another routing #This is a route → a specific door in your office.If someone knocks on /get_location_names, Flask knows which function to run.👉 Analogy: Imagine your office has many counters: One counter for asking locations (/get_location_names) Another counter for predicting prices (/predict_home_price) Each route = one counter in the office.
def get_location_names():#This is the function that runs when a user visits that counter (URL). 👉 Analogy: When a client walks to the "locations counter", the staff member goes to the database (util.py) and fetches all possible locations (like "Mumbai", "Delhi", "Pune").
    #when this run it will access it from util.py 
    response = jsonify({'locations': util.get_location_names()}) #The response is wrapped as JSON so computers can understand it.👉 Analogy: Instead of verbally saying “Mumbai, Delhi, Pune…”, the staff writes it neatly on a form (JSON) and hands it back to the client.
    response.headers.add('Access-Control-Allow-Origin', '*') #This allows other applications (like your frontend website) to access this data.👉 Analogy: Your office normally only helps people inside the building.But with this rule, you say:“Anyone from anywhere (outside the office) can also ask questions.”
    return response #location in json format 

#Get is used to just read the data , url is not hidden , 
#post is used to read the data also used to perform manupalation , also url is hidden , it will call abnd run the model and get the output in secure way (hidden) internally 
@app.route('/predict_home_price', methods=['POST']) #here post meathod is used because first it will fetch and then after fetching run the model and give the output , so not just reading 
def predict_home_price(): #calling the function 
    total_sqft = float(request.form['total_sqft']) 
    location = request.form['location']
    bhk = int(request.form['bhk'])
    bath = int(request.form['bath'])
    #take the value from data 
    response = jsonify({'estimated_price': util.get_estimated_price(location, total_sqft, bhk, bath)}) #run the prediction 
    response.headers.add('Access-Control-Allow-Origin', '*') # #This allows other applications (like your frontend website) to access this data.👉 Analogy: Your office normally only helps people inside the building.But with this rule, you say:“Anyone from anywhere (outside the office) can also ask questions.”
    return response  #get the value in json



if __name__ == '__main__':
    print("Starting the Flask Server...")#staring the flask server 
    util.load_saved_artifacts() #load the function from util 
    app.run() #running it 
