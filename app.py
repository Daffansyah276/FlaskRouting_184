from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    name = None
    if request.method == 'POST':
        name = request.form.get('name')     
        return redirect(url_for('showname', name=name))
    
    return render_template('index.html', name=name)

@app.route('/showname')
def showname():
    name = request.args.get('name')
    return render_template('result.html', name=name)

if __name__ == '__main__':
    app.run(debug=True)