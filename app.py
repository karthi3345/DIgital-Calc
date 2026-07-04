from flask import Flask, render_template, request  #we import flask reuest render temlate
app = Flask(__name__) #we take name from flask we assign varinbale app

@app.route('/',methods=['GET','POST']) #method ahould get andd post 
def home():
    result=''
    if request.method=='POST':
        num1=float(request.form['num1'])
        num2=float(request.form['num2'])
        operator=request.form['operator']
        
        if operator =="+":
            result=num1+num2
        elif operator == "-":
            result = num1+num2
        elif operator=="*":
            result=num1*num2
        elif operator =="/":
            result=num1/num2
            if num2==0:
             print("cannot be divide")
            else:
                 result=num1/num2
                 
                 
    return render_template("index.html",result=result)


if __name__ == "__main__":
    app.run(debug=True)
            
            
            
    
