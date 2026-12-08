
from flask import Flask , render_template
app = Flask(__name__) 

@app.route('/')

def checkerboard():
  return render_template('index.html' , rows=8,  cols=8 )


@app.route('/<int:cols>')
def check(cols):
  return render_template('index.html' , rows=8 , cols=cols )


@app.route('/<int:rows.>/<int:cols>')
def check2(rows , cols ):
  return render_template('index.html' , rows=rows , cols=cols)



 




if __name__=='__main__': 
  app.run(debug=True) 