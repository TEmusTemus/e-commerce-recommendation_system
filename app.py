from flask import Flask, render_template, request, send_file
import recommendation_system as rs

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/recommend', methods=['POST'])
def recommend():
    user_name = request.form['user_name']
    recommendations = rs.hybrid_recommendation(user_name, rs.user_behavior, rs.G)
    return render_template('recommendations.html', user_name=user_name, recommendations=recommendations)

@app.route('/graph')
def graph():
    return render_template('graph.html')

@app.route('/graph_image')
def graph_image():
    return send_file('static/graph.png', mimetype='image/png')

if __name__ == '__main__':
    app.run(debug=True)
